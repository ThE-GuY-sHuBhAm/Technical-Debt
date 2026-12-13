# TDEA Source Inventory and Preliminary Baseline Audit

Oct 22, 2026 · @Shubham

**Revision 4, after reading the code.** Every governing document you have is now inventoried, and I cloned the public repository read-only and ran it. Neither the SRS v2.3 nor the Freeze is signed (CL-01), and no architecture document or final RG1/RG10 protocol has been written yet.

The repository is ahead of the plan's records: main is at 519d13d (19 Oct), which includes Day 8 and part of Day 9. On Python 3.11 its suite passes with 1,179 tests and 38 strict expected failures. The Pylint, pydocstyle and coverage gates also pass. Real RG1 runs are still blocked by CL-03, and the web product (FR-01 to FR-47) is mostly unbuilt.

This is a read-only review: nothing was implemented, no specification was changed and no baseline is approved.

## 1. What was searched

- **Project shared folder:** 12 files.
- **The 11 files re-sent in chat:** all byte-identical to the project-folder copies.
- **Source pack** (16 files): 9 were duplicates; the new ones were the Freeze, an early export of the Execution Plan, the gap analysis, the handoff specification and the integration analysis.
- **TDEA Execution Plan v1.0.docx** (SHA-256 c75ac0f5…): progress records up to 13 Oct. Its 109-row Gap matrix tab is not in the .docx export.
- **TDEA v2.3 Change Log and Traceability Audit.docx** (SHA-256 acf8ad7f…): read in full.
- **Google Drive:** only a copy of the evidence gate report.
- **GitHub:** github.com/ThE-GuY-sHuBhAm/Technical-Debt, cloned read-only on 22 Oct after you made it public. I installed it into a separate Python 3.11 virtual environment (Pylint 4.1.1, astroid 4.3.3, radon 6.0.1), then ran the test suite, the Pylint and pydocstyle gates and per-package coverage. Nothing was changed or pushed.

## 2. Source inventory

| # | Required artifact | Exact file | Version / ID | Accessible? | Authoritative? |
| --- | --- | --- | --- | --- | --- |
| 1 | SRS | SRS\_TechnicalDebtEvaluator\_v2.3.pdf / .docx | TDEA-SRS-v2.3, 5 Oct 2026 | Yes | The issued requirements baseline, a projection of the Freeze at rev 116. **Unsigned**: you have confirmed no signed copy exists (CL-01). |
| 2 | Specification Freeze | TDEA specification freeze v1.0.docx | Freeze v1.0, 5 Oct 2026 (rev 116 per the Change Log) | Yes | Its content is the source of truth for SRS v2.3. **Unsigned** (CL-01), so by its own Appendix B it has not formally taken effect. |
| 3 | Requirements workbook | TestCases\_TechnicalDebtEvaluator\_v1.2.xlsx | v1.2, 5 Oct 2026 | Yes | Yes. No test has been executed. |
| 4 | v2.3 Change Log and Traceability Audit | TDEA v2.3 Change Log and Traceability Audit.docx | 5 Oct 2026 (SRS ref \[16\]) | Yes | Yes. It records audits A to G (all pass) and the 20 open items CL-01 to CL-20. |
| 5a | Class diagram | ClassDiagram\_TechnicalDebtAnalyzer.pdf | TDEA-CD-v1.1, 28 Sep 2026 | Yes | Out of date. v1.2 is owed (CL-11, US23, P4). |
| 5b | Sequence diagrams | SequenceDiagrams\_TechnicalDebtAnalyzer.pdf | TDEA-SD-v1.0, 28 Sep 2026 | Yes | Product flows only. The research sequence diagrams are owed (CL-11). |
| 5c | State transition diagrams | StateTransitionDiagrams\_TechnicalDebtEvaluator.pdf | TDEA-STD-v1.0, 5 Oct 2026 | Yes | Yes. |
| 5d | Architecture document | **Not produced yet** (your confirmation) | — | — | Freeze section 2 is the only architecture description. It is owed under CL-11 (US23, P4, 18–20 Nov). |
| 6 | Execution plan | TDEA Execution Plan v1.0.docx | v1.0, 6 Oct 2026, records to 13 Oct | Yes | Your working plan, with your decisions recorded per task. It has no formal approval record and **has not been re-approved for this audit**. The formal Project Plan and Gantt chart \[12\] lacks the Module 9 phases (CL-09). |
| 7 | Gap matrix (implementation) | "Gap matrix" tab of the Execution Plan doc | 109 rows | **No.** The .docx export holds only the main tab, so the rows and their Status values cannot be inspected. | Cannot be assessed. |
| 8 | Gap analysis (requirements) | RG1\_RG10\_Integration\_GapAnalysis\_2.md | TDEA-GA-v1.0, 1 Oct 2026 | Yes | Yes, as SRS ref \[14\]; now historical input. |
| 9 | Handoff specification | Research\_Engineering\_Handoff\_Spec.md | No version in the file; content dated 1 Oct 2026 | Yes | Yes, as SRS ref \[13\]. |
| 10 | RG1 research protocol | **Not written** (your confirmation). Latest records: Methodology\_Design\_Stress\_Test.md, PILOT\_PROTOCOL.md, the deviation log, stage2\_output.json | Pilot stage | Yes | The pilot sources govern the pilot only. A full-study protocol waits on the pre-data decisions: estimand, SESOI, W, τ, equivalence margin, repository plan and the re-pilot tracker (D5). |
| 11 | RG10 research protocol | **Not written** (your confirmation). Latest: the pilot protocol §5 and the RG10 pilot README and validation reports | Pilot stage | Yes | Pilot material only. RM-09 needs the Option B sentence in the final protocol. |
| 12 | Evidence gate archive | evidence\_gate.zip | 30 Sep 2026 | Yes | Yes. Its hash matches the deviation log. |
| 13 | Code repository | github.com/ThE-GuY-sHuBhAm/Technical-Debt | main at 519d13d, 19 Oct 2026, 15 commits | **Yes (public; cloned and tested)** | Yes, as the code of record. It is ahead of the plan's last record (section 4E). |

