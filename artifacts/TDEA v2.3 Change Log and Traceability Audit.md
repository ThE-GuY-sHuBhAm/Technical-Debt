# TDEA v2.3 Change Log and Traceability Audit

Oct 5, 2026 · @Shubham

## Summary

SRS v2.3 and workbook v1.2 are issued as projections of the TDEA Specification Freeze v1.0 (rev 116), with no FCN applied because none exists. FR-01–FR-47, NFR-01–NFR-23, the user interface, the five layers and all 145 test cases are unchanged; Module 9, NFR-24–NFR-27, D-1–D-18, RE-01–RE-20, the research data model and the Definition of Done carry the frozen texts. All seven audits pass. An independent review found no defect in the frozen texts and nine issues in wording written for this issue; all nine are fixed or flagged below. Twenty clarification items remain open (Open FCN and clarification candidates, below). Four are due at G0 on 9 Oct, led by freeze sign-off and the exact astroid and radon pins.

| Audit | Scope | Result |
| --- | --- | --- |
| A | FR-01–FR-47 unchanged | Pass: 47 of 47 identical to v2.2 |
| B | FR-48–FR-62 traced | Pass: 15 of 15 with SRS section, architecture location and RE checks |
| C | NFR-24–NFR-27 traced | Pass: 4 of 4 |
| D | RE-01–RE-20 traced | Pass: 20 of 20; 18 rewritten, RE-05 and RE-18 kept |
| E | D-1–D-18 consistent | Pass: 18 of 18 verbatim; 3 editorial notes |
| F | 145 existing cases unchanged | Pass: 0 cell, style or layout differences |
| G | Definition of Done traceable | Pass: 20 of 20 items traced; 1 depends on deliverables outside this issue |

## Deliverables

Three files and this document make up the issue; the v1.1 workbook and SRS v2.2 files are kept as they were.

| File | Holds |
| --- | --- |
| SRS\_TechnicalDebtEvaluator\_v2.3.pdf (56 pages) | SRS v2.3 (TDEA-SRS-v2.3): v2.2 layout, 62 FR and 27 NFR, new Sections 3.1.10, 4.5, 6.1–6.4 and Appendix C |
| SRS\_TechnicalDebtEvaluator\_v2.3.docx (52 pages) | The same content as an editable Word file with a live table of contents |
| TestCases\_TechnicalDebtEvaluator\_v1.2.xlsx (13 sheets) | Workbook v1.2: TC-001–TC-145 unchanged, RE-01–RE-20 per freeze section 10, updated RTM Coverage, new Definition of Done sheet; 165 cases, 89 of 89 requirements covered |
| TDEA v2.3 Change Log and Traceability Audit (this document) | Change logs, conflicts, audits A–G and open clarification items |

Source of truth: the freeze as it stood at rev 116 on 5 Oct 2026. Its sign-off table is still blank (target 9 Oct, G0), so a change made before signing must be projected again.

## Change log: SRS v2.2 → v2.3

Every change traces to the freeze; sections not listed are unchanged, including 3.1.1–3.1.8, 3.2.1–3.2.7, 4.2, 5.1, 5.2 and Figure 1.

