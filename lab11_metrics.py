"""Collect the Lab 11 product metrics for TDEA.

Run from the repository root, inside the project environment:
    python scripts/lab11_metrics.py
    python scripts/lab11_metrics.py --tests

The first command collects code, Git, and documentation metrics. The second also
runs pytest with coverage and takes as long as the suite. Both write
lab11_metrics.json and print a summary.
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


RAW_METRIC_NAMES = (
    "loc",
    "lloc",
    "sloc",
    "comments",
    "multi",
    "blank",
    "single_comments",
)


def sh(cmd):
    """Run a command and return its captured output, including on failure."""
    return subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )


def find_package(root, given):
    """Return the package path or exit with a useful message."""
    if given:
        return Path(given)
    for candidate in ("src/tdea", "tdea"):
        if (root / candidate).is_dir():
            return Path(candidate)
    sys.exit("Package folder not found. Use --package PATH.")


def py_files(folder):
    """Return Python files under a folder, excluding bytecode caches."""
    return sorted(
        path
        for path in folder.rglob("*.py")
        if "__pycache__" not in path.parts
    )


def layer_of(path, package):
    """Return the first package directory containing path."""
    relative_path = path.relative_to(package)
    return relative_path.parts[0] if len(relative_path.parts) > 1 else "(package root)"


def walk_defs(node, in_class, out):
    """Collect classes, functions, and methods from an AST node."""
    for child in ast.iter_child_nodes(node):
        if isinstance(child, ast.ClassDef):
            out["classes"].append(child)
            walk_defs(child, True, out)
        elif isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
            key = "methods" if in_class else "functions"
            out[key].append(child)
            walk_defs(child, False, out)
        else:
            walk_defs(child, in_class, out)


def _add_raw_metrics(raw, layer, size, by_layer):
    """Accumulate Radon raw-size metrics for one source file."""
    for key in RAW_METRIC_NAMES:
        size[key] += getattr(raw, key)
        by_layer[layer][key] += getattr(raw, key)
    size["files"] += 1
    by_layer[layer]["files"] += 1
    if raw.sloc > 0:
        size["nonempty_files"] += 1


def _add_definition_metrics(tree, size, by_layer, layer):
    """Accumulate definition and docstring totals for one AST."""
    definitions = {"classes": [], "functions": [], "methods": []}
    walk_defs(tree, False, definitions)
    for key, nodes in definitions.items():
        size[key] += len(nodes)
        by_layer[layer][key] += len(nodes)

    item_count = 1
    documented_count = int(bool(ast.get_docstring(tree)))
    all_definitions = (
        definitions["classes"]
        + definitions["functions"]
        + definitions["methods"]
    )
    for node in all_definitions:
        if not node.name.startswith("_"):
            item_count += 1
            documented_count += int(bool(ast.get_docstring(node)))
    return item_count, documented_count


def _complexity_blocks(source, path, layer):
    """Return Radon complexity records for a source file."""
    blocks = []
    try:
        for block in cc_visit(source):
            if not isinstance(block, Class) and getattr(block, "is_method", False):
                continue
            members = block.methods if isinstance(block, Class) else [block]
            for member in members:
                name = (
                    f"{block.name}.{member.name}"
                    if isinstance(block, Class)
                    else member.name
                )
                blocks.append(
                    {
                        "file": str(path),
                        "layer": layer,
                        "name": name,
                        "line": member.lineno,
                        "cc": member.complexity,
                    }
                )
    except Exception:
        pass
    return blocks


def _maintainability_row(source, path, layer):
    """Return the maintainability metric for one non-empty source file."""
    try:
        maintainability = round(mi_visit(source, multi=True), 2)
    except Exception:
        return None
    return {"file": str(path), "layer": layer, "mi": maintainability}


def _complexity_summary(blocks):
    """Build the aggregate cyclomatic-complexity metrics."""
    complexity_values = [block["cc"] for block in blocks]
    ranks = Counter(cc_rank(value) for value in complexity_values)
    values_by_layer = defaultdict(list)
    totals_by_file = defaultdict(int)
    for block in blocks:
        values_by_layer[block["layer"]].append(block["cc"])
        totals_by_file[block["file"]] += block["cc"]

    return {
        "blocks": len(complexity_values),
        "average": (
            round(sum(complexity_values) / len(complexity_values), 2)
            if complexity_values
            else 0
        ),
        "max": max(blocks, key=lambda block: block["cc"]) if blocks else None,
        "ranks": {key: ranks.get(key, 0) for key in "ABCDEF"},
        "decision_points": sum(value - 1 for value in complexity_values),
        "over_10": sum(value > 10 for value in complexity_values),
        "top_blocks": sorted(blocks, key=lambda block: -block["cc"])[:8],
        "top_modules": sorted(
            (
                {"file": path, "total_cc": total}
                for path, total in totals_by_file.items()
            ),
            key=lambda module: -module["total_cc"],
        )[:8],
        "by_layer": {
            layer: {
                "blocks": len(values),
                "average": round(sum(values) / len(values), 2),
                "max": max(values),
            }
            for layer, values in values_by_layer.items()
        },
    }


def _maintainability_summary(rows):
    """Build the aggregate maintainability-index metrics."""
    values = [row["mi"] for row in rows]
    values_by_layer = defaultdict(list)
    for row in rows:
        values_by_layer[row["layer"]].append(row["mi"])

    return {
        "average": round(sum(values) / len(values), 2) if values else 0,
        "lowest": sorted(rows, key=lambda row: row["mi"])[:6],
        "bands": {
            "below_25": sum(value < 25 for value in values),
            "25_to_65": sum(25 <= value <= 65 for value in values),
            "above_65": sum(value > 65 for value in values),
        },
        "by_layer": {
            layer: round(sum(layer_values) / len(layer_values), 2)
            for layer, layer_values in values_by_layer.items()
        },
    }


def measure_code(package):
    """Measure source size, complexity, maintainability, and documentation."""
    size = Counter()
    by_layer = defaultdict(Counter)
    blocks = []
    maintainability_rows = []
    docstrings = Counter()

    for path in py_files(package):
        source = path.read_text(encoding="utf-8", errors="replace")
        layer = layer_of(path, package)
        try:
            raw = analyze(source)
        except Exception:
            continue

        _add_raw_metrics(raw, layer, size, by_layer)
        try:
            tree = ast.parse(source)
        except SyntaxError:
            continue

        item_count, documented_count = _add_definition_metrics(
            tree, size, by_layer, layer
        )
        docstrings["items"] += item_count
        docstrings["documented"] += documented_count
        blocks.extend(_complexity_blocks(source, path, layer))
        if raw.sloc > 0:
            row = _maintainability_row(source, path, layer)
            if row is not None:
                maintainability_rows.append(row)

    docs = {
        "items": docstrings["items"],
        "documented": docstrings["documented"],
        "percent": (
            round(100 * docstrings["documented"] / docstrings["items"], 1)
            if docstrings["items"]
            else 0
        ),
    }
    return (
        dict(size),
        {layer: dict(metrics) for layer, metrics in by_layer.items()},
        _complexity_summary(blocks),
        _maintainability_summary(maintainability_rows),
        docs,
    )


def _test_file_metrics(path):
    """Return LOC, SLOC, and test-function count for one test file."""
    source = path.read_text(encoding="utf-8", errors="replace")
    try:
        raw = analyze(source)
        tree = ast.parse(source)
    except Exception:
        return None

    test_functions = sum(
        isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
        and node.name.startswith("test_")
        for node in ast.walk(tree)
    )
    return raw.loc, raw.sloc, test_functions


def measure_tests_size(tests):
    """Measure test-file size and count test functions."""
    if not tests.is_dir():
        return {}
    files = py_files(tests)
    totals = Counter()
    for path in files:
        metrics = _test_file_metrics(path)
        if metrics is None:
            continue
        totals["loc"] += metrics[0]
        totals["sloc"] += metrics[1]
        totals["test_functions"] += metrics[2]
    return {
        "files": len(files),
        "loc": totals["loc"],
        "sloc": totals["sloc"],
        "test_functions": totals["test_functions"],
    }


def measure_pylint(package):
    """Collect Pylint scores and message counts for package files."""
    scores = []
    totals = Counter()
    rows = []
    for path in py_files(package):
        if path.stat().st_size == 0:
            continue
        process = sh(
            [
                sys.executable,
                "-m",
                "pylint",
                str(path),
                "--output-format=json2",
                "--score=y",
            ]
        )
        try:
            data = json.loads(process.stdout)
        except Exception:
            continue

        statistics = data.get("statistics", {})
        score = statistics.get("score")
        if score is None:
            continue
        scores.append(score)
        rows.append({"file": str(path), "score": round(score, 2)})
        for message_type, count in statistics.get("messageTypeCount", {}).items():
            totals[message_type] += count

    return {
        "files": len(scores),
        "average": round(sum(scores) / len(scores), 2) if scores else None,
        "lowest": sorted(rows, key=lambda row: row["score"])[:6],
        "below_8": [row for row in rows if row["score"] < 8.0],
        "messages": dict(totals),
    }


def _git_output(root, *args):
    """Run a Git command in the repository and trim its output."""
    return sh(["git", "-C", str(root), *args]).stdout.strip()


def _git_change_totals(root, package):
    """Return added/deleted line totals and per-file change counts."""
    added = 0
    deleted = 0
    changes_by_file = Counter()
    stat_output = _git_output(
        root,
        "log", "--numstat", "--pretty=format:@%H", "--", str(package)
    )
    for line in stat_output.splitlines():
        parts = line.split("\t")
        if len(parts) == 3 and parts[0].isdigit() and parts[1].isdigit():
            added += int(parts[0])
            deleted += int(parts[1])
            changes_by_file[parts[2]] += 1
    return added, deleted, changes_by_file


def _weeks_between(first, last):
    """Return the elapsed package-history duration in weeks."""
    if not first or not last:
        return None
    first_date = datetime.fromisoformat(first[0])
    last_date = datetime.fromisoformat(last)
    return max((last_date - first_date).days / 7.0, 1 / 7.0)


def measure_git(root, package):
    """Collect package history and churn metrics from Git."""
    total = _git_output(root, "rev-list", "--count", "HEAD")
    package_commits = _git_output(
        root, "rev-list", "--count", "HEAD", "--", str(package)
    )
    first = _git_output(
        root, "log", "--reverse", "--format=%aI", "--", str(package)
    ).splitlines()
    last = _git_output(root, "log", "-1", "--format=%aI", "--", str(package))
    authors = _git_output(root, "log", "--format=%an", "--", str(package)).splitlines()
    added, deleted, changes_by_file = _git_change_totals(root, package)
    weeks = _weeks_between(first, last)
    package_commit_count = int(package_commits or 0)
    return {
        "commit_hash": _git_output(root, "rev-parse", "HEAD"),
        "total_commits": int(total or 0),
        "package_commits": package_commit_count,
        "first_commit": first[0] if first else None,
        "last_commit": last,
        "authors": len(set(authors)),
        "lines_added": added,
        "lines_deleted": deleted,
        "churn": added + deleted,
        "weeks": round(weeks, 1) if weeks else None,
        "commits_per_week": (
            round(package_commit_count / weeks, 2) if weeks else None
        ),
        "most_changed_files": changes_by_file.most_common(8),
    }


def run_tests(package, tests):
    """Run pytest with coverage and return elapsed wall-clock seconds."""
    command = [
        sys.executable,
        "-m",
        "pytest",
        str(tests),
        "-q",
        "-p",
        "no:cacheprovider",
        "--cov=" + package.name,
        "--cov-branch",
        "--cov-report=json:lab11_coverage.json",
        "--junitxml=lab11_junit.xml",
    ]
    start = datetime.now(timezone.utc)
    subprocess.run(command, check=False)
    return (datetime.now(timezone.utc) - start).total_seconds()


def read_junit(path):
    """Read JUnit results and return counts plus the slowest test cases."""
    if not Path(path).exists():
        return None
    root = ET.parse(path).getroot()
    suite = root if root.tag == "testsuite" else root.find("testsuite")
    passed = 0
    failed = 0
    skipped = 0
    expected_failures = 0
    slow = []
    for case in suite.iter("testcase"):
        elapsed = float(case.get("time", 0))
        name = case.get("classname", "") + "::" + case.get("name", "")
        slow.append((name, elapsed))
        if case.find("failure") is not None or case.find("error") is not None:
            failed += 1
        elif case.find("skipped") is not None:
            skipped_case = case.find("skipped")
            skipped_info = (
                skipped_case.get("type", "") + skipped_case.get("message", "")
            ).lower()
            if "xfail" in skipped_info:
                expected_failures += 1
            else:
                skipped += 1
        else:
            passed += 1

    return {
        "collected": passed + failed + skipped + expected_failures,
        "passed": passed,
        "failed": failed,
        "skipped": skipped,
        "expected_failures": expected_failures,
        "total_seconds": round(float(suite.get("time", 0)), 1),
        "slowest": [
            (name, round(elapsed, 1))
            for name, elapsed in sorted(slow, key=lambda row: -row[1])[:5]
        ],
    }


def _coverage_layer(filename, package):
    """Return the package layer for a coverage filename."""
    parts = Path(filename).parts
    try:
        package_index = parts.index(package.name)
    except ValueError:
        return "(other)"
    if len(parts) > package_index + 2:
        return parts[package_index + 1]
    return "(package root)"


def read_coverage(path, package):
    """Read coverage.py output and aggregate totals by package layer."""
    coverage_path = Path(path)
    if not coverage_path.exists():
        return None
    data = json.loads(coverage_path.read_text(encoding="utf-8"))
    totals = data["totals"]
    by_layer = defaultdict(Counter)
    for filename, info in data["files"].items():
        summary = info["summary"]
        layer = _coverage_layer(filename, package)
        for key in (
            "covered_lines",
            "num_statements",
            "covered_branches",
            "num_branches",
        ):
            by_layer[layer][key] += summary.get(key, 0)

    layer_metrics = {}
    for layer, values in by_layer.items():
        statements = values["num_statements"]
        branches = values["num_branches"]
        layer_metrics[layer] = {
            "statements": statements,
            "line_percent": (
                round(100 * values["covered_lines"] / statements, 1)
                if statements
                else None
            ),
            "branch_percent": (
                round(100 * values["covered_branches"] / branches, 1)
                if branches
                else None
            ),
        }
    return {
        "line_and_branch_percent": round(totals["percent_covered"], 1),
        "statements": totals["num_statements"],
        "covered_lines": totals["covered_lines"],
        "branches": totals.get("num_branches"),
        "covered_branches": totals.get("covered_branches"),
        "by_layer": layer_metrics,
    }


def _max_complexity_value(complexity):
    """Return the cyclomatic complexity of the highest-complexity block."""
    max_block = complexity.get("max")
    return max_block.get("cc") if isinstance(max_block, dict) else None


def _print_summary(result):
    """Print the main measurements from a completed metrics result."""
    size_metrics = result["size"]
    complexity = result["complexity"]
    maintainability = result["maintainability"]
    docs = result["docstrings"]
    print("\nLab 11 metrics written to lab11_metrics.json")
    print(
        f"Files {size_metrics.get('files')} | LOC {size_metrics.get('loc')} | "
        f"SLOC {size_metrics.get('sloc')} | classes {size_metrics.get('classes')} | "
        f"functions {size_metrics.get('functions')} | methods {size_metrics.get('methods')}"
    )
    print(
        f"Average CC {complexity['average']} | "
        f"max CC {_max_complexity_value(complexity)} | "
        f"MI average {maintainability['average']} | "
        f"docstring {docs['percent']}%"
    )
    if result.get("pylint"):
        pylint_metrics = result["pylint"]
        print(
            f"Pylint average {pylint_metrics['average']} | "
            f"files below 8.0: {len(pylint_metrics['below_8'])}"
        )
    if result["coverage"]:
        print(
            f"Coverage {result['coverage']['line_and_branch_percent']}%"
        )


def _collect_metrics(root, package, tests, include_tests, skip_pylint):
    """Collect requested metrics and return the report data."""
    size, by_layer, complexity, maintainability, docs = measure_code(package)
    result = {
        "date": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "python": sys.version.split()[0],
        "package": str(package),
        "size": size,
        "size_by_layer": by_layer,
        "complexity": complexity,
        "maintainability": maintainability,
        "docstrings": docs,
        "test_code": measure_tests_size(tests),
        "git": measure_git(root, package),
    }
    if not skip_pylint:
        result["pylint"] = measure_pylint(package)
    if include_tests:
        result["pytest_wall_seconds"] = round(run_tests(package, tests), 1)
    result["junit"] = read_junit("lab11_junit.xml")
    result["coverage"] = read_coverage("lab11_coverage.json", package)
    return result


def main():
    """Collect requested metrics, write JSON, and print a short summary."""
    parser = argparse.ArgumentParser()
    parser.add_argument("--package")
    parser.add_argument("--tests-dir", default="tests")
    parser.add_argument(
        "--tests",
        action="store_true",
        help="run pytest with coverage first",
    )
    parser.add_argument("--skip-pylint", action="store_true")
    args = parser.parse_args()
    root = Path.cwd()
    package = find_package(root, args.package)
    tests = Path(args.tests_dir)
    result = _collect_metrics(
        root,
        package,
        tests,
        args.tests,
        args.skip_pylint,
    )
    Path("lab11_metrics.json").write_text(
        json.dumps(result, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    _print_summary(result)


if __name__ == "__main__":
    main()
