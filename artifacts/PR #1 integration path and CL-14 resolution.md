# PR #1 integration path and CL-14 resolution

Oct 23, 2026 · @Shubham

This is a private review note for Shubham. Nothing in it has been published to GitHub. PR #1 is open and unmerged. No branch was created or pushed, and no code, SRS, Freeze, threshold or test was changed.

## Summary

- **PR description.**
  - The live description already reflects head 357ecde. It was edited at 09:46 UTC and has no old figures, so the earlier text you saw was probably a cached page.
  - It is still incomplete: it lacks the final CI result, 7 of the 11 missing fixtures, several open decisions, and the formal workbook status.
  - A corrected draft is ready for your approval: pr1\_description\_draft.md.
- **Product-only PR.**
  - The product backend and dashboard can be separated safely from all research work, not only from FR-62. The research commits all build on the FR-62 commit, so FR-62 cannot be split out on its own.
  - The product PR would take 6d10183, 313435e and d882c06, plus part of 357ecde.
  - It needs one mechanical `cli.py` conflict resolution and README and open-decisions edits.
  - A simulated product-only tree passed 1282 tests (4 skipped, 38 xfailed), the Pylint gate and pydocstyle.
- **Recommended path:** prepare a separate, dependency-safe product PR, keep PR #1 open for the research work, and take CL-14 through a formal FCN in parallel.
  - Resolving CL-14 alone would not unblock PR #1. CL-01 sign-off and the exit-code FCNs (CL-15(b), CL-19) block it too.
  - The product needs only your product-level decisions.
- **CL-14** needs CL-01 sign-off first. After that, an FCN (proposed FCN-02) signed by Shubham Shaw, Diya Ghosh and Jayapradha J amends FR-62, SRS 4.5.4, Appendix C and RE-19 to follow Decision 2. My estimate of the effort is about 0.5 dev-day.

**Waiting on you:**

1. Approve, or change, the PR description draft before I publish it.
2. Choose the integration path. If you choose path B, I will create the product branch and PR only after you approve that step.
3. Decide whether to put the CL-14 FCN to the three signatories.

## 1. PR description discrepancy

**What I verified on GitHub (23 Oct, about 10:15 UTC).** PR #1 has head `357ecde` and 8 commits: 9f27ff4, 37e5368, 2404ec1, 6d10183, 313435e, 16a7f1f, d882c06 and 357ecde. The live description was last edited at 09:46:08 UTC, after 357ecde was pushed. It does not contain the old "RE-20 gap" or the earlier 1299-passed figure; it already describes the RE-20 work and the 1335 / 4 / 37 local result. The screen you saw was most likely a cached view from before 09:46. A hard refresh of the PR page should show the current text.