| Section | Change in v2.3 | Freeze source |
| --- | --- | --- |
| Cover, Document Control | Version 2.3, 5 Oct 2026; revision row added; Change Control adds the FCN rule for frozen items and the RM window for D-1–D-18 until 22 Oct | Appendix B |
| 1.2 Scope | Product description kept; research sentences replaced by the frozen research scope paragraph and the “outside TDEA” sentence; runtime-analysis exclusion replaced | Section 1; 5.3 |
| 1.3 Glossary | 44 → 69 entries: 25 added, 11 revised, sorted alphabetically | Section 6 |
| 1.4 References | \[11\] → workbook v1.2; \[15\] freeze and \[16\] this audit added | — |
| 1.5 Overview | Points to 3.1.10, 4.5, 6.1–6.4 and Appendix C | — |
| 2.1 Product Perspective | Research paragraph rebuilt from the architecture lead and reuse sentence; research-modules-by-layer table and five architecture rules added | Section 2 |
| 2.2 Functions | F-09: “pseudonymised for release” → “pseudonymised at ingestion” | Decision 2 |
| 2.4 Environment | Runtime: research runs in a virtual environment; static analysis: astroid and radon pinned to exact versions | Appendix A |
| 2.5 Constraints | No runtime AI: outputs generated and executed by the research harness; Headless engine: never executes model-generated code | Decision 1; NFR-26 |
| 2.6 Assumptions | Last assumption replaced | Section 5 |
| 3 intro, conventions | Intro names the frozen sources; Sprint row gives phases P0–P4 with dates and gates | Section 12 |
| 3.1.9 Module 9 | FR-48–FR-62 replaced by the 15 frozen cards (statement, inputs, outputs, constraints, acceptance), Must, Test, phase | Section 3 |
| 3.1.10 (new) | Frozen defaults D-1–D-18 | Section 3 |
| 3.2.8 Research Engine | NFR-24–NFR-27 replaced; NFR-26 and NFR-27 retitled; verification column names the RE checks | Section 4 |
| 4.1 User Interfaces | Command-line row: validate, run, status, export; three-part errors; run identifier, progress, exit codes 0–4 | Appendix A |
| 4.3 Software Interfaces | radon (exact pin), pylint (research invocation), SQLite (research.db, lintcache.db); PyYAML row added; Sandbox row → Research harness row | Section 5; Appendix A |
| 4.4 Communication | “No other hosts”: sandbox sentence deleted | Section 5 |
| 4.5 (new) | Command line, exit codes, run file (frozen YAML), run identifier, bundle layout, execution record, export directory; the intro names prepare\_module and tree\_sha256 as the only code crossing TDEA's boundary | FR-48, FR-58–FR-62; sections 3, 9 |
| 5.3 Ethical | Personal data and Licensing replaced | 5.1, 5.2 |
| 6 Traceability | Split into 6.1 groups (Module 9 by phase; FR-54, FR-59, NFR-27 gain RE-08, RE-14, RE-09), 6.2 RE checks and fixtures, 6.3 Definition of Done and gates, 6.4 handoff A1–C9 | Sections 10, 12, 13; Appendix A |
| Appendix A | Counts unchanged: 89 requirements, 77 Must, 11 Should, 1 Could | — |
| Appendix B | OI-08, OI-10, OI-11 closed; OI-09 unchanged; intro points to \[16\] | 5.4; section 12; D-1 |
| Appendix C (new) | Research data model: 21 entities in research.db, 2 in lintcache.db | Section 7 |

Editorial adaptations, wording otherwise verbatim: in 14 frozen texts, references to the freeze's own sections now point at this SRS, or at \[15\] where the SRS has no counterpart (“sections 8 and 9”) (section 5 → 5.3, section 7 → Appendix C, section 9 → 4.5.3, “schema below” → 4.5.2, “Decision 1/2” → “of \[15\]”, “this freeze” → “the freeze \[15\]”). The two derived 4.3 rows have capitalised first letters. The layer table adds tree\_sha256 beside prepare\_module, as FR-59 requires.

## Change log: workbook v1.1 → v1.2

Only the research sheets and the summary change; the nine product sheets are untouched.

| Sheet | Change in v1.2 | Freeze source |
| --- | --- | --- |
| SUMMARY | B6 names version 1.2 and SRS v2.3; note B28 points to the new Definition of Done sheet; FX-RG1, FX-PAIRS and FX-RG10 descriptions replaced; row added for smell\_profile.py and scopes.py; fixture rows wrapped. Totals unchanged: 145 + 20 = 165 | Section 10 |
| INPUT VALIDATION … NON-FUNCTIONAL (9 sheets) | None (Audit F) | Section 11 |
| RESEARCH ENGINE | 18 rows rewritten (name, description, steps, RTM, data, expected) from the frozen RE table; RE-05 and RE-18 keep their v1.1 content; IDs, columns, status drop-down and the C5 note unchanged | Section 10 |
| RTM COVERAGE | A2 → SRS v2.3; FR-54 → RE-08, RE-09; FR-59 → RE-14, RE-15, RE-16; NFR-27 → RE-09, RE-19; titles of FR-60, NFR-25, NFR-26, NFR-27 updated; formulas unchanged | Appendix A |
| DEFINITION OF DONE (new) | 20 items, ASE-01–ASE-11 and RM-01–RM-09, verbatim, with requirements, evidence and a Met / Not met / Pending drop-down; outside-scope note | Section 13 |

