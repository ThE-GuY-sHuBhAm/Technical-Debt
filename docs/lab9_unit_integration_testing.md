# Lab 9 — Unit Testing & Integration Testing

**Application under test:** TDEA web product (Technical Debt Evolution Evaluator)  
**Scope:** repository URL intake, commit sampling, source metrics, debt scoring, analysis storage, and REST API.  
**Excluded:** `tdea research`, RG1/RG10, the research harness, and research data.  
**Execution date:** 9 November 2026  
**Environment used:** Windows; system Python 3.14.10; pytest 9.2.0; Git 2.56.0; Pylint 4.0.8; Radon 6.0.1.

## 1. Objective and test approach

Unit tests check individual TDEA web-product components with controlled inputs. Integration tests check how the REST API, analysis service, product engine, local Git repository, metric analyzer, scorer, and product store exchange data. Test data is synthetic or from the repository's local FX-S/FX-ERR fixture builders; no public repository or research data is needed.

The project requires Python 3.10–3.12 and pins Pylint 4.1.1. The available system Python and Pylint versions do not meet those requirements. The project-local `.venv-smoke` also has no pytest installed. Results below distinguish tests that passed from tests that could not be validly completed in this environment.

## 2. Testable units and test data

| Unit | Input/test data | Expected behavior |
|---|---|---|
| URL validator (`tdea.git_handler.url_validator`) | Valid GitHub HTTPS/HTTP URLs; malformed, non-GitHub, incomplete, query-string, and non-string inputs | Valid owner/repository is parsed; invalid input returns a structured invalid-URL error; derived API/clone URLs use HTTPS |
| Commit sampler (`tdea.git_handler.commit_sampler`) | Commit lists of 100, 101, 150, and 250 entries; valid and invalid intervals | All commits are retained at or below 100; above 100, every Nth commit plus first and HEAD are retained; invalid N is rejected |
| Product metrics (`tdea.analyzer.product_metrics`) | In-memory Python module bytes, empty/invalid source, synthetic warning/error source | Radon metrics and smell density are calculated; invalid files are rejected; Pylint counts are isolated from repository configuration |
| Scoring (`tdea.aggregator.scoring`) | Hand-computed commit aggregates, constant metric values, file risk samples, classification boundaries | Normalisation, weighted debt score, deltas, classifications, patterns, risk rankings, and summary match expected values |
| API error handling (`tdea.api.api_error`, `tdea.api.app`) | Structured API errors and malformed/unknown requests | HTTP error response has the documented JSON shape and status |

## 3. Unit test cases and results

| ID | Test case | Expected result | Actual result |
|---|---|---|---|
| UT-01 | Parse accepted GitHub URL variants; reject malformed and non-GitHub URLs | Parse correct owner/repository; invalid inputs raise structured `TdeaError` | **PASS** — 15 passed (`tests/product/test_url_validator.py`) |
| UT-02 | Sample commit histories across the 100-commit threshold and reject invalid intervals | First/HEAD and interval rules hold; invalid interval raises `ValueError` | **PASS** — sampler cases included in 16 passing product-metrics tests (`tests/product/test_product_metrics.py`, Pylint-specific case excluded) |
| UT-03 | Measure synthetic Python source and edge cases | LOC/SLOC/CC/MI and smell-density values match expected; invalid files raise expected errors | **PASS** — metric and sampler cases in the same 16 passing tests |
| UT-04 | Aggregate hand-computed metrics and score sequences | Weighted scores, deltas, classifications, risk ranks, and summaries equal expected values | **PASS** — 12 passed (`tests/product/test_scoring.py`) |
| UT-05 | Check API error formatting and status handling | Error body contains type, cause, action; status matches case | **PASS** — 6 passed (`tests/api/test_api_error.py`) |
| UT-06 | Count synthetic Pylint messages in isolated mode | Expected warning/error/convention counts; repository `pylintrc` hook is not run | **FAIL in this environment** — 0 counts returned for the bad-file fixture; detected Pylint is 4.0.8, but project pins 4.1.1. Not confirmed as an application defect; rerun with the pinned tool version. |

### Unit execution record

The following commands were run with the available system Python:

```text
python -m pytest tests/product/test_url_validator.py -q
  15 passed
python -m pytest tests/product/test_product_metrics.py -q -k "not pylint_counts_by_category_in_isolation"
  16 passed, 1 deselected
python -m pytest tests/product/test_scoring.py -q
  12 passed
python -m pytest tests/api/test_api_error.py -q
  6 passed
```

The omitted Pylint case was run separately as part of the initial unit run and failed as recorded in UT-06. Pytest emitted a `PytestRemovedIn10Warning` from the installed `anyio` plugin; it did not affect passing cases.

