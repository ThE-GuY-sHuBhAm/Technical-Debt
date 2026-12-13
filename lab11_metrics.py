"""Collect the Lab 11 product metrics for TDEA.

Run from the repository root, inside the project environment:
    python scripts/lab11_metrics.py              (code, git and documentation metrics)
    python scripts/lab11_metrics.py --tests      (also runs pytest with coverage; takes as long as the suite)

Writes lab11_metrics.json and prints a summary.
"""
import argparse
import ast
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

from radon.complexity import cc_rank, cc_visit
from radon.metrics import mi_visit
from radon.raw import analyze
from radon.visitors import Class


def sh(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")


def find_package(root, given):
    if given:
        return Path(given)
    for cand in ("src/tdea", "tdea"):
        if (root / cand).is_dir():
            return Path(cand)
    sys.exit("Package folder not found. Use --package PATH.")


def py_files(folder):
    return sorted(p for p in folder.rglob("*.py") if "__pycache__" not in p.parts)


def layer_of(path, package):
    rel = path.relative_to(package)
    return rel.parts[0] if len(rel.parts) > 1 else "(package root)"


def walk_defs(node, in_class, out):
    for child in ast.iter_child_nodes(node):
        if isinstance(child, ast.ClassDef):
            out["classes"].append(child)
            walk_defs(child, True, out)
        elif isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
            out["methods" if in_class else "functions"].append(child)
            walk_defs(child, False, out)
        else:
            walk_defs(child, in_class, out)


def measure_code(package):
    files = py_files(package)
    size = Counter()
    by_layer = defaultdict(Counter)
    blocks, mi_rows = [], []
    doc_items = doc_done = 0
    for f in files:
        src = f.read_text(encoding="utf-8", errors="replace")
        layer = layer_of(f, package)
        try:
            raw = analyze(src)
        except Exception:
            continue
        for key in ("loc", "lloc", "sloc", "comments", "multi", "blank", "single_comments"):
            size[key] += getattr(raw, key)
            by_layer[layer][key] += getattr(raw, key)
        size["files"] += 1
        by_layer[layer]["files"] += 1
        if raw.sloc > 0:
            size["nonempty_files"] += 1
        try:
            tree = ast.parse(src)
        except SyntaxError:
            continue
        defs = {"classes": [], "functions": [], "methods": []}
        walk_defs(tree, False, defs)
        for k in defs:
            size[k] += len(defs[k])
            by_layer[layer][k] += len(defs[k])
        doc_items += 1
        doc_done += 1 if ast.get_docstring(tree) else 0
        for n in defs["classes"] + defs["functions"] + defs["methods"]:
            if not n.name.startswith("_"):
                doc_items += 1
                doc_done += 1 if ast.get_docstring(n) else 0
        try:
            for b in cc_visit(src):
                if not isinstance(b, Class) and getattr(b, "is_method", False):
                    continue
                items = b.methods if isinstance(b, Class) else [b]
                for m in items:
                    name = (b.name + "." + m.name) if isinstance(b, Class) else m.name
                    blocks.append({"file": str(f), "layer": layer, "name": name, "line": m.lineno, "cc": m.complexity})
        except Exception:
            pass
        if raw.sloc > 0:
            try:
                mi_rows.append({"file": str(f), "layer": layer, "mi": round(mi_visit(src, multi=True), 2)})
            except Exception:
                pass
    ccs = [b["cc"] for b in blocks]
    ranks = Counter(cc_rank(c) for c in ccs)
    cc_layer = defaultdict(list)
    cc_file = defaultdict(int)
    for b in blocks:
        cc_layer[b["layer"]].append(b["cc"])
        cc_file[b["file"]] += b["cc"]
    mis = [r["mi"] for r in mi_rows]
    mi_layer = defaultdict(list)
    for r in mi_rows:
        mi_layer[r["layer"]].append(r["mi"])
    complexity = {
        "blocks": len(ccs), "average": round(sum(ccs) / len(ccs), 2) if ccs else 0,
        "max": max(blocks, key=lambda b: b["cc"]) if blocks else None,
        "ranks": {k: ranks.get(k, 0) for k in "ABCDEF"},
        "decision_points": sum(c - 1 for c in ccs), "over_10": sum(1 for c in ccs if c > 10),
        "top_blocks": sorted(blocks, key=lambda b: -b["cc"])[:8],
        "top_modules": sorted(({"file": k, "total_cc": v} for k, v in cc_file.items()), key=lambda d: -d["total_cc"])[:8],
        "by_layer": {k: {"blocks": len(v), "average": round(sum(v) / len(v), 2), "max": max(v)} for k, v in cc_layer.items()},
    }
    maint = {
        "average": round(sum(mis) / len(mis), 2) if mis else 0,
        "lowest": sorted(mi_rows, key=lambda r: r["mi"])[:6],
        "bands": {"below_25": sum(1 for m in mis if m < 25), "25_to_65": sum(1 for m in mis if 25 <= m <= 65), "above_65": sum(1 for m in mis if m > 65)},
        "by_layer": {k: round(sum(v) / len(v), 2) for k, v in mi_layer.items()},
    }
    docs = {"items": doc_items, "documented": doc_done, "percent": round(100 * doc_done / doc_items, 1) if doc_items else 0}
    return {k: v for k, v in size.items()}, {k: dict(v) for k, v in by_layer.items()}, complexity, maint, docs


def measure_tests_size(tests):
    if not tests.is_dir():
        return {}
    files = py_files(tests)
    loc = sloc = n_tests = 0
    for f in files:
        src = f.read_text(encoding="utf-8", errors="replace")
        try:
            raw = analyze(src)
            loc += raw.loc
            sloc += raw.sloc
            n_tests += sum(1 for n in ast.walk(ast.parse(src)) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name.startswith("test_"))
        except Exception:
            pass
    return {"files": len(files), "loc": loc, "sloc": sloc, "test_functions": n_tests}


def measure_pylint(package):
    scores, totals, rows = [], Counter(), []
    for f in py_files(package):
        if f.stat().st_size == 0:
            continue
        p = sh([sys.executable, "-m", "pylint", str(f), "--output-format=json2", "--score=y"])
        try:
            data = json.loads(p.stdout)
        except Exception:
            continue
        stats = data.get("statistics", {})
        score = stats.get("score")
        if score is None:
            continue
        scores.append(score)
        rows.append({"file": str(f), "score": round(score, 2)})
        for k, v in stats.get("messageTypeCount", {}).items():
            totals[k] += v
    return {"files": len(scores), "average": round(sum(scores) / len(scores), 2) if scores else None,
            "lowest": sorted(rows, key=lambda r: r["score"])[:6], "below_8": [r for r in rows if r["score"] < 8.0],
            "messages": dict(totals)}


def measure_git(root, package, tests):
    def out(*args):
        return sh(["git", "-C", str(root), *args]).stdout.strip()
    total = out("rev-list", "--count", "HEAD")
    pkg_commits = out("rev-list", "--count", "HEAD", "--", str(package))
    first = out("log", "--reverse", "--format=%aI", "--", str(package)).splitlines()
    last = out("log", "-1", "--format=%aI", "--", str(package))
    authors = out("log", "--format=%an", "--", str(package)).splitlines()
    added = deleted = 0
    per_file = Counter()
    for line in out("log", "--numstat", "--pretty=format:@%H", "--", str(package)).splitlines():
        parts = line.split("\t")
        if len(parts) == 3 and parts[0].isdigit() and parts[1].isdigit():
            added += int(parts[0])
            deleted += int(parts[1])
            per_file[parts[2]] += 1
    weeks = None
    if first and last:
        d0 = datetime.fromisoformat(first[0])
        d1 = datetime.fromisoformat(last)
        weeks = max((d1 - d0).days / 7.0, 1 / 7.0)
    return {"commit_hash": out("rev-parse", "HEAD"), "total_commits": int(total or 0), "package_commits": int(pkg_commits or 0),
            "first_commit": first[0] if first else None, "last_commit": last, "authors": len(set(authors)),
            "lines_added": added, "lines_deleted": deleted, "churn": added + deleted,
            "weeks": round(weeks, 1) if weeks else None, "commits_per_week": round(int(pkg_commits or 0) / weeks, 2) if weeks else None,
            "most_changed_files": per_file.most_common(8)}


def run_tests(package, tests):
    cmd = [sys.executable, "-m", "pytest", str(tests), "-q", "-p", "no:cacheprovider", "--cov=" + package.name, "--cov-branch",
           "--cov-report=json:lab11_coverage.json", "--junitxml=lab11_junit.xml"]
    start = datetime.now(timezone.utc)
    subprocess.run(cmd)
    return (datetime.now(timezone.utc) - start).total_seconds()


def read_junit(path):
    if not Path(path).exists():
        return None
    root = ET.parse(path).getroot()
    suite = root if root.tag == "testsuite" else root.find("testsuite")
    passed = failed = skipped = xfail = 0
    slow = []
    for case in suite.iter("testcase"):
        t = float(case.get("time", 0))
        slow.append((case.get("classname", "") + "::" + case.get("name", ""), t))
        if case.find("failure") is not None or case.find("error") is not None:
            failed += 1
        elif case.find("skipped") is not None:
            if "xfail" in (case.find("skipped").get("type", "") + case.find("skipped").get("message", "")).lower():
                xfail += 1
            else:
                skipped += 1
        else:
            passed += 1
    return {"collected": passed + failed + skipped + xfail, "passed": passed, "failed": failed, "skipped": skipped,
            "expected_failures": xfail, "total_seconds": round(float(suite.get("time", 0)), 1),
            "slowest": [(n, round(t, 1)) for n, t in sorted(slow, key=lambda x: -x[1])[:5]]}


def read_coverage(path, package):
    if not Path(path).exists():
        return None
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    tot = data["totals"]
    by_layer = defaultdict(lambda: Counter())
    for fname, info in data["files"].items():
        s = info["summary"]
        parts = Path(fname).parts
        try:
            i = parts.index(package.name)
            layer = parts[i + 1] if len(parts) > i + 2 else "(package root)"
        except ValueError:
            layer = "(other)"
        for k in ("covered_lines", "num_statements", "covered_branches", "num_branches"):
            by_layer[layer][k] += s.get(k, 0)
    lay = {}
    for k, v in by_layer.items():
        lay[k] = {"statements": v["num_statements"], "line_percent": round(100 * v["covered_lines"] / v["num_statements"], 1) if v["num_statements"] else None,
                  "branch_percent": round(100 * v["covered_branches"] / v["num_branches"], 1) if v["num_branches"] else None}
    return {"line_and_branch_percent": round(tot["percent_covered"], 1), "statements": tot["num_statements"], "covered_lines": tot["covered_lines"],
            "branches": tot.get("num_branches"), "covered_branches": tot.get("covered_branches"), "by_layer": lay}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--package")
    ap.add_argument("--tests-dir", default="tests")
    ap.add_argument("--tests", action="store_true", help="run pytest with coverage first")
    ap.add_argument("--skip-pylint", action="store_true")
    a = ap.parse_args()
    root = Path.cwd()
    package, tests = find_package(root, a.package), Path(a.tests_dir)
    result = {"date": datetime.now(timezone.utc).isoformat(timespec="seconds"), "python": sys.version.split()[0], "package": str(package)}
    size, by_layer, cx, mt, docs = measure_code(package)
    result.update({"size": size, "size_by_layer": by_layer, "complexity": cx, "maintainability": mt, "docstrings": docs,
                   "test_code": measure_tests_size(tests), "git": measure_git(root, package, tests)})
    if not a.skip_pylint:
        result["pylint"] = measure_pylint(package)
    if a.tests:
        result["pytest_wall_seconds"] = round(run_tests(package, tests), 1)
    result["junit"] = read_junit("lab11_junit.xml")
    result["coverage"] = read_coverage("lab11_coverage.json", package)
    Path("lab11_metrics.json").write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    s = result["size"]
    print("\nLab 11 metrics written to lab11_metrics.json")
    print("Files %s | LOC %s | SLOC %s | classes %s | functions %s | methods %s" % (s.get("files"), s.get("loc"), s.get("sloc"), s.get("classes"), s.get("functions"), s.get("methods")))
    print("Average CC %s | max CC %s | MI average %s | docstring %s%%" % (cx["average"], cx["max"]["cc"] if cx["max"] else None, mt["average"], docs["percent"]))
    if result.get("pylint"):
        print("Pylint average %s | files below 8.0: %d" % (result["pylint"]["average"], len(result["pylint"]["below_8"])))
    if result["coverage"]:
        print("Coverage %s%%" % result["coverage"]["line_and_branch_percent"])


if __name__ == "__main__":
    main()