Recalculation after the edit: 256 formulas, 0 errors; Summary shows 165 cases and 89 of 89 requirements covered.

## Conflicts with the freeze and how they were resolved

Twenty texts in SRS v2.2 or workbook v1.1 contradicted the freeze. In every case the freeze text was applied and the freeze itself was left unchanged.

| # | SRS v2.2 / workbook v1.1 | Freeze | Applied in v2.3 / v1.2 |
| --- | --- | --- | --- |
| 1 | 1.2: RG10 import checks and test runs in scope | Runtime analysis fully excluded; the harness executes (5.3) | Out-of-scope item replaced |
| 2 | FR-59, FR-60: TDEA imports and tests outputs in its sandbox | Option B: TDEA verifies harness records by module and tree SHA-256 | Frozen FR-59; FR-60 retitled Test-outcome recording |
| 3 | NFR-26 Sandboxed execution | NFR-26 Non-execution of generated code | Replaced |
| 4 | NFR-27, FR-62, F-09: identities pseudonymised in released exports only | Pseudonymisation at ingestion with an HMAC key (Decision 2) | NFR-27, FR-62 replaced; F-09 reworded |
| 5 | Glossary: Sandbox as a TDEA component; Insertable via the sandbox import; Research store | Revised definitions | 11 definitions replaced |
| 6 | 4.3 Sandbox row; 4.4 sandbox sentence | Research harness row, PyYAML row; sentence deleted | Applied |
| 7 | 5.3 Personal data: raw identities stored locally | Text 5.1 | Replaced |
| 8 | FR-53: “count thresholds” for repeated keys | Exact matching rule (D-12) | Replaced |
| 9 | FR-52: results keyed by profile and parameters | Keyed by run; lint cache in lintcache.db | Replaced |
| 10 | NFR-24: MD5 over three runs | SHA-256; exit 3 on version mismatch; astroid and radon pinned | Replaced |
| 11 | NFR-25: cache by blob and profile | lintcache.db keyed by blob, file name and profile hash; unit defined | Replaced |
| 12 | FR-48: run, evaluate, export; no exit codes | validate, run, status, export; exit codes 0–4 | Replaced; 4.5.1 added |
| 13 | 4.1 command-line row | Appendix A wording | Replaced |
| 14 | Conventions and RTM: Module 9 sprints provisional (S3–S6) | Phases P0–P4 and gates G0–G8 | Phases in Sprint column; OI-10 closed |
| 15 | 2.4: radon ≥ 6.0 only | astroid and radon pinned exactly; virtual environment | Rows updated |
| 16 | OI-08 proposed a Linux-only exemption; OI-10 and OI-11 open | OI-08, OI-10 closed; OI-11 closed by D-1 | Closed with the frozen texts |
| 17 | 2.6 assumption and 2.5 constraints silent on execution | Harness executes in its own sandbox | Replaced or extended |
| 18 | Workbook RE-02, RE-09, RE-19: raw trailers stored, pseudonyms only in released files | Keys at ingestion | Rows rewritten |
| 19 | Workbook RE-07, RE-11, RE-16, RE-17, RE-20: count threshold, OI-11 proposal, sandbox import and execution, MD5 | D-12, D-1, records, non-execution, SHA-256 | Rows rewritten |
| 20 | Workbook RTM: FR-54, FR-59, NFR-27 test lists; FR-60, NFR-25–NFR-27 titles | Appendix A (traceability row) | Updated |

## Audit A — FR-01 to FR-47 unchanged

Pass. The SRS source content of v2.3 was compared field by field with v2.2 (ID, title, statement, priority, verification, sprint); every product requirement is identical, including the v2.2 scope notes on FR-08, FR-19 and FR-22 that the freeze keeps.

| Item compared with v2.2 | Result |
| --- | --- |
| FR-01–FR-47 (Modules 1–8) | 47 of 47 identical |
| NFR-01–NFR-23 (Sections 3.2.1–3.2.7) | 23 of 23 identical |
| Product user interface, Section 4.1 rows 1–4 | Identical; only the intro gains a pointer to 4.5 |
| Pipeline stages and Figure 1 | Identical |
| Technical and project constraints (CON-01–CON-06, 5.2) | Identical |
| Open issues OI-01–OI-07 and OI-09 | Identical |

## Audit B — FR-48 to FR-62