**Latest CI on 357ecde.** All 28 check runs succeeded, 14 on push (run 39931835341) and 14 on pull\_request (run 39931826121). The live GitHub API job passed 4 of 4 with none skipped. These results are posted in [the PR comment](https://github.com/ThE-GuY-sHuBhAm/Technical-Debt/pull/1#issuecomment-6362114570), not in the description.

**The current description is still incomplete.** Measured against the decision sheet, these are its gaps:

- It says "the CI matrix is reported in a PR comment once it completes" rather than giving the result.
- It lists 4 missing fixtures. There are 11.
- Its decision list leaves out the following:
  - CL-03, CL-04, CL-13, CL-16 and CL-17 as separate gates (they are mentioned only inside the CL-01 line);
  - CL-18;
  - the RG1 run-file readings;
  - the RG10 bundle content hash;
  - the fact that CL-01 sign-off must come before any FCN.
- It does not say that the formal workbook record is empty, or that 106 cases were not assessed.
- It does not mention TC-131.

**The corrected draft** is pr1\_description\_draft.md. It has not been published. Compared with the live text, it:

- gives the final CI result and the live FR-03 result;
- lists all 11 fixtures and every open decision group;
- puts sign-off and the FCN items first among the merge gates;
- states the workbook position: 35 of 39 cases pass, 1 is partly executed, 3 are not executed, 106 were not assessed, the 63 browser cases are not executed, and nothing is formally recorded;
- keeps every research claim at "synthetic fixtures only, RG1 and RG10 not answered".

It contains no pilot figures and nothing from the private readiness audit.

One follow-up comes with it. `docs/verification/open-decisions.md` in the repo does not yet list CL-18 confirmation, the run-file readings, the bundle hash or the fixture list. The draft says so openly. Updating that file is a documentation change, and I will not make it without your approval, because you asked for no code or specification changes yet.

## 2. Dependency assessment: a product-only PR without FR-62

**Finding:** the product backend and dashboard can be separated from the research work safely.

- They depend only on code that is already on main and that the research commits do not change.
- A simulated product-only tree passed the full suite and both quality gates.
- One file conflict and some documentation edits are needed.
- **Nothing was created or pushed.** The simulation was a plain file export, not a git branch.

### Commits

| Commit | Content | Product PR? |
| --- | --- | --- |
| 9f27ff4 | research: FR-62 RG1 export | **No.** This is the disputed export |
| 37e5368 | research: RG10 run unit and FR-61 | No. It builds on 9f27ff4's `cli.py` and `research_service.py` changes |
| 2404ec1 | research: RG10 export and RE-20 tests | No. It depends on 9f27ff4 and 37e5368 |
| 6d10183 | Product backend (20 files) | **Yes** |
| 313435e | Dashboard, Cancel and README (36 files) | **Yes**, with README edits |
| 16a7f1f | research: RE-20 cache hits | No. It depends on 2404ec1 and the research `cli.py` changes |
| d882c06 | Workbook TC-034 to TC-085 tests and the `scoring.py` labels | **Yes**, unchanged |
| 357ecde | FR-03 live tests, CI job, README CR-01 text, open decisions | **Partly.** See below |

Splitting only FR-62 out, while keeping the RG10 and RE-20 research work, is not safe. Every later research commit builds on 9f27ff4. The clean cut is product versus research.

### Files in the product PR

- **6d10183, applied as is apart from `cli.py`:**
  - `tdea/aggregator/`: `analysis_service.py`, `product_models.py`, `product_store.py`, `results.py`, `scoring.py`;
  - `tdea/analyzer/`: `analysis_engine.py` (4 lines), `product_analyzer.py`, `product_engine.py`, `product_metrics.py`;
  - `tdea/api/`: `app.py`, `cli.py`, `report_builder.py`, `routes.py`;
  - `tdea/git_handler/`: `commit_sampler.py`, `local_repository.py`;
  - tests: `tests/api/test_web_api.py`, `tests/fixtures/product_support.py`, and `tests/product/` (`test_analysis_service.py`, `test_product_metrics.py`, `test_scoring.py`).
- **313435e, applied as is apart from `README.md`:**
  - `dashboard/` sources, including `package.json` and `package-lock.json`, and the build in `tdea/api/dashboard/`;
  - `pyproject.toml` (package data), `.gitignore`;
  - `analysis_service.py`, `results.py`, `app.py` and `routes.py` (Cancel);
  - `tools/check_dashboard_paths.py`, its test, and `tests/api/test_dashboard_build.py`.
- **d882c06, unchanged:** `scoring.py`, `tests/product/test_scoring.py`, `tests/product/test_workbook_cases.py`, `docs/verification/workbook-metric-scoring-cases.md`.
- **From 357ecde:** `.github/workflows/ci.yml` (the live-github job) and `tests/product/test_github_live.py`, unchanged. Two files from it need edits: the CR-01 and FR-03 README text, and `docs/verification/open-decisions.md` (see the edits list below).

### Dependencies checked

- **Shared modules.** The product modules import only these modules from the rest of `tdea`, all present on main at 519d13d:
  - `research_models` (`iso_utc`, `canonical_json`);
  - `research_store` (`open_sqlite`);
  - `lock` (`AnalysisLock`, `LockUnavailable`).

  None of the four research commits changes those three modules.
- **Product test fixtures** (`make_fx_product.py`, `repo_builder.py`, `test_fx_product.py`) are already on main at 519d13d. They were added in 828edec and 39709fc.
- **The shared single-analysis lock (CON-03)** is on main and used unchanged by both services. The product's 6d10183 changes to `analysis_engine.py` and `local_repository.py` sit under the existing research tests, and those tests passed in the simulation.
- **The dashboard guard** (`check_dashboard_paths.py`) checks commit messages. The product PR has no `research:` commits, so it passes. On PR #1 the guard keeps checking the research commits as before.

### Conflicts and edits the split needs

1. **`tdea/api/cli.py`: one rejected hunk.** 6d10183 inserts the `serve` sub-command directly after the `export` sub-command, and `export` was added by 9f27ff4. Without 9f27ff4, that hunk has no anchor. The fix is mechanical: insert the same `serve` parser before `return parser, research` and add `_serve()` unchanged. The dispatch hunk (`if args.command == "serve"`) applies cleanly. No logic changes.
2. **`README.md`:**
   - Line 84 documents `tdea research export … # FR-62`, which would not exist on main.
   - Line 10 says the research engine covers FR-48 to FR-62, but main lacks FR-61, FR-62 and the RG10 run.
   - Both lines must say only what main contains.
3. **`docs/verification/open-decisions.md`:**
   - Its CL-14, CL-18 and CL-20 rows cite code that would not be in the product PR (`research_export.py`, `rg10/counts.py`, `rg10_job.py`).
   - The product PR should carry the product, CR-01 and FR-03 sections.
   - The research rows stay with PR #1.

### Simulation result

I built the tree as follows:

1. Export main at 519d13d.
2. Apply 6d10183, 313435e and d882c06.
3. Hand-resolve the `cli.py` hunk.
4. Add `ci.yml` and the live test from 357ecde.

The README was left as committed in 313435e for the test run. On Python 3.11:

| Check | Product-only tree | Full branch (357ecde) |
| --- | --- | --- |
| pytest | **1282 passed, 4 skipped, 38 xfailed** | 1335 passed, 4 skipped, 37 xfailed |
| Pylint, every file ≥ 8.0 (NFR-12) | 148 files, 0 below 8.00 | 159 files, 0 below |
| pydocstyle (NFR-15) | clean | clean |

The differences are as expected:

- The 53 fewer passes are the research tests added by the four research commits.
- The one extra xfail is `test_exploratory_fields_are_marked_in_the_data_dictionary` (RE-13). On main it is a strict xfail marked "BLOCKED: FR-62 and CL-14". It stays honestly blocked rather than being skipped or weakened.
- The 4 skips are the live FR-03 tests, which need network access to GitHub. In CI they ran and passed on the full branch.

The macOS, Windows and other Python versions were not run in the simulation. A real product branch would get the full CI matrix.

### Risks

- **New commit SHAs.** Cherry-picked product commits get new hashes, so the evidence recorded against 357ecde (the CI runs and the PR comment) does not carry over. The product PR needs its own CI run and evidence.
- **Two branches with the same product code.** Until the product PR merges, a product fix made on one branch must be copied to the other. Mitigation: freeze product changes on `sprint-implementation` while the product PR is open.
- **Bringing main back into PR #1.** After the product PR merges, `sprint-implementation` needs main merged in. Git will meet the same `cli.py` region again, and the resolution is to keep both `export` and `serve`. Merging rather than rebasing avoids rewriting reviewed history.
- **Documentation drift.** The README, `open-decisions.md` and the two PR descriptions must each say only what their branch contains. I would check every claim against its branch before publishing either PR.
- **No architectural change.** Module boundaries, the lock, the stores and the frozen research code on main are untouched. No test is skipped, removed or weakened. The privacy controls, the NFR-26 no-execution rule and the reproducibility tests on main stay as they are.

## 3. The two integration paths

|  | A. Keep PR #1 whole and resolve CL-14 formally | B. Separate product PR; PR #1 kept for research |
| --- | --- | --- |
| What must be signed off before anything merges | CL-01 sign-off by all three signatories, then FCNs for CL-14, CL-15(b) and CL-19 (exit 4), and for CL-05, CL-06 and CL-20 if they are settled by changing frozen behaviour; plus every product decision | Product PR: your product-level decisions only (OI-01 to OI-06, TC-048, CR-01 and the fixture position). FR-01 to FR-47 are not frozen items, so no FCN is involved. Research PR: the same research gates as path A |
| Does resolving CL-14 unblock the merge? | No. CL-14 is one of at least three FCN items, and CL-01 comes first | Not for the product. It is still needed for the research PR |
| Code risk | None new; the branch stays as it is, green on 28 checks | One `cli.py` conflict and README/doc edits, measured in section 2; new commit SHAs for the product commits; a later merge of main back into the research branch |
| Review cost | One large PR (9,677 added lines across 80 files and 8 commits) mixing two approval tracks | Two PRs. The product PR has about 7,300 added lines (1,759 of them in dashboard/package-lock.json) and one approval track. The research PR shrinks to its 4 research commits (about 2,300 lines) once main has the product |
| What it changes in the frozen specs, thresholds or tests | Nothing | Nothing. The product PR leaves out research code and tests rather than altering them |

### Recommendation: path B, with CL-14 still taken through the FCN process

Path A ties the product, which needs only your decisions, to the research engine, which needs CL-01 sign-off and at least three FCNs signed by all three signatories. Resolving CL-14 on its own would not make PR #1 mergeable, because CL-15(b) and CL-19 would still hold it. Path B lets the product reach a merge decision as soon as you have decided the product items, without touching the frozen research specification.

CL-14 still needs the FCN in section 4 under either path, because the research PR cannot merge without it.

**Conditions for path B:**

1. Nothing is created or pushed until you approve.
2. The product PR is built from 6d10183, 313435e and d882c06, plus a product-only commit taken from 357ecde. The exact contents are in section 2.
3. The product PR's description states the same product gates as the draft: OI-01 to OI-06 provisional, CR-01 pending, TC-048, the 11 fixtures, no formal workbook record, and CL-01 unsigned.
4. PR #1 stays open and unchanged until the product PR is merged. After that, main is merged into `sprint-implementation`, with no rebase or force-push, so the reviewed history is kept and PR #1 shows only the research work.

**When path A would be better:** if all three signatories can meet before 29 Oct and sign CL-01 and the FCNs (CL-14, CL-15(b) and CL-19) together, the split adds work without saving time.

## 4. CL-14 resolution

### The exact conflict

- **FR-62 (Freeze; SRS v2.3 statement and section 4.5.4):** the export writes "one file per entity of Appendix C except the lint cache". Record files hold "identity keys only".
- **Appendix C, commit entity:** the commit row holds "four identity keys": author name, author e-mail, committer name and committer e-mail.
- **Freeze Decision 2:** the location table says that exports carry "author\_id and committer\_id (the e-mail keys) … name keys are not exported". The six-question answer says: "Never exported: raw values, name keys, the key."

Read literally, FR-62 exports all four keys in commit.csv, and Decision 2 forbids two of them. Neither text names an exception, and SRS v2.3 copies both unchanged. Change log CL-14 classes this as an FCN candidate, to be decided before the FR-62 work package (29 Oct).

There is a second, smaller mismatch in the column names:

- Decision 2 calls the exported e-mail keys `author_id` and `committer_id`.
- Appendix C and the code store them as `author_email_key` and `committer_email_key`.
- The covariate entity does use `author_id`.

The FCN should settle the names as well.

**What the branch does now (unchanged, provisional).** `tdea/aggregator/research_export.py` defines `PROVISIONAL_CL14 = ("author_name_key", "committer_name_key")` and leaves those two columns out of commit records. Commits keep `author_email_key` and `committer_email_key`, which the data dictionary describes as author\_id and committer\_id. RE-19's privacy test asserts that the name-key columns are absent. That assertion goes beyond RE-19's written expected result, and it holds only while the reading is provisional.

### Who must sign

Freeze Appendix B says: "A change to any frozen item (architecture, FR-48 to FR-62, NFR-24 to NFR-27, data model, bundle interface, RE-01 to RE-20) needs all three signatories and is logged as a freeze change note, FCN-01 onwards, with the reason, affected IDs and effort in dev-days." FR-62, the data model and RE-19 are all frozen items, so CL-14 needs all three signatories:

| Name | Role |
| --- | --- |
| Shubham Shaw | Product Owner |
| Diya Ghosh | Scrum Master |
| Jayapradha J | Faculty Supervisor |

**Prerequisite: CL-01.** The Freeze's sign-off table is blank, and change control applies "after sign-off". An FCN cannot amend a document that has not taken effect. The order is therefore:

1. Sign the Freeze (CL-01).
2. Sign the CL-14 FCN.

Both can happen at the same meeting, provided the sign-off is recorded first.

The RM side's free-change window ended on 22 Oct, and it covered only D-1 to D-18 and the rule lists, not FR-62. Because NFR-27 privacy and the RM ethics plan are involved, I would also record the supervisor's agreement explicitly in the FCN rather than rely on the signature alone.

### The Freeze Change Notice needed

**Number:** FCN-02. FCN-01 is already reserved for the pre-drafted FR-57 contingency. If FCN-01 is never applied, the signatories may still prefer to keep the number reserved, and their numbering decision governs.

**Title:** FR-62: name keys are not exported (aligns FR-62 with Decision 2).

**Reason:**

- FR-62 and Decision 2 contradict each other.
- The proposed resolution follows Decision 2, the more privacy-preserving text. It matches NFR-27 and the Freeze's own statement that "pseudonymised is not anonymous".
- Exporting name keys would add a second identity signal per commit and nothing in FR-56 or FR-57 needs the name keys outside the store. I have checked this against the Freeze, but the RM side should confirm it against the RG1 analysis plan. Same-name and same-e-mail flags are computed from the store and exported as flags.

**Proposed change (option A, recommended):**

| Where | Change |
| --- | --- |
| FR-62 statement | After "one file per entity of Appendix C except the lint cache", add: "; the commit file leaves out the author and committer name keys, and carries the e-mail keys as author\_id and committer\_id (Decision 2)". |
| SRS 4.5.4, record-files row | The same exception. |
| Appendix C, commit entity | A note that the name keys are stored for the same-name flag and never exported. |
| RE-19 expected result | Add: "commit records have no name-key column". |
| Data dictionary convention | Exported e-mail key columns are named author\_id and committer\_id. |
| NFR-27 and Decision 2 | Text unchanged. They are listed as affected only because they are the texts being reconciled. |

**Alternative (option B, not recommended):** amend Decision 2 so that name keys are exported. This weakens the privacy position. It would need RM ethics review, and it changes the code's current behaviour.

**Affected IDs:** FR-62, NFR-27 (cross-reference only), Appendix C (commit entity), SRS 4.5.4, RE-19, the FR-62 data dictionary, and Freeze Decision 2 (cross-reference only).

**Effort (my estimate, to be confirmed by the signatories):** about 0.5 dev-day for option A. The breakdown is as follows:

- The exclusion is already implemented and tested.
- Renaming the two exported columns to author\_id and committer\_id, with the data dictionary and RE-19 updated: about 0.25 dev-day.
- Removing the "provisional" marking and recording the FCN in the change log and the next SRS revision: about 0.25 dev-day.

Option B would be about 0.5 to 1 dev-day of code and tests, plus the ethics review.

**After signature:** the code change goes in a separate commit that cites FCN-02. Until then the export stays exactly as it is, with the reading still marked provisional. I have not changed the export or any frozen text.
