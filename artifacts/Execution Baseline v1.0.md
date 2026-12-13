# TDEA Execution Baseline v1.0 (proposed)

Oct 22, 2026 · @Shubham

**Status: PROPOSED, not approved.** Nothing here changes the SRS, the Specification Freeze, the repo or any threshold. It becomes the frozen execution baseline only when Shubham approves it.

**Recommendation: run a research-first critical path and move the verified-app date, not the scope.** P0 foundation and the RG1 pipeline come first (to 6 Nov), then the RG10 pipeline (to 13 Nov), then the product UI and the 145-case verification. The full Definition of Done by 20 Nov is not credible: the remaining software work is 224 to 352 focused hours with contingency, against roughly 200 hours of capacity at an assumed 48 hours a week. The earliest credible verified app is 30 Nov to 18 Dec. The Freeze's re-pilot dates (RG1 runs from 9 Nov, RG10 bundle evaluated by 17 Nov) are still reachable on the software side. They hold only if the RG1 re-pilot protocol is fixed and the RM-side harness gains the Option B interface in time. Neither full study can finish before December.

Builds on the [baseline audit](https://claude.ai/artifact/BPpNbqPBSngUy9usTBji2e), which is not repeated here. Registers are in the tabs: RTM, Task board, Blocker register, Decision log, Evidence log.

## 1. Baseline audit

Only 5 of 89 requirements are VERIFIED PASS today; 51 are MISSING. The research engine is well advanced and tested, while the web product (FR-01 to FR-47) is mostly unbuilt. Status is taken from the code at commit 519d13d (19 Oct) and the tests run on 22 Oct. Every row is traced in the RTM tab.

| Status | FR (62) | NFR (27) | Total |
| --- | --- | --- | --- |
| VERIFIED PASS | 1 | 4 | 5 |
| IMPLEMENTED BUT UNVERIFIED | 6 | 0 | 6 |
| PARTIALLY IMPLEMENTED | 8 | 9 | 17 |
| BLOCKED | 8 | 2 | 10 |
| MISSING | 39 | 12 | 51 |
| VERIFIED FAIL | 0 | 0 | 0 |

**What exists and is verified (Evidence log E-001 to E-007)**

- 15 commits on main. pytest gives 1179 passed and 38 strict xfail on Linux, Python 3.11. Pylint is at least 8.0 on all 128 files, pydocstyle is clean, and coverage is 97 to 99% per layer.
- The research engine has RG1 ingestion, tracking, covariates and run-file validation, plus RG10 bundle, execution-record and static-check components. The CLI has `tdea research validate|run|status`. There is no export.
- The RG10 code never executes generated code. It only hashes and verifies records, as Freeze Decision 1 (Option B) requires.
- The Freeze and SRS v2.3 agree on every point checked. File hashes match the inventory.

**What is missing or blocked**

- **Product:** there is no Flask app, no React UI and no tdea.db models. The radon analyzer only reports SLOC.
- **Research engine:** FR-61 (lint) and FR-62 (export) are missing, and there is no RG10 run unit. RE-17 to RE-20 have no tests.
- **xfail markers:** 38 tests are marked xfail. About 30 wait on CL-03, 2 on CL-17, 1 on CL-14 and 1 on the lint\_cache question; the rest are fixture gaps.
- **Not run yet:** none of the 145 workbook cases has been run. 63 of them need Selenium, which does not exist yet.
- **RG1:** the pilot failed its human-validation gate (16 of 37 = 0.43, Wilson \[0.287, 0.591\] against 0.75). The pre-registered next step is an alternative-tracker re-pilot (D5) or a stop.
- **RG10:** the pilot was a conditional go, and the T1 floor action is still owed. The pilot harness has no Option B interface (prepare\_module, execution.jsonl, fingerprint, sandbox) and runs pytest itself. No API access is recorded.

**Limitations of this audit**

- **lint\_cache:** the code rejects the `lint_cache` run-file key on the grounds that the Freeze omits it. But the Freeze copy supplied (rev 116, 5 Oct) lists it as an optional default, so the governing Freeze revision is uncertain (blocker B-14).
- **Gap matrix:** the 109-row tab is not in the Execution Plan .docx export, so its rows were not checked (B-21).
- **Unsigned specs:** the Freeze and SRS v2.3 are unsigned (CL-01), so this baseline rests on unsigned specifications.
- **Uploads:** the source pack, Execution Plan and Change Log came as chat uploads and are not in the project folder. No other code repo was supplied. The Freeze plans the product stories US09 to US24 as Track A, so some product work may exist outside this repo.
- **Platforms:** tests were run only on Linux with Python 3.11. CI runs on 7, 8, 12 and 13 Oct are author-reported and were not re-verified. Windows, macOS and Python 3.10 (TC-131) are unverified.
- **RE-04:** steps 1 and 2 are simulated in the tests, not run against a live repository.

## 2. Project objective freeze

Success is defined at four separate levels, and each is claimed only with its evidence. A functioning app is not a verified app, and an executable pipeline is not a completed experiment. Thresholds are copied from the Freeze, SRS and PILOT\_PROTOCOL §1 unchanged.

| Level | Software (TDEA product) | RG1 (debt disappearance) | RG10 (generated-code debt) |
| --- | --- | --- | --- |
| **Functioning** | FR-01 to FR-47 work end to end through the web UI and REST API on a real public repository. tdea.db holds the 4 product entities. | `tdea research validate` and `run` work on the RG1 run file with the CL-03 versioned lists. FR-62 RG1 export is built. | The RG10 run unit, FR-61 and FR-62 RG10 export are built to Option B. TDEA only hashes and verifies; it never executes generated code. |
| **Verified** | All 145 workbook cases run with recorded results. RE-01 to RE-20 pass. NFRs are measured, and ASE-01 to ASE-11 hold with evidence. CL-11 documents are delivered. | RE-01, 02, 05, 06, 08 to 13, 19 and 20 pass on FX-RG1 and FX-S. The real-repository smoke and performance runs are recorded. | RE-14, 16, 17 and 18 pass on FX-RG10. A 3-OS CI run is green. |
| **Research-ready** | — | A written re-pilot protocol is fixed before data: estimand, SESOI, W, τ, margin, repository plan with at least 100 AI events, and tracker D5. | The Option B harness exists. API access, models and budget are confirmed. Floor materials and the analysis plan are fixed before data. |
| **Scientifically complete** | — | The re-pilot meets every gate: real-disappearance lower Wilson bound ≥0.75 per group; differential-error CI within ±20 points; local-fix precision lower bound ≥0.70; human κ ≥0.6; events per power. The full study then runs to protocol. A pre-registered stop is also a valid, reportable outcome. | Generation runs on the real API. Validity is 100%, insertability ≥90%, detector precision lower bound ≥0.70, at least about 20 events per smell type, within budget. |

The frozen rules that apply at every level:

- No threshold is weakened.
- The existing human-validation sheets are not reopened or rescored.
- TDEA never executes generated code.
- No result is reported that was not produced by a recorded run.

## 3. Priority and dependency matrix

The critical path runs through the G2 decisions and CL-03, not through the product UI. CL-03 alone holds about 30 of the 38 xfail tests and every real RG1 run. Hours are focused developer hours before contingency. Full task detail is in the Task board tab.

| Priority | Scope | Tasks | Hours | Depends on |
| --- | --- | --- | --- | --- |
| P0 foundation | G2 decisions and baseline approval, lint\_cache reconciliation, tdea.db persistence, Flask skeleton and error model | T-001 to T-004 | 12–17 | Shubham's approval; RM inputs for D-1 to D-18 |
| P1 research-critical (RG1) | CL-03 integration, CL-17 and E0402, exit codes, fixtures, open RE tests, FR-62 RG1 export with CL-14 FCN, RE-19/20, real-repo smoke | T-101 to T-108 | 33–54 | T-001, T-002; X-1 lists; CL-14 FCN by 29 Oct |
| P1 research-critical (RG10) | RG10 run unit and bundle hash (CL-05/06/20), FR-61 (CL-18), FR-62 RG10, RE-14/16/17/18, 3-OS CI | T-111 to T-115 | 24–38 | T-104 fixtures; CL-05/06/18/20 decided before 10 Nov |
| P2 product | Analyzer, jobs and cache, scoring, REST API, React dashboard, reports, comparison | T-201 to T-207 | 66–104 | T-003, T-004; OI-01 to OI-06 |
| P2 verification and quality | Selenium for 63 cases, run all 145, NFR and ASE-08 measurement, manual checks, ASE-09 docs, demo and DoD evidence | T-301 to T-306 | 52–80 | P2 product; outside reviewer for NFR-10 |
| P3 optional | Nothing is classed P3. No Must or Should requirement is deferred without an approved change request. | — | 0 | — |
| Research side (not TDEA code) | X-1 CL-03 lists; X-2 re-pilot protocol; X-3 tracker placement; X-4 human validation; X-5 Option B harness; X-6 T1 floor materials; X-7 API access; X-8 RG10 analysis plan; X-9 realism audit | X-1 to X-9 | X-5: 16–24; X-6: 6–10; X-4: about 15–20 rater hours; others not estimated | RM and supervisor decisions |

**Critical path**

1. Shubham approves this baseline and the G2 RM decisions (T-001). Target date: 23 Oct.
2. The RM supplies the CL-03 versioned lists (X-1), and T-101 integrates them. This releases about 30 xfail tests.
3. T-102, T-103 and T-104: CL-17, the exit codes by G3 (28 Oct), and the FX-RG1 and FX-S fixtures.
4. T-106: FR-62 RG1 export. This needs the CL-14 FCN decision by 29 Oct, because exported name keys conflict with HMAC pseudonymisation.
5. T-105, T-107 and T-108 close the RG1 RE tests. This gives the M2 RG1 pipeline, verified.
6. T-111 to T-115 build the RG10 pipeline against an Option B interface that the external harness (X-5) must also implement. This gives M3.
7. P2 product, then P2 verification. This gives M4 functioning app, then M5 verified app.

Off the software path but gating science:

- **RG1:** X-2 protocol, then X-3 tracker, then the re-pilot, then X-4 new human validation, then the full study.
- **RG10:** X-5 harness, X-7 API access, X-6 floor materials and X-8 analysis plan, then generation.

## 4. Realistic execution plan

The remaining software work is 187–293 focused hours, or 224–352 hours with 20% contingency. About 199 hours are available from 23 Oct to 20 Nov at an assumed 48 hours a week. Actual capacity is not recorded and needs confirming (approval item 5). So the research pipelines fit before 20 Nov, but the verified app does not.

**Estimating basis**

- **Velocity evidence:** the research engine (plan Days 1 to 9) took about 13 calendar days with commits on 6 of them. That roughly matches the execution plan's AI-assisted hour estimates.
- **No evidence for UI or Selenium:** nothing comparable exists yet for React or Selenium work, so those estimates carry the widest ranges.
- **Contingency:** 20% is a floor, not a buffer for scope. Re-estimate at M2 with actual hours.

| Priority | Hours | With 20% |
| --- | --- | --- |
| P0 | 12–17 | 14–20 |
| P1 RG1 | 33–54 | 40–65 |
| P1 RG10 | 24–38 | 29–46 |
| P2 product | 66–104 | 79–125 |
| P2 verification | 52–80 | 62–96 |
| **Software total** | **187–293** | **224–352** |
| Research side X-5 and X-6 (owner not set) | 22–34 | 26–41 |

**Sequence by week**

| Week | Work | Exit |
| --- | --- | --- |
| 23–29 Oct | T-001 to T-004, then T-101 to T-104. CL-15/19 decided by G3 (28 Oct). CL-14 FCN decided by 29 Oct. | M0 baseline approved; M1 G3 decisions in |
| 30 Oct–6 Nov | T-105 to T-108 | M2 RG1 pipeline executable and verified |
| 7–13 Nov | T-111 to T-115. CL-05/06/18/20 are decided before 10 Nov. | M3 RG10 pipeline verified on FX-RG10 |
| 14 Nov–1 Dec | T-201 to T-207 | M4 functioning app |
| 21 Nov–18 Dec | T-301 to T-306 (Selenium can start once T-205 screens exist) | M5 verified app, DoD evidence |

**Milestones and earliest credible dates**

| Milestone | Meaning | Earliest | Likely latest | Condition for the earliest date |
| --- | --- | --- | --- | --- |
| M0 | Baseline approved | 23 Oct | 23 Oct | Approval and G2 decisions today or tomorrow |
| M1 | G3 decisions in | 28 Oct | 28 Oct | Exit codes CL-15/19 decided |
| M2 | RG1 pipeline executable and verified | 2 Nov | 6 Nov | CL-03 lists supplied by 24 Oct |
| M3 | RG10 pipeline verified on fixture | 9 Nov | 13 Nov | CL-05/06/18/20 decided before 10 Nov |
| M4 | Functioning app | 21 Nov | 1 Dec | Diya builds T-205 in parallel from about 3 Nov |
| M5 | Verified app (full DoD) | 30 Nov | 18 Dec | Diya also writes Selenium (T-301) |
| — | RG10 experiment complete | Not before December | Not datable | Harness owner, API access and budget confirmed by G3 |
| — | RG1 experiment complete | Not datable | Not datable | X-2 protocol fixed, then the re-pilot passes; a stop is also possible |

**If 20 Nov is a hard date**

- What can be shown on 20 Nov is M2, M3 and a partial functioning app. Any requirement not done by then would be listed as open in a change request, not dropped silently.
- The alternative to moving the date is more capacity. The Freeze plans the product stories (US09 to US24) as Track A, with Diya carrying a Track A load, but no Track A code is in the repo. If Diya builds T-205 and T-301, Shubham saves 36–56 hours, but the high estimate still overruns. If Track A code exists elsewhere, the P2 hours fall and these dates move earlier.

## 5. RG1/RG10 readiness checklist

Neither study is ready to collect data. RG1 is held by a failed pilot gate and an unwritten re-pilot protocol. RG10 is held by a missing Option B harness and unconfirmed API access. Ticked items are verified from sources; everything else is open.

**RG1: ready for the re-pilot when every box is ticked**

- [x] Pilot thresholds frozen in PILOT\_PROTOCOL §1 (SHA 9ac5aa21…)
- [x] Pilot outcome recorded: human-validation gate not met (16/37 = 0.43, Wilson \[0.287, 0.591\]); deviation log in place
- [x] HMAC-SHA-256 pseudonymisation at ingestion built (Freeze Decision 2)
- [ ] CL-03 versioned lists supplied by the RM and integrated (X-1, T-101)
- [ ] D-1 to D-18 confirmed at G2; CL-04, CL-13, CL-16 and CL-17 decided
- [ ] Re-pilot protocol written before data: estimand, SESOI, W, τ, equivalence margin, repository plan with at least 100 AI events, tracker D5 (X-2)
- [ ] Tracker placement decided: outside TDEA as recommended, or inside via an FCN for Handoff B12 (X-3, OI-09)
- [ ] Two new raters and new validation sheets; the existing sheets are not reopened (X-4)
- [ ] FR-62 RG1 export built; CL-14 FCN decided (T-106)
- [ ] RE-01, 02, 05, 06, 08 to 13, 19 and 20 pass on FX-RG1 and FX-S (T-104 to T-107)
- [ ] Exit codes for RG1 exclusions and FR-03 failure fixed (CL-15, CL-19)
- [ ] Real-repository smoke and performance run recorded (T-108)

**RG10: ready for generation when every box is ticked**

- [x] Option B frozen: the external harness executes; TDEA verifies by module and tree SHA-256 (Freeze Decision 1)
- [x] TDEA code verified not to execute generated code (E-007)
- [x] Pilot thresholds frozen; conditional go recorded
- [ ] T1 floor action completed; floor materials ready (X-6)
- [ ] Option B harness built: prepare\_module, execution.jsonl, fingerprint, sandbox (X-5); owner named
- [ ] RG10 bundle content hash defined (B-08)
- [ ] Run-file keys, validate scope and exit codes decided (CL-05, CL-06, CL-20) before 10 Nov
- [ ] What FR-61 lints decided (CL-18); FR-61 built (T-112)
- [ ] RG10 run unit and FR-62 RG10 export built (T-111, T-113)
- [ ] RE-14, 16, 17 and 18 pass on FX-RG10; 3-OS CI green (T-114, T-115)
- [ ] API access, model list and budget confirmed in writing (X-7); the Haiku-subagent proxy used in the pilot is not accepted as study data
- [ ] Analysis plan fixed before data (X-8); realism audit done (X-9)

## 6. Verification plan

A requirement moves to VERIFIED PASS only when its acceptance tests have run and the result is recorded in the Evidence log. Each record holds a commit SHA, platform and date. Code that exists, or a test written but not run, stays IMPLEMENTED BUT UNVERIFIED.

| Layer | What is verified | How | Evidence recorded | When |
| --- | --- | --- | --- | --- |
| Unit and integration | All layers; xfail count must fall as CL items close and never rise | pytest on Python 3.11 with pinned Pylint 4.1.1, astroid 4.3.3, radon 6.0.1 | Pass/xfail counts, commit SHA, platform | Every task |
| Research engine (RE-01 to RE-20) | FR-48 to FR-62 | RE procedures on FX-RG1, FX-S and FX-RG10; RE-04 steps 1 and 2 also against a live repository | Run logs, run.json and record hashes | M2, M3 |
| Static quality | NFR-12 to NFR-15 | Pylint ≥8.0 per file; pydocstyle; architecture tests for the 5-layer rule (NFR-14) | Tool output per commit | Every task |
| Cross-platform | NFR-24, ASE-08 | CI matrix on Linux, Windows and macOS with a venv; the Python 3.10 vs 3.11 conflict (TC-131) settled first | CI run URLs, not author reports | T-115, M3 |
| Product functional | FR-01 to FR-47 | 145 workbook cases: 63 by Selenium, 82 by backend, API or manual | Workbook result column, screenshots, run date | T-302, M5 |
| Non-functional | NFR-01 to NFR-11, NFR-16 to NFR-23 | Timed runs on a stated minimum machine; manual review for NFR-10 by an outside reviewer | Measurements with machine spec | T-303, T-304 |
| Research validity | RG1 and RG10 thresholds | Scripts as frozen in the protocols; thresholds unchanged | Pre-registered analysis output only | After data |
| Definition of Done | ASE-01 to ASE-11, RM-01 to RM-09 | Checklist against the Evidence log; RM-01 per the CL-16 reading | Signed DoD sheet | M5 |

**Rules**

- **No reruns to pass:** a failed test is logged as VERIFIED FAIL with its output. It is not rerun until it passes without a recorded cause and fix.
- **No weakening tests:** no test is skipped, disabled or loosened to get green. An xfail is removed only when its CL item is decided.
- **Third-party evidence only:** author-reported CI runs count as evidence only once a run URL or log is attached.
- **Generated code:** TDEA must never execute it. A test checks that the RG10 path has no process or exec call on generated modules.

## 7. Proposed TDEA EXECUTION BASELINE v1.0

Once approved, this section and the five register tabs are frozen. They change only through the change-control procedure below. Until then, it is a proposal and no implementation starts.

**7.1 Objectives.** The four success levels in section 2, for the software, RG1 and RG10, with their thresholds unchanged.

**7.2 Source hierarchy.** Where two sources conflict, the conflict is logged as a CL item or blocker and settled by FCN or decision. It is never settled by editing the lower source to match.

1. Specification Freeze v1.0 (rev 116, 5 Oct; governing revision to be confirmed, B-14). It governs the research engine, Decisions 1 and 2, and defaults D-1 to D-18.
2. SRS v2.3 (TDEA-SRS-v2.3, 5 Oct). It governs the product requirements FR-01 to FR-47 and the NFRs.
3. PILOT\_PROTOCOL, Methodology\_Design\_Stress\_Test and the RG1 deviation log. They govern research thresholds and pilot outcomes.
4. Test workbook v1.2. It governs the acceptance tests TC-001 to TC-145, the RE procedures and the DoD sheet.
5. v2.3 Change Log (CL-01 to CL-20). It records open defects; it does not override 1 to 4 until a CL item is decided.
6. This baseline. It governs sequence, priority and dates, and supersedes the Execution Plan v1.0 schedule.
7. Informative only: Gap Analysis GA-v1.0, Handoff Spec (B12 not adopted), Integration Analysis, CD-v1.1, SD-v1.0, STD-v1.0.

**7.3 Frozen requirements and constraints.**

- **Scope:** all 89 requirements stay in scope, as listed in the RTM tab.
- **Architecture:** the five-layer architecture (NFR-14) and research.db, lintcache.db and tdea.db stay separate.
- **Generated code:** TDEA never executes it (Option B).
- **Privacy:** HMAC-SHA-256 pseudonymisation at ingestion.
- **Pins:** Python 3.11, Pylint 4.1.1, astroid 4.3.3, radon 6.0.1.
- **Research data:** the human-validation sheets are not reopened or rescored, and no threshold is weakened.

**7.4 Priorities.** P0 to P3 as in section 3. Nothing is P3 today.

**7.5 Task sequence and dependencies.** As in the Task board tab, following the critical path in section 3.

**7.6 Milestones and gates.**

| Freeze gate | Freeze criterion | Forecast under this baseline |
| --- | --- | --- |
| G2, 22 Oct | RM confirms D-1 to D-18 and the profile, including E0402 | Due today (approval item 2) |
| G3, 28 Oct | RE-02 to RE-09 pass; one unit runs from the CLI through introductions | 28–30 Oct, at risk: needs the CL-03 lists by 24 Oct |
| G4, 6 Nov | Harness delivers the RG10 re-pilot bundle | RM side; at risk because the pilot harness has no Option B interface (B-13) |
| G5, 9 Nov | RG1 engine complete; RE-01, RE-10 to RE-13 and RG1 RE-19 pass; RG1 re-pilot runs start | M2, 2–6 Nov, meets it; the re-pilot also needs the protocol (B-11) |
| G6, 11 Nov | RG1 re-pilot export delivered | Possible only if the protocol and tracker are fixed before 9 Nov |
| G7, 17 Nov | RG10 bundle evaluated and exported; RE-14 to RE-18 pass | M3, 9–13 Nov, meets the engine part; evaluation needs the G4 bundle |
| G8, 20 Nov | Definition of Done met | Not credible; M4 21 Nov–1 Dec, M5 30 Nov–18 Dec |

M0 (baseline approved, 23 Oct) comes first. Every gate is kept as a review point that records the RTM status and the hours actually used.

**7.7 RG1/RG10 readiness criteria.** The checklists in section 5. No study data is collected until every box for that study is ticked.

**7.8 Verification and Definition of Done.** Section 6. A task is done only when:

- its acceptance tests ran and passed;
- the Evidence log has the commit SHA and platform;
- the RTM row is updated;
- Pylint and pydocstyle pass; and
- no new xfail was added without a CL or blocker reference.

**7.9 Limitations and external dependencies.**

- **Limitations:** the audit limitations in section 1, which include the lint\_cache question, the missing Gap matrix tab and the unsigned specs.
- **External dependencies:** RM decisions and lists; the supervisor's sign-off (CL-01); Diya's capacity; the harness owner; API access and budget; raters; an outside reviewer for NFR-10; the SRM calendar.
- **Blockers:** these are tracked in the Blocker register.

**7.10 Change-control procedure.**

1. **Raise:** any change to scope, priority, sequence or a milestone date is raised as a CR row in the Decision log. The row gives the reason, the evidence, the hours and dates affected, and the requirements touched.
2. **Approve:** Shubham approves or rejects each CR. A change to the Freeze also needs an FCN under the Freeze's own procedure. A change to the SRS needs supervisor approval.
3. **Never by CR:** these cannot be changed by CR at all: thresholds, the rescoring ban, the never-execute rule and the pins. Changing them needs the governing source to change first.
4. **Effect:** an approved CR updates the baseline to v1.x. The RTM and Task board are updated in the same change.
5. **Re-plan trigger:** if any milestone slips by more than 3 working days, or actual hours run 25% over estimate at M2, a re-plan CR is raised.

## 8. Approval items

Nine decisions cannot be settled from the evidence. Item 2 is due today (G2, 22 Oct); items 1 and 3 to 5 are due tomorrow and gate everything else. Each row gives my recommendation; the decision is yours.

| # | Decision | Due | Recommendation |
| --- | --- | --- | --- |
| 1 | Approve this baseline as TDEA EXECUTION BASELINE v1.0, which freezes it and allows implementation to start | 23 Oct | Approve, with item 5 settled |
| 2 | G2 RM decisions: confirm or change D-1 to D-18; supply the CL-03 list content (AI patterns, bots, package filter, D-4 bulk); decide CL-04 (E0402), CL-13 (6.4 mapping), CL-16 (RM-01 reading), CL-17 (module-level local fix: D-14 vs RE-11) | 22 Oct (G2) | Decide today; CL-03 lists by 24 Oct at the latest, or M2 slips day for day |
| 3 | CL-01: obtain signatures on the Freeze and SRS v2.3, or record consent to proceed on the unsigned versions | 23 Oct | Proceed unsigned with a recorded consent, and get signatures by G3 |
| 4 | Which Freeze revision governs: rev 116 as supplied, which lists `lint_cache`, or the revision the code was written against, which omits it | 23 Oct | Confirm rev 116; code then follows it in T-002 (1 hour) |
| 5 | Capacity and deadline: is 20 Nov hard? Does Track A product code exist outside this repo, and was the G0 decision on the acceleration option and the US12 to US15 owner taken? Can Diya build T-205 (dashboard) and T-301 (Selenium)? What are your real weekly hours? | 23 Oct | Diya takes T-205 and T-301, and the verified app moves to the M5 window; scope is not cut |
| 6 | CL-14 FCN: name keys in exports vs HMAC pseudonymisation (Decision 2) | 29 Oct | Raise the FCN to drop or pseudonymise name keys |
| 7 | Exit codes for RG1 exclusions (CL-15) and FR-03 failure (CL-19) | 28 Oct (G3) | Decide at G3 |
| 8 | RG1 re-pilot: who writes the protocol (estimand, SESOI, W, τ, margin, repository plan, D5); tracker inside or outside TDEA. The Freeze starts re-pilot runs at G5 (9 Nov) | Protocol fixed before 9 Nov | Outside TDEA, since B12 inside needs an FCN and adds code to the critical path |
| 9 | RG10: can the RM side still deliver the re-pilot bundle by G4 (6 Nov)? The Freeze assigns the harness to the RM side, but the pilot harness has no Option B interface (16–24 h of work). Also API access, models and budget | G3 (28 Oct) | Confirm by G3, or move G4 and G7 by change request |