Pass. Each requirement has its frozen card in SRS 3.1.9, a home in the frozen architecture, and backend checks. For all 15, the RE checks named in the card's acceptance criteria are exactly the checks whose Verifies column lists the requirement, and its RTM Coverage row reads Yes.

| FR | SRS v2.3 | Architecture (layer: modules) | Verification (workbook row) | Coverage |
| --- | --- | --- | --- | --- |
| FR-48 Run control | 3.1.9; 4.5.1–4.5.2; 6.1 | api: ResearchCli; aggregator: ResearchService, ResearchJob, AnalysisLock | RE-01 (7) | Complete |
| FR-49 History extraction | 3.1.9; 6.1 | git\_handler: HistoryReader, CommitSelector, ResearchCommit | RE-02 (8) | Complete |
| FR-50 Versions, hunks, renames | 3.1.9; 6.1 | git\_handler: HistoryReader | RE-03 (9) | Complete |
| FR-51 Lint profile | 3.1.9; 2.4; 4.3 | analyzer: ResearchProfile, ScopeResolver, PackageFilter | RE-04 (10), RE-05 (11) | Complete |
| FR-52 Store and metadata | 3.1.9; Appendix C | aggregator: ResearchStore, LintCache, KeyStore | RE-06 (12) | Complete |
| FR-53 Item identity, introduction | 3.1.9; 3.1.10 (D-12) | analyzer: ItemMatcher, IntroductionDetector | RE-07 (13), RE-08 (14) | Complete |
| FR-54 Provenance | 3.1.9; 5.3 | analyzer: ProvenanceClassifier, Pseudonymiser; aggregator: KeyStore | RE-08 (14), RE-09 (15) | Complete |
| FR-55 Tracking, censoring | 3.1.9 | analyzer: ItemTracker | RE-10 (16) | Complete |
| FR-56 Modes, resolver, base rate | 3.1.9; 3.1.10 (D-1–D-5, D-13, D-14) | analyzer: DisappearanceClassifier | RE-11 (17), RE-12 (18) | Complete |
| FR-57 Covariates | 3.1.9; 3.1.10 (D-6–D-9) | analyzer: CovariateExtractor | RE-13 (19) | Complete |
| FR-58 Bundle ingestion | 3.1.9; 4.5.3 | analyzer: BundleLoader | RE-14 (20) | Complete |
| FR-59 Extraction, insertability | 3.1.9; 4.5.3 | analyzer: prepare\_module, tree\_sha256, StaticChecker, ExecutionResultMatcher | RE-14 (20), RE-15 (21), RE-16 (22) | Complete |
| FR-60 Test-outcome recording | 3.1.9; 4.5.3 | analyzer: ExecutionResultMatcher; aggregator: ResearchStore | RE-17 (23) | Complete |
| FR-61 Counts and rates | 3.1.9 | analyzer: ResearchProfile, AddedLineCounter | RE-18 (24) | Complete |
| FR-62 Research export | 3.1.9; 4.5.4 | api: ResearchExporter | RE-19 (25) | Complete |

Architecture locations come from the freeze's layer table and pipeline steps. FR-60 has no module named for it in the freeze; it is placed where the RG10 steps record test outcomes, which is an implementation choice under freeze Appendix B, item 4.

## Audit C — NFR-24 to NFR-27

Pass. All four carry the frozen statement and acceptance criterion in SRS 3.2.8, Must and Test, with the freeze's RE checks in the verification column; the workbook RTM rows list the same checks.

| NFR | SRS v2.3 | Architecture (layer: modules) | Verification (workbook row) | Coverage |
| --- | --- | --- | --- | --- |
| NFR-24 Research reproducibility | 3.2.8; 2.4; 4.5.1 (exit 3) | analyzer: ResearchProfile; aggregator: ResearchService | RE-04 (10), RE-20 (26) | Complete |
| NFR-25 Resumable, cached runs | 3.2.8; 4.5.1 | aggregator: ResearchJob, ResearchStore, LintCache | RE-01 (7), RE-20 (26) | Complete |
| NFR-26 Non-execution of generated code | 3.2.8; 1.2; 2.5; 4.3 | analyzer: BundleLoader, StaticChecker, ResearchProfile (isolated Pylint call); rule “No code execution” | RE-16 (22), RE-17 (23) | Complete |
| NFR-27 Pseudonymisation at ingestion | 3.2.8; 5.3 | analyzer: Pseudonymiser; aggregator: KeyStore; api: ResearchExporter; rule “Raw identities stay below the aggregator” | RE-09 (15), RE-19 (25) | Complete |