## 4. Integration points and dependencies

```text
REST API (Flask routes)
  → AnalysisService (request validation, run coordination, cache)
    → ProductEngine (URL parsing, local clone, history and sampling)
      → ProductAnalyzer / Radon / Pylint
    → scoring (aggregate and debt score)
    → ProductStore (SQLite persistence)
  → API read/export routes (JSON, CSV, PDF)
```

Test data for integrated analysis is created locally by the FX-S fixture (12 commits) and FX-ERR fixture (files with mixed valid/invalid Python). `StubClient` replaces only the GitHub accessibility check; fixture cloning and the analysis pipeline are intended to remain real and local.

## 5. Integration test cases and results

| ID | Integration case | Expected result | Actual result |
|---|---|---|---|
| IT-01 | Invalid URL through `AnalysisService.submit` into product-engine validation | Request is refused with three-part error before Git access or persistence | **PASS** — 3 cases passed (`tests/product/test_analysis_service.py -k invalid_urls_are_refused_before_anything_runs`) |
| IT-02 | FX-S analysis through service → local clone/history → analyzer/scorer → SQLite store | 12 commits complete, metrics/scores stored, audit entry written, clone removed | **NOT VERIFIED** — fixture run ended with stored status `Error` / `Clone failed`; test environment did not complete local fixture cloning |
| IT-03 | Re-submit analyzed repository and read cached overview | Cached response returned without rerunning analysis | **NOT VERIFIED** — depends on IT-02 completing; the initial analysis was stored as an error |
| IT-04 | FX-ERR analysis isolates bad files and stores valid file metrics | Analysis completes with expected per-file error count and valid metrics | **NOT VERIFIED** — fixture clone did not complete |
| IT-05 | API submission → analysis completion → commits, high-risk, CSV/PDF, comparison endpoints | Expected response bodies and exports include stored fixture data | **NOT VERIFIED** — API module's setup uses IT-02/IT-04 fixtures, which were not successfully prepared |
| IT-06 | API error/status route behavior | Correct structured error responses for bad requests and unknown routes | **PARTIAL PASS** — API error unit cases passed; the full API integration module produced 9 passed and 9 failed because its fixture analyses did not complete |

## 6. Defect report and retesting

| Defect ID | Observation | Severity/status | Corrective action | Retest result |
|---|---|---|---|---|
| ENV-01 | Available interpreter is Python 3.14.10 although `pyproject.toml` supports Python 3.10–3.12; installed Pylint 4.0.8 differs from the pinned 4.1.1. The Pylint isolation case returned zero counts. | Environment blocker; application defect not established | Run in a project environment using Python 3.11 (recommended by README for research; 3.10–3.12 supported for product) and install project dependencies from `pyproject.toml`, including Pylint 4.1.1. | **Pending** — matching runtime/tool versions unavailable in this session. |
| ENV-02 | Local FX fixture clone failed in the service pipeline and was reported as `Clone failed`; this caused dependent cache and API fixture checks to fail. | Environment blocker / integration status unresolved | Rerun local fixture integration under the supported runtime and capture the underlying Git command failure if it persists. | **Pending** — no code change made because the failure has not been isolated to application behavior. |

After identifying the version mismatch and failed fixture setup, passing unit tests were rerun individually, and invalid-URL service integration was rerun. Those reruns passed (UT-01 through UT-05 excluding UT-06; IT-01). The Pylint isolation case and full pipeline/API integration remain pending retest under a supported environment.

No application source was changed. No confirmed product defect was corrected in this run.

## 7. Test summary

- **Passed:** 52 tests across URL validation, commit sampling/metrics (excluding the isolated Pylint case), scoring, API error handling, and invalid-URL service integration.
- **Failed:** 1 unit case (Pylint count behavior under the detected non-pinned Pylint version); full fixture-backed integration runs were not successful.
- **Blocked/not verified:** end-to-end repository analysis and the dependent API data/export flows.
- **Overall status:** Partial. Unit behavior is verified for the passing component cases. Integration success cannot be claimed until FX-S/FX-ERR run to completion with the supported Python and dependency versions.

## 8. How to complete the pending retest

From a project environment with Python 3.10–3.12 and the declared dependencies installed:

```powershell
python -m pytest tests/product/test_url_validator.py tests/product/test_product_metrics.py tests/product/test_scoring.py tests/api/test_api_error.py -q
python -m pytest tests/product/test_analysis_service.py -q
python -m pytest tests/api/test_web_api.py -q
```

Record the actual summaries and any remaining Git clone error in the retest table before submitting the lab.