## 3. Consistency checks

- **Hashes.** Every hash in the RG1 deviation log matches, and every duplicate file matches byte for byte.
- **Freeze vs SRS v2.3 vs workbook v1.2.** My own comparison found FR-48 to FR-62, D-1 to D-18 and NFR-24 to NFR-27 word-for-word identical apart from cross-references. This agrees with the Change Log's audits B, C and E. The Change Log also reports FR-01 to FR-47 unchanged (audit A) and the 145 product cases unchanged cell by cell (audit F); I have not re-run those two.
- **Precedence is settled by the Change Log:** SRS v2.3 and workbook v1.2 are projections of Freeze rev 116 with no FCN applied, and any change before signing must be projected again.

**One discrepancy to reconcile.** The code rejects `lint_cache` in the RG1 run file and keeps the SRS 4.5.2 acceptance test as a strict expected failure. The recorded reasoning is that the SRS lists the key and the Freeze does not (Task 7 decision 3, tests/aggregator/test\_run\_file.py). However, the Freeze copy in the source pack does list `lint_cache: ~/.tdea/lintcache.db # optional default` in its RG1 run file. Either the copy differs from Freeze rev 116 or the reading was mistaken. Please check which revision of the Freeze the code was built against.

## 4. Baseline audit

**A. Approval: the baseline is not formally established.** No signatures exist on the Freeze or SRS v2.3 (CL-01, due at G0 on 9 Oct). Since the signing date has passed, implementation has proceeded on an unsigned baseline for about two weeks. Signing it remains your and the supervisor's call; I am not declaring it approved.

**B. Requirements consistency passes** (section 3).

**C. Architecture: ASE-09 is not met.** Class diagram v1.2, the research sequence diagrams, the architecture document, the README section and the user guide are all owed (CL-11, due P4, 18–20 Nov).

**D. Testing.** The workbook shows 0 of 165 cases executed. The plan schedules workbook execution for Days 13–14. The CI and pytest results recorded in the plan are not workbook executions.

**E. Implementation, verified against the code.** main is at 519d13d (19 Oct), two commits and six days past the plan's last record.

| Commit | Date | Plan step | Verified state |
| --- | --- | --- | --- |
| 8d80ade → 828edec | 7 Oct | Day 1 (Tasks 1–3) | Packaging, exact pins, CI on 3 OSes × Python 3.10–3.12; git\_handler FR-02/03/04/06/07/10 |
| 39709fc, 6da186d | 8 Oct | Day 2 (Task 4) | Fixtures, HistoryReader, CommitSelector, CL-03 lists v0.1 |
| cfa1583 | 8 Oct | Day 3 (Task 5) | FR-50, KeyStore, Pseudonymiser, prepare\_module, no-execution guard |
| c5d00e2, 36a4e25 | 12 Oct | Day 4 (Task 6) | FR-51 profile, research.db, lintcache.db, FR-16 helper |
| ac3fbf8 | 12 Oct | Day 5 | validate command, ItemMatcher (D-12), IntroductionDetector |
| 872056f | 12 Oct | Day 6 | run and status commands, resume, AnalysisLock, ItemTracker |
| 0e495ed | 12 Oct | Day 7 | FR-56 modes, signals, base rate, fail-closed stops |
| c283ffc | 13 Oct | **Day 8 (not in the plan records)** | FR-57 covariates, RE-13 tests, FX-RG1 v4 |
| c738a18 | 14 Oct | **Day 9 RG10 components (not in the plan)** | BundleLoader (FR-58), StaticChecker, ExecutionResultMatcher (FR-59, FR-60), FX-RG10 v1, RE-14/15/16 component tests |
| f3c4360, 519d13d | 19 Oct | **G1 decisions D6–D10, H1 (not in the plan)** | UTF-8 BOM fix; RG10 schema decisions |

**What I ran (Python 3.11):**