## Audit D — RE-01 to RE-20

Pass. All twenty checks keep their IDs and count, are listed in SRS 6.2 with purpose, fixture and the requirements they verify, are named by the acceptance criteria of those requirements, and hold their full procedure and expected result in the workbook. All run under pytest on Python 3.11 with Pylint 4.1.1; none is a Selenium case.

| RE | Check | Verifies | SRS v2.3 | Workbook v1.2 | v1.1 → v1.2 |
| --- | --- | --- | --- | --- | --- |
| RE-01 | Commands, run-file validation, exit codes, units and resume | FR-48, NFR-25 | 6.2; FR-48 card; 3.2.8 | Research Engine row 7 | Rewritten |
| RE-02 | First-parent history, metadata, cut-off and selection | FR-49 | 6.2; FR-49 card | Row 8 | Rewritten |
| RE-03 | File versions, hunks and renames | FR-50 | 6.2; FR-50 card | Row 9 | Rewritten |
| RE-04 | Pinned profile and its enforcement | FR-51, NFR-24 | 6.2; FR-51 card; 3.2.8 | Row 10 | Rewritten |
| RE-05 | Scope names and package filter | FR-51 | 6.2; FR-51 card | Row 11 | Kept (freeze) |
| RE-06 | Separate store and complete metadata | FR-52 | 6.2; FR-52 card | Row 12 | Rewritten |
| RE-07 | Item identity and matching | FR-53 | 6.2; FR-53 card | Row 13 | Rewritten |
| RE-08 | Introduction rule | FR-53, FR-54 | 6.2; FR-53, FR-54 cards | Row 14 | Rewritten |
| RE-09 | Provenance and pseudonymisation at ingestion | FR-54, NFR-27 | 6.2; FR-54 card; 3.2.8 | Row 15 | Rewritten |
| RE-10 | Tracking, censoring and time-to-event | FR-55 | 6.2; FR-55 card | Row 16 | Rewritten |
| RE-11 | Disappearance modes and τ variants | FR-56 | 6.2; FR-56 card | Row 17 | Rewritten |
| RE-12 | Resolver, same-account flags and base rate | FR-56 | 6.2; FR-56 card | Row 18 | Rewritten |
| RE-13 | Covariates | FR-57 | 6.2; FR-57 card | Row 19 | Rewritten |
| RE-14 | Bundle and execution-record validation | FR-58, FR-59 | 6.2; FR-58, FR-59 cards | Row 20 | Rewritten |
| RE-15 | Code extraction and prepare\_module parity | FR-59 | 6.2; FR-59 card | Row 21 | Rewritten |
| RE-16 | Insertability from execution records | FR-59, NFR-26 | 6.2; FR-59 card; 3.2.8 | Row 22 | Rewritten |
| RE-17 | Non-execution and test-outcome recording | FR-60, NFR-26 | 6.2; FR-60 card; 3.2.8 | Row 23 | Rewritten |
| RE-18 | Counts on added lines and rates | FR-61 | 6.2; FR-61 card | Row 24 | Kept (freeze) |
| RE-19 | Export content, privacy and refusal | FR-62, NFR-27 | 6.2; FR-62 card; 3.2.8 | Row 25 | Rewritten |
| RE-20 | Byte-identical results, with and without cache | NFR-24, NFR-25 | 6.2; 3.2.8 | Row 26 | Rewritten |

RE-05 and RE-18 keep their v1.1 rows word for word, because the freeze says they keep their content; their v1.1 wording agrees with the frozen procedure and expected result. The other 18 rows carry the frozen fixture, procedure (numbered) and expected result verbatim, with a name and a “Check whether … or not” description in the workbook's existing style.

## Audit E — D-1 to D-18

Pass. SRS 3.1.10 reproduces all eighteen defaults and their “Used by” column verbatim, under the freeze's note that the RM side may change them until 22 Oct without an FCN. No default is altered or contradicted anywhere in v2.3 or v1.2. OI-11 is closed by D-1, pending RM confirmation at G2.

| Default | Subject | Used by (freeze) | Cited in SRS cards | Exercised by |
| --- | --- | --- | --- | --- |
| D-1 | Counterpart | FR-56 | FR-56; OI-11 | RE-11 |
| D-2 | Similarity | FR-56 | FR-56 | RE-11 |
| D-3 | Formatting-only line | FR-56 | FR-56 | RE-11 |
| D-4 | Bulk lists, versioned | FR-56 | FR-56 | RE-11 |
| D-5 | Line touch | FR-56 | FR-56 | RE-11 |
| D-6 | File origin | FR-57 | FR-57 | RE-13 |
| D-7 | Volatility | FR-57 | FR-57 | RE-13 |
| D-8 | Baseline density | FR-57 | FR-57 | RE-13 |
| D-9 | File and commit size | FR-57 | FR-57 | RE-13 |
| D-10 | Merge commits | FR-49, FR-53 | FR-49 | RE-02, RE-08 |
| D-11 | Rename threshold 50% | FR-50 | FR-50 | RE-03 |
| D-12 | Matching within a key | FR-53 | FR-53 | RE-07 |
| D-13 | Formatting sweep | FR-56 | FR-56 | RE-11 |
| D-14 | Module-level items skip (c), (d) | FR-56 | FR-56 | RE-11 |
| D-15 | Bot detection by author; AI wins | FR-54 | FR-54 | RE-09 |
| D-16 | Inserted code indented like the marker | FR-59 | FR-59 | RE-15 |
| D-17 | none / unterminated: non-insertable | FR-59, FR-60 | FR-59 | RE-15, RE-17 |
| D-18 | Test-ID mismatch: outcomes only unevaluable | FR-60, FR-61 | FR-60 | RE-17 |

Three editorial notes, no conflict: D-10, D-17 and D-18 each list one more user (FR-53, FR-60, FR-61) whose frozen card does not cite the ID, but whose text agrees with the default. The cards were not edited.

## Audit F — the 145 existing test cases

Pass. A cell-by-cell comparison of workbook v1.1 and v1.2 across the nine product sheets found 0 differences: values, fonts, fills, borders, alignment, number formats, protection, row heights, column widths, merged cells, drop-downs and frozen panes. No case was added, removed or renumbered. The 20 RE checks stay on their own sheet as backend checks and the new Definition of Done sheet holds no test cases, so the workbook total is still 165.

| Sheet | Cases | TC range | Changed |
| --- | --- | --- | --- |
| INPUT VALIDATION | 16 | TC-001–TC-016 | 0 |
| REPO ACQUISITION | 17 | TC-017–TC-033 | 0 |
| STATIC ANALYSIS | 21 | TC-034–TC-054 | 0 |
| DATA PERSISTENCE | 13 | TC-055–TC-067 | 0 |
| DEBT SCORING | 18 | TC-068–TC-085 | 0 |
| DASHBOARD | 16 | TC-086–TC-101 | 0 |
| REPORT EXPORT | 11 | TC-102–TC-112 | 0 |
| RESEARCH COMPARISON | 10 | TC-113–TC-122 | 0 |
| NON-FUNCTIONAL | 23 | TC-123–TC-145 | 0 |
| Total | 145 |  | 0 |

No Selenium case was needed. The freeze adds no screen, route or UI flow and adopts no optional UI item (E1 and the others stay in OI-09). Research behaviour is covered by the pytest checks RE-01–RE-20.

## Audit G — Definition of Done

Pass. All 20 frozen items appear verbatim in SRS 6.3 with the requirements they cover and their evidence, and again in the workbook's Definition of Done sheet with a status drop-down. Nothing in v2.3 or v1.2 contradicts an item. ASE-09 also needs documents outside this issue (listed as CL-11).