- **Test suite:** 1,179 passed and 38 strict expected failures. The failures map to blockers: CL-03 (versioned lists) about 30, CL-17 2, CL-14 1, the lint\_cache precedence question 1, and fixture gaps the rest.
- **Quality gates:** Pylint scores at least 8.0 on all 128 files (NFR-12); pydocstyle is clean (NFR-15).
- **Coverage:** aggregator 98.1%, analyzer 99.2%, api 99.3%, git\_handler 97.2%, all above the 70% gate (NFR-13).
- **Architecture tests:** the layer and no-execution guards pass. The RG10 code reads bundle outputs only as text and runs no generated code, so Freeze Option B holds. ("Option A" in the Day 9 commit names a scoping choice within Day 9, not the Freeze sandbox option.)
- **Not run:** Python 3.10 and 3.12, and macOS and Windows. Those rest on your CI reports.

**Built vs not built:**

- **Research engine:** FR-48 is partial (validate, run and status exist; export does not). FR-49 to FR-57 are built, but real runs are refused while CL-03 is incomplete, so RG1 has only been exercised on synthetic data. FR-58 to FR-60 exist as components, but the RG10 unit that stores records and ends a run is not built. FR-61 (counts and rates) and FR-62 (export) are not built.
- **Web product:** only git\_handler, the FR-16 isolation helper and radon SLOC exist. There is no Flask API, no product database entities (FR-19), no scoring, no dashboard, no reports and no comparison, which is most of FR-01 to FR-47 and all 63 browser test cases.

**F. Schedule.**

- **Today is G2 (22 Oct).** RM-02 (confirm D-1 to D-18), CL-03 (versioned lists), CL-04 (E0402), CL-13, CL-16 and CL-17 are all due today. After today, default changes need an FCN.
- **G3 (28 Oct):** RE-02 to RE-09 must pass and one unit must run end to end through introductions. That cannot happen while CL-03 blocks every real run. CL-15 and CL-19 (exit codes) are also due at G3.
- **CL-14 (29 Oct):** the conflict between name keys and exports changes a frozen text, so it needs all three signatories and an FCN.
- **G4 to G8 (6–20 Nov):** these depend on the harness, the RG1 re-pilot design and the remaining product work.

**G. Open items, by the Change Log's due dates.**

| Due | Items |
| --- | --- |
| Overdue (G0, 9 Oct) | CL-01 sign-off; CL-09 Gantt chart lacks Module 9; CL-12 confirmation of the 6.1 derivations. CL-02 is recorded as done in the plan (pins chosen on Day 1, and Day 4 records astroid 4.3.3 and radon 6.0.1). |
| Today (G2, 22 Oct) | CL-03, CL-04, CL-13, CL-16, CL-17, and D-1 to D-18 (RM-02) |
| G3, 28 Oct | CL-15, CL-19 |
| 29 Oct | CL-14 (FCN candidate) |
| Before P3, 10 Nov | CL-05, CL-06, CL-18, CL-20 |
| P4, 18–20 Nov | CL-11 (documents) |
| No date | CL-07, CL-08 (editorial), CL-10 (next SRS revision) |

The execution plan adds two blockers that are not CL items: how the RG10 bundle content hash is computed, and ASE-08 vs TC-131 (Python 3.10) vs NFR-24. OI-01 to OI-04 are also past their decide-by dates.

**H. RG1.** The human validation scored local-fix precision at 16/37 = 0.43 (95% CI 0.29 to 0.59), so the gate is not met. Your pre-data decisions, including the re-pilot tracker (D5), are still open.

- **If the alternative tracker runs inside TDEA:** it needs handoff item B12 adopted, a new requirement and an FCN.
- **If it runs outside TDEA:** FR-56 ships with the unvalidated flag (RM-07).

This decision is needed before the G5/G6 re-pilot. FR-56 is already being built (Day 7), so it affects work already done.

**I. RG10.** The verdict is a conditional go, and the floor action still applies. The protocol has not been written (RM-09), and G4 (6 Nov) depends on the harness.

## 5. Limitations

- The code was tested on Python 3.11 on Linux only. Other platforms and versions rest on your CI reports.
- Requirement status comes from reading the code and its tests, not from executing the workbook cases (0 of 165 executed).
- The 109-row Gap matrix tab was not available, so the plan's per-requirement status could not be compared row by row.
- Freeze sections 7 to 9 and its figures were not compared line by line; for those I rely on the Change Log's audits.

## 6. Still needed from you

1. **Today's G2 decisions:** D-1 to D-18, CL-03, CL-04 and CL-17. CL-03 is the one that unblocks every real RG1 run.
2. **The Gap matrix tab:** export it as .xlsx or .csv, or paste it.
3. **The Day 8, Day 9 and G1 decision records** (D6 to D10, H1, D9-1 to D9-9) if they exist outside the code, since the plan stops at 13 Oct.
4. **Which Freeze revision the code follows** (the lint\_cache discrepancy in section 3).

The next step is a re-baselined execution plan from commit 519d13d, for your review and approval before any implementation.