| Item | Subject | Requirements (SRS 6.3) | Evidence (workbook v1.2) |
| --- | --- | --- | --- |
| ASE-01 | FR-01–FR-47 as in v2.3 | FR-01–FR-47 | TC-001–TC-122 |
| ASE-02 | 145 cases executed, Must cases pass | FR-01–FR-47, NFR-01–NFR-23 | Summary sheet |
| ASE-03 | FR-48–FR-62; RE-01–RE-20 pass | FR-48–FR-62 | Research Engine sheet |
| ASE-04 | NFR-01–NFR-27 met | NFR-01–NFR-27 | TC-123–TC-145; RE-01, RE-04, RE-09, RE-16, RE-17, RE-19, RE-20 |
| ASE-05 | Coverage, pylint score, docstrings | NFR-12, NFR-13, NFR-15 | TC-134, TC-135, TC-137 |
| ASE-06 | Import-graph check | NFR-14 | TC-136 |
| ASE-07 | Three platforms | NFR-21 | TC-143; RE suite on three platforms |
| ASE-08 | pip-only install in 10 minutes | CON-06, NFR-09 | TC-131 |
| ASE-09 | Documents issued and consistent | All | SRS v2.3 and workbook v1.2 now; class diagram v1.2, research sequence diagrams, README, user guide, architecture document pending |
| ASE-10 | Final demo | FR-01–FR-47, FR-48, FR-62 | Final demo (US24) |
| ASE-11 | No open Must defect | All Must | Status columns and defect IDs (ASE-02) |
| RM-01 | Handoff A1–C9 traced | FR-48–FR-62; OI-09 | SRS 6.4 (capability → FR → RE); RTM Coverage (FR → RE) |
| RM-02 | D-1–D-18 confirmed by 22 Oct | D-1–D-18; FR-52 | SRS 3.1.10; run metadata (RE-06) |
| RM-03 | RG1 re-pilot exit 0, exported | FR-48, FR-54, FR-62 | Re-pilot export with metadata.json; G6 |
| RM-04 | RG10 re-pilot evaluated, exported | FR-58–FR-62 | Export with exclusion list; G7 |
| RM-05 | Reproducibility evidence | NFR-24, NFR-25 | Run files, hashes, RE-20 |
| RM-06 | Privacy evidence | NFR-27; 5.3 | RE-09, RE-19 results; key backup; ethics decision |
| RM-07 | Unvalidated flag and data dictionary | FR-56, FR-62 | RE-11, RE-19 |
| RM-08 | P2 re-implemented and cited | FR-54; 5.3 Licensing | Citations; review finding no P2 code |
| RM-09 | RG10 protocol says the harness executes | FR-58–FR-60, NFR-26; 1.2 | RG10 protocol text |

The items' own wording is frozen; the requirements and evidence columns are this issue's tracing, built only from IDs the items name or the requirements they restate.

## Open FCN and clarification candidates

No FCN exists and none was needed to issue v2.3 and v1.2. FCN-01, pre-drafted in the freeze (FR-57 exploratory fields become Should), stays a contingency and was not applied. The twenty items below were flagged rather than resolved; CL-17 to CL-20 were found while drawing the state transition diagrams (TDEA-STD-v1.0). CL-05, CL-06, CL-14, CL-15, CL-19 and CL-20 would need an FCN if settled by changing frozen behaviour; the rest are decisions, inputs or editorial follow-ups.

| ID | Item | Affects | Kind | Decide by |
| --- | --- | --- | --- | --- |
| CL-01 | The freeze's sign-off table is blank (target S3 Review). v2.3 and v1.2 project rev 116; any change before signing must be projected again | All | Confirmation | G0, 9 Oct; three signatories |
| CL-02 | Exact astroid and radon versions are not stated, yet NFR-24 refuses runs on any other version and the profile hash includes them; their fit with Python 3.10–3.12 is risk R6 | FR-51, NFR-24, 2.4, 4.3 | Value to record | G0, 9 Oct |
| CL-03 | Contents and first versions of the versioned lists (AI-tool patterns, non-AI bots, package-code filter, D-4 bulk files and message patterns) are not given; they must be re-implemented from P2's description | FR-51, FR-54, FR-56 | RM input | G2, 22 Oct |
| CL-04 | E0402 on relative imports under lone-file linting: keep it, or add it to the disable list (new profile hash) | FR-51, NFR-24 | RM decision | G2, 22 Oct; FCN after that |
| CL-05 | The RG10 run file shows kind, store, bundle and smell\_mapping only. Validation rejects unknown keys, so it is unclear whether key\_file, lint\_cache and seeds are allowed, although the run identifier includes the key fingerprint | FR-48, 4.5.2 | Clarification (FCN if a key is added) | Before P3, 10 Nov |
| CL-06 | Whether tdea research validate also checks the RG10 bundle and execution records (FR-58 errors, exit 1) or only the run file | FR-48, FR-58 | Clarification (FCN if behaviour changes) | Before P3, 10 Nov |
| CL-07 | Freeze section 2 and the section 9 lead name only prepare\_module as crossing TDEA's boundary; FR-59 adds tree\_sha256. v2.3 follows FR-59 | Architecture | Editorial | Note on the freeze record |
| CL-08 | D-10, D-17 and D-18 list FR-53, FR-60 and FR-61 as users, but those cards do not cite them; the texts agree | 3.1.10 | Editorial | None needed |
| CL-09 | The project plan and Gantt chart \[12\] do not show the Module 9 phases or US25–US28 (kept from v2.2 in the RTM), although OI-10 is closed by freeze section 12. The US12–US15 owner is also open | Plan \[12\]; 6.1 | Documentation follow-up | G0, 9 Oct |
| CL-10 | Section 5.2 counts 54 working days (weekdays from 8 Sep to 20 Nov). The freeze deducts the 19–20 Oct holidays and asks for the SRM calendar to be checked; 5.2 was left unchanged | 5.2 | Clarification | Next SRS revision |
| CL-11 | ASE-09 also needs class diagram v1.2, the research sequence diagrams, the README section, the user guide and the architecture document (US23); they are not part of this issue | Definition of Done | Follow-up deliverable | P4, 18–20 Nov |
| CL-12 | Two derivations in 6.1 are not stated by the freeze: NFR-24–NFR-27 shown as phases P1–P4, and FR-62's RG10 export kept under US27 | 6.1 | Confirmation | G0, 9 Oct |
| CL-13 | The handoff → FR → RE mapping in 6.4 is derived from \[14\] and the frozen texts. The freeze requires this trace (RM-01) but gives no table, so the RM side should confirm it | 6.4 | RM confirmation | G2, 22 Oct |
| CL-14 | Conflict inside the freeze: FR-62 exports one file per research entity, and the commit entity holds four identity keys, but Decision 2 says name keys are never exported (exports carry author\_id and committer\_id, the e-mail keys). SRS v2.3 reproduces both texts unchanged | FR-62, NFR-27, Appendix C, 4.5.4 | FCN candidate | Before the FR-62 work package in P2 (29 Oct) |
| CL-15 | Exit 2 means “complete with exclusions”; the freeze ties it only to unevaluable RG10 outputs. Whether an RG1 run with excluded lint failures or commits after the cut-off ends with 0 or 2 is not stated. SRS 4.5.1 says so instead of deciding | FR-48, FR-49, FR-51, 4.5.1 | Clarification (FCN if FR-48 changes) | G3, 28 Oct |
| CL-16 | RM-01 asks for each handoff capability to trace to an FR and an RE check “in SRS v2.3 and workbook v1.2”. The capability IDs appear in SRS 6.4; the workbook traces FR → RE only, because adding capability IDs to it is not among the freeze's listed changes. Confirm this reading | Definition of Done RM-01; 6.4 | RM confirmation | G2, 22 Oct |
| CL-17 | D-14 makes module-level items skip modes (c) and (d), but mode (e) needs counterpart similarity ≥ τ, which a module-level item does not have. RE-11 expects a module-level item fixed in place to be a local fix. How (e) applies to module-level items is not stated (found while drawing STD-3) | FR-56, D-14, RE-11 | RM decision (default change, no FCN before 22 Oct) | G2, 22 Oct |
| CL-18 | FR-61 lints “each modified module” but gives rates only to insertable, evaluable outputs. Whether non-insertable outputs that have a modified module, and unevaluable outputs, are still linted and their counts stored is not stated (STD-4) | FR-61 | Clarification | Before P3, 10 Nov |
| CL-19 | Which exit code an RG1 unit gives when the FR-03 accessibility check fails (repository private, missing or empty): exit 1 (invalid input) or exit 4 (clone or network error) is not stated (STD-2) | FR-48, FR-03 | Clarification (FCN if FR-48 changes) | G3, 28 Oct |
| CL-20 | Two further exit-code gaps beside CL-15: whether an RG10 run with missing outputs (an evaluability value in FR-59) ends with exit 2, and whether starting a run that completed with exclusions again returns 0 (“completed run”, FR-48) or 2 (STD-2) | FR-48, FR-58, FR-59 | Clarification (FCN if FR-48 changes) | Before P3, 10 Nov |
