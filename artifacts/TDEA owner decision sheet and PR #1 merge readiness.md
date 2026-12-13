# TDEA owner decision sheet and PR #1 merge readiness

Oct 23, 2026 · @Shubham

Nothing on this sheet is approved. Each item shows a recommendation for you to accept, change or reject individually; a recommendation is not a decision, and the code keeps its current provisional readings until you decide.

## Summary

There are 31 open items, in four groups. 6 are yours as project owner, 11 need the Research Methodology (RM) side or the supervisor, 7 need a Freeze Change Notice (FCN) or other formal change control, and 7 are acceptance, scope, fixture or documentation decisions.

**Merging.** No project record sets a merge rule. The SRS and Freeze govern requirements, change control and final acceptance (the Definition of Done at G8). GitHub sets no required checks either: `main` is unprotected. So the merge gate is your 08:57 instruction. The "Blocks merge" column gives my assessment of what merging would actually put on `main`. It is not a rule.

Who holds authority:

- **Signatories** (Freeze Appendix B): Shubham Shaw (Product Owner), Diya Ghosh (Scrum Master) and Jayapradha J (Faculty Supervisor). An FCN needs all three.
- **RM side:** the Freeze gives it the defaults D-1 to D-18 and the rule lists. The records I hold do not name the person.
- **Clarifications:** the change log marks these items "Clarification" but names no approver.

| # | Item | Decision needed | Approver | Formal action | Blocks merge (my assessment) | Blocks real research run | Blocks final acceptance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1.1 | OI-01 to OI-06 | Approve or change six product scoring rules | Product Owner | None; record in SRS Appendix B at next revision | No | No | Yes (ASE-01, ASE-02) |
| 1.2 | CL-05 | RG10 run-file keys | Product Owner, RM concurring | Clarification; FCN only if a key is added | No | RG10: yes | Yes |
| 1.3 | CL-06 | Scope of `tdea research validate` | Product Owner | Clarification | No | No | Yes |
| 1.4 | Execution Baseline v1.0 | Approve, change or reject the proposed plan (D-01 to D-09) | Product Owner; supervisor if the plan moves gates | Decision log | No | No | No |
| 1.5 | G0 leftovers (CL-09) | Acceleration option; owner of US12 to US15 | Product Owner, Scrum Master | Plan update | No | No | Indirectly (capacity) |
| 1.6 | PR #1 | Merge, hold or split | Product Owner | None | This is the merge decision | No | No |
| 2.1 | CL-03 | Complete AI, bot, package-filter and bulk lists | RM side | Lists are versioned; after G2, change control | No | RG1: yes, the engine refuses | Yes (RM-03) |
| 2.2 | CL-04 | Keep E0402 or disable it | RM side | FCN if changed (G2 passed) | No | RG1: yes | Yes |
| 2.3 | RM-02 | Confirm D-1 to D-18 and the lint profile | RM side | Change control after G2 | No | RG1: yes | Yes (RM-02) |
| 2.4 | CL-13 | Confirm the handoff, FR and RE mapping | RM side | Confirmation | No | No | Yes (RM-01) |
| 2.5 | CL-16 | Confirm the RM-01 trace reading | RM side | Confirmation | No | No | Yes (RM-01) |
| 2.6 | CL-17 | Mode (e) for module-level items | RM side | Default change; FCN after G2 | No | RG1: yes, the engine fails closed | Yes |
| 2.7 | CL-18 | Which RG10 outputs are linted and stored | RM side | Clarification | No | RG10: yes | Yes |
| 2.8 | CL-20 | Exit codes for RG10 missing outputs and restart | RM side and Product Owner | Clarification | No | RG10: yes | Yes |
| 2.9 | Earlier provisional readings | Confirm Task 7 to 9 readings approved "until G2" | RM side | Confirmation; change control if changed | No | RG1/RG10: yes | Yes |
| 2.10 | RG1 re-pilot protocol | Tracker route (vs OI-09), estimand, SESOI, thresholds | RM side; supervisor | Protocol approval | No | RG1: yes | RM-03 |
| 2.11 | RG10 re-pilot protocol | Floor action, analysis, generator, Option B wording | RM side; supervisor | Protocol approval | No | RG10: yes | RM-04, RM-09 |
| 3.1 | CL-01 (with CL-02, CL-12) | Sign the Freeze; record tool versions; confirm the 6.1 derivations | Three signatories | Sign-off | No | Yes, for genuine data | Yes (ASE-09) |
| 3.2 | CL-14 | Name keys in FR-62 exports | Three signatories | FCN | Recommended before merge | Exports: yes | Yes |
| 3.3 | CL-15 | RG1 exclusions exit code; exit 4 for clone/network errors | Three signatories | FCN (exit 4; exit 2 for RG1) | No (placeholder already on main) | No | Yes |
| 3.4 | CL-19 | Exit code when the FR-03 check fails at run time | Three signatories | Clarification; FCN for exit 4 | No (already on main) | No | Yes |
| 3.5 | Run-file schema readings | `lint_cache` key; omitted tau and seeds; date and null readings | Three signatories | Clarification of frozen text | No (already on main) | RG1: affects run files | Yes |
| 3.6 | Bundle content hash | Define the hash the Freeze names | Three signatories, harness side | Clarification or FCN (bundle interface) | No | RG10: yes | Yes |
| 3.7 | FCN-01 (contingency) | Apply only if G5 slips | Three signatories | FCN | No | No | No |
| 4.1 | CR-01 | Selenium automation scope | Three signatories recommended | Change record against Freeze section 11 and ASE-02 | No | No | Yes |
| 4.2 | TC-048 vs TC-051/FR-16 | Correct TC-048's input, or change FR-16 | Workbook owner (signatories) | Workbook correction | No | No | Yes (ASE-02) |
| 4.3 | Official product fixtures | Supply FX-M, FX-L, FX-RISK, FX-100 and 7 more | Product Owner | Workbook fixture record | No | No | Yes |
| 4.4 | Formal workbook execution | Who executes and records TC-001 to TC-145 and RE-01 to RE-20 | Product Owner, Scrum Master | Workbook STATUS columns | No | No | Yes (ASE-02, ASE-03, ASE-11) |
| 4.5 | Manual platform and install checks | TC-143 on 3 OSes; TC-131 clean install | Product Owner | Workbook record | No | No | Yes (ASE-07, ASE-08) |
| 4.6 | SRS 2.4 | Add Git as a prerequisite | Signatories at the next SRS revision | Editorial revision | No | No | ASE-09 consistency |
| 4.7 | CL-11, CL-07, CL-08, CL-10 | Documentation deliverables and editorial notes | Product Owner | Deliverables; notes on record | No | No | Yes (ASE-09) |

Each item's full entry follows in its group.

## Group 1: decisions you can make as project owner

These items touch only the product requirements (FR-01 to FR-47), command-line behaviour where the frozen text is silent, or planning. None of them changes a frozen item.

### 1.1 OI-01 to OI-06: product scoring rules

For each rule: approve the SRS Appendix B proposal, or set a different rule. Each rule is implemented as proposed and marked provisional. Approver: Product Owner (Appendix B says sprint planning). No FCN is needed, because FR-24 to FR-47 are not frozen items. Record the decision in the open-issues table at the next SRS revision. Blocks final acceptance, because TC-069 to TC-082 and the dashboard cases expect these values. Blocks neither merging nor research runs.

| Rule | Decision needed | Current implementation | Recommendation and rationale | Affects | If approved / if rejected |
| --- | --- | --- | --- | --- | --- |
| OI-01 | Normalisation when max = min | All values 0.0 (`scoring.normalise`) | Approve. TC-070 already expects 0.0, and no other value avoids an arbitrary choice | FR-24; TC-070 | Approved: TC-070 can be recorded as passed. Rejected: change `normalise` and TC-070's expected value |
| OI-02 | Smells\_norm and SLOC\_growth definitions | Normalised mean smell density; SLOC change from the previous commit, 0 for the first | Approve. Density does not grow just because the code grows | FR-25; TC-069, TC-071 | Rejected: Debt Scores change for every repository; re-run analyses |
| OI-03 | High-risk ranking and labels | Mean of normalised CC and density; High/Medium/Low by tercile; dominant metric 'Complexity' or 'Smell density' | Approve, with the workbook's labels | FR-28, FR-36; TC-080 to TC-082; CSV and PDF exports | Rejected: change the ranking in `scoring.high_risk_files` and re-test TC-080 to TC-082 |
| OI-04 | Second analysis while one runs | Rejected with a clear message (`lock.py`) | Approve. The lock is shared with research runs (CON-03), and a queue adds failure modes | CON-03; TC-052/053 context | Rejected: a queue would have to be designed |
| OI-05 | Overall trend rule | Least-squares slope sign; dead band 0.1 DS points per commit | Approve the rule and set the dead-band value. The SRS says only "small", so 0.1 is my choice and needs your number | FR-47; comparison view and CSV | Another value changes some "Stable" verdicts; no other effect |
| OI-06 | Comparison CSV with unequal lengths | One row per sequence up to the longer repository; blanks for the shorter | Approve | FR-46; comparison CSV | Rejected: change `results.comparison_rows` |

### 1.2 CL-05: RG10 run-file keys

- **Decision:** may an RG10 run file contain `key_file`, `lint_cache` or `seeds` in addition to `kind`, `store`, `bundle` and `smell_mapping`?
- **Now:** only the four frozen keys are accepted. The other three are refused as unknown keys, and the default key file gives the key fingerprint (`run_file.py`).
- **Recommendation:** confirm the four keys, with no FCN. RG10 lints no repository history, so `lint_cache` and sampling `seeds` have no role. A different key file is not needed while RG10 exports carry no identities.
- **Approver and action:** Product Owner, with the RM side concurring. This is a clarification. Adding any key would need an FCN.
- **Affects:** FR-48, SRS 4.5.2, the RG10 run identifier, and RE-14 to RE-18 run files.
- **If approved:** no code change. **If rejected:** an FCN plus a schema change, and new run identifiers for RG10 runs.
- **Blocks:** genuine RG10 runs should wait for it. It blocks neither merging nor the product.

### 1.3 CL-06: scope of `tdea research validate`

- **Decision:** should validate also check the RG10 bundle and execution records, or only the run file?
- **Now:** the run file only. Bundle errors are reported when the run starts (FR-58, exit 1).
- **Recommendation:** confirm. Validate stays side-effect-free and quick, and the frozen bundle checks already run at start with exit 1.
- **Approver and action:** Product Owner; a clarification. An FCN is needed only if validate's behaviour changes.
- **Affects:** FR-48 and FR-58, and RE-14.
- **If approved:** no change. **If rejected:** validate gains a bundle pass, and the tests are extended.
- **Blocks:** nothing beyond final acceptance.

### 1.4 Execution Baseline v1.0 (proposed 22 Oct)

- **Decision:** approve, change or reject the proposed baseline and its decision log D-01 to D-09.
- **Now:** it is a proposal. The 23 to 25 Oct sprint proceeded on your direct instruction, not on the baseline.
- **Recommendation:** decide D-01 so the plan to G8 (20 Nov) is fixed. The baseline found the full Definition of Done by G8 not credible on the capacity it assumed.
- **Approver and action:** Product Owner, with the supervisor if gates move. Record it in the decision log.
- **Affects:** gates G3 to G8 and the order of work.
- **If approved:** the plan becomes the baseline. **If rejected:** the work continues without an agreed plan.
- **Blocks:** nothing directly.

### 1.5 G0 leftovers: acceleration option and the owner of US12 to US15 (CL-09)

- **Decision:** was the acceleration option (Diya takes the fixture generator, FR-48 and NFR-25) taken, and who owns US12 to US15?
- **Now:** neither is recorded. The work so far was done on this branch.
- **Recommendation:** record both, as they stand today, in the plan and the Gantt chart, which CL-09 says lack Module 9.
- **Approver and action:** Product Owner and Scrum Master; a plan update.
- **Affects:** gate dates and capacity.
- **Blocks:** final acceptance only indirectly, through capacity.

### 1.6 PR #1: merge, hold or split

- **Decision:** when to merge `sprint-implementation` into `main`.
- **Now:** open; not merged; CI green on 357ecde.
- **Recommendation:** decide 3.2 (CL-14) first, because PR #1 adds the FR-62 export, which leaves out two columns that FR-62's entity list includes. The other provisional readings are disclosed, isolated, and consistent with frozen text where that text is silent.
- **Approver and action:** Product Owner.
- **If merged:** `main` carries the product, the dashboard and the readings as provisional. This is not acceptance, and the workbook is unaffected. **If held:** nothing breaks, but later work stacks on the branch.
- **Blocks:** this item is the merge.

## Group 2: decisions for the Research Methodology owner or supervisor

The Freeze gives the RM side the defaults D-1 to D-18, the lint profile and the rule lists, with a deadline of G2 (22 Oct). G2 has passed with these items open. From now on, any change to them goes through change control. Confirming them as they stand does not.

### 2.1 CL-03: versioned rule lists

- **Decision:** supply the contents and matching rules of the AI-tool pattern, non-AI bot, package-code filter and D-4 bulk lists.
- **Now:** version 0.1 holds only entries quoted from P2's paper, SRS D-4 and the pilot protocol, each with its source, and every list is marked incomplete (`rule_lists.py`). Real RG1 runs are refused with exit 3.
- **Recommendation:** the RM side re-implements the lists from P2's published description (P2's code is unlicensed, SRS 5.3), and states for each entry how it matches: exact or contains, letter case, which field.
- **Approver and action:** RM side. Each list gets a version and a hash recorded in run metadata. A new list version needs a new TDEA version.
- **Affects:** FR-51 (d), FR-54, FR-56 (a1, a3); RE-08, RE-09, RE-11; every RG1 export.
- **If supplied:** the refusal is lifted for the lists supplied, and RE tests are added for the matchers. **If not:** no real RG1 run is possible.
- **Blocks:** real RG1 runs and RM-03. It does not block merging.

### 2.2 CL-04: E0402 under lone-file linting

- **Decision:** keep E0402 enabled, or add it to the disable list.
- **Now:** the profile as frozen; E0402 is enabled.
- **Recommendation:** disable it. It reports relative imports that fail only because files are linted alone (Freeze risk R2), so it measures the linting method, not the code. This is a recommendation for the RM side to weigh.
- **Approver and action:** RM side. G2 has passed, so a change now needs an FCN (a new profile hash). Keeping it needs none.
- **Affects:** FR-51, NFR-24, the profile hash, RG1 warning counts and the lint cache keys.
- **If disabled:** FCN, new profile hash, and cached lints are invalidated. **If kept:** E0402 counts appear in introductions and must be handled in analysis.
- **Blocks:** real RG1 runs, because the profile must be fixed before data are collected.

### 2.3 RM-02: confirm D-1 to D-18 and the profile

- **Decision:** confirm or change the frozen defaults (counterpart, similarity, bulk thresholds, windows and so on) and the lint profile.
- **Now:** the frozen values are implemented, and several apply provisional readings (2.9).
- **Recommendation:** confirm as frozen unless the re-pilot protocol (2.10) needs a change, and settle that together with the protocol.
- **Approver and action:** RM side. A confirmation needs no FCN; a change needs change control.
- **Affects:** FR-49 to FR-57, RE-02 to RE-13, run metadata.
- **Blocks:** real RG1 runs and RM-02.

### 2.4 CL-13: handoff → FR → RE mapping

- **Decision:** confirm the mapping in SRS 6.4, which was derived because the Freeze gives no table.
- **Now:** used as the trace in the RTM.
- **Recommendation:** confirm.
- **Approver and action:** RM side; a confirmation.
- **Affects:** RM-01 and traceability only.
- **Blocks:** final acceptance (RM-01).

### 2.5 CL-16: RM-01 trace reading

- **Decision:** confirm that the workbook traces FR → RE only, while the capability IDs live in SRS 6.4.
- **Now:** the workbook has no capability IDs.
- **Recommendation:** confirm. Adding them would be a workbook change outside the Freeze's listed changes.
- **Approver and action:** RM side; a confirmation.
- **Blocks:** final acceptance (RM-01).

### 2.6 CL-17: mode (e) for module-level items

- **Decision:** how mode (e) (local fix) applies to module-level items, which have no counterpart similarity, while RE-11 expects a module-level item fixed in place to count as a local fix.
- **Now:** the engine fails closed. Such an item stops its unit with a CL-17 message and nothing is guessed (`fail_closed.py`).
- **Recommendation:** treat a module-level item whose warning disappears while its line is touched, with no bulk, deletion or rewrite signal, as mode (e). That matches RE-11's expectation. The rule must be validated with the re-pilot labels.
- **Approver and action:** RM side. This is a default change, so it needs an FCN after G2.
- **Affects:** FR-56, D-14, RE-11; mode exports.
- **If decided:** code change plus RE-11 tests. **If left open:** any unit containing such an item fails.
- **Blocks:** real RG1 runs on most repositories.

### 2.7 CL-18: which RG10 outputs are linted and stored

- **Decision:** are outputs that are not insertable or not evaluable still linted, with their counts stored?
- **Now:** every output with a modified module is linted and stored. The rate is withheld, with a reason, where the output is not insertable or not evaluable. Outputs with no module get null counts and a reason (`rg10/counts.py`).
- **Recommendation:** confirm. Nothing is dropped, and the rate population stays as FR-61 defines it.
- **Approver and action:** RM side, because it shapes the RG10 analysis; a clarification.
- **Affects:** FR-61, RE-18, RG10 exports.
- **If rejected:** counts for those outputs are dropped; code and test change.
- **Blocks:** genuine RG10 runs.

### 2.8 CL-20: RG10 exit codes

- **Decision:** (a) does a run with missing outputs end with exit 2? (b) does restarting a run that completed with exclusions return 0 or 2?
- **Now:** (a) exit 2: missing outputs are exclusions. (b) exit 0: a restart does nothing (`rg10_job.py`).
- **Recommendation:** confirm both. (a) follows FR-59's evaluability values; (b) follows FR-48's "starting a completed run again shall do nothing and exit 0".
- **Approver and action:** RM side and Product Owner; a clarification. An FCN is needed only if FR-48 changes.
- **Affects:** FR-48, FR-58, FR-59; RM-04.
- **Blocks:** genuine RG10 runs.

### 2.9 Earlier provisional readings ("approved provisionally until G2")

- **Decision:** confirm or change the engineering readings that were approved during Task 7 to 9 only until G2:
  - D-2 similarity (R4);
  - D-3 formatting-only lines (R2);
  - bulk a2 counting;
  - base-rate history order (R5);
  - counterpart and repeated-name scopes (R3);
  - radon SLOC as radon computes it (P5);
  - Day 8 covariate readings;
  - RG10 new-import and redefinition definitions (D9-5);
  - RG10 execution-record readings (\[R\] in `execution.py`).
- **Now:** all are implemented, each named in its module.
- **Recommendation:** review them as one list with the RM side, and confirm each that the re-pilot protocol does not change.
- **Approver and action:** RM side. A confirmation needs nothing further; a change needs change control.
- **Affects:** FR-51 to FR-61; RE-03 to RE-18.
- **Blocks:** genuine runs of both studies.

### 2.10 RG1 re-pilot protocol

- **Decision:** approve a re-pilot protocol. The pre-registered failure action is one re-pilot with an alternative tracker, but SRS OI-09 says a pluggable tracker (B12) was not adopted. So the RM side must choose between:
  - an external tracker, which needs OI-09 reopened and new requirements;
  - TDEA's tracker, repaired under a deviation logged in advance and validated on fresh data;
  - stopping.

  The protocol must also fix the estimand, SESOI, τ, W, the margin and the event target.
- **Now:** no protocol exists.
- **Recommendation:** decide the tracker route first, because it decides whether any further engineering is needed.
- **Approver and action:** RM side, with supervisor approval as the RM lab requires.
- **Affects:** RG1's validity, RM-03, gates G5 and G6.
- **Blocks:** any genuine RG1 data.

### 2.11 RG10 re-pilot protocol and Option B wording

- **Decision:** approve a re-pilot protocol covering:
  - more T1 opportunities;
  - an analysis that survives zero-event arms;
  - a raw-API generator with at least 2 model families;
  - the human checks;
  - pre-specified values.

  The protocol must also state that the research harness executes outputs (RM-09).
- **Now:** no protocol exists, and no Option B harness has been built.
- **Recommendation:** state Option B explicitly, because TDEA never executes generated code (NFR-26).
- **Approver and action:** RM side, with the supervisor.
- **Affects:** RM-04, RM-09, G4 and G7.
- **Blocks:** any genuine RG10 data.

## Group 3: decisions needing an FCN or other formal change control

The Freeze (Appendix B) requires all three signatories for any change to a frozen item: the architecture, FR-48 to FR-62, NFR-24 to NFR-27, the data model, the bundle interface, or RE-01 to RE-20. Each change is logged as FCN-01 onwards, with its reason, the affected IDs and the effort. None exists yet.

### 3.1 CL-01 sign-off (with CL-02 and CL-12)

- **Decision:** sign the Freeze (rev 116). This means recording the exact astroid and radon versions (CL-02) and confirming the two derivations in SRS 6.1 (CL-12).
- **Now:** unsigned. The code pins radon 6.0.1, astroid 4.3.3 and Pylint 4.1.1 (CI records the resolved versions). Without a signature, no FCN can be issued.
- **Recommendation:** sign first, recording those pins, so that the FCNs below become possible.
- **Approver and action:** the three signatories; this is the sign-off itself.
- **Affects:** everything. SRS v2.3 and workbook v1.2 rest on the Freeze.
- **If signed:** change control works and the FCNs below can be raised. **If not:** decisions in this group have no formal route, and ASE-09 cannot be met.
- **Blocks:** genuine research data, since the protocol and engine rest on an unsigned baseline, and final acceptance. It does not block merging.

### 3.2 CL-14: name keys in FR-62 exports

- **Decision:** FR-62 exports every entity, and the commit entity holds four identity keys. Decision 2 says name keys are never exported. Which text governs?
- **Now:** Decision 2 governs. The author and committer name-key columns are left out, and commits carry the two e-mail keys only (`research_export.py`, `PROVISIONAL_CL14`). This export is new in PR #1.
- **Recommendation:** issue an FCN that amends FR-62 to follow Decision 2. This is the privacy-preserving reading, and NFR-27 points the same way.
- **Approver and action:** the three signatories; an FCN.
- **Affects:** FR-62, NFR-27, Appendix C, SRS 4.5.4; RE-19; every RG1 export and its data dictionary.
- **If approved:** no code change; the FCN is cited in the code. **If rejected:** the two columns are added to the export, and the privacy review of RM-06 must cover name keys.
- **Blocks:** I recommend recording an interim decision before merge, because merging puts this export on `main`. It blocks RG1 exports and final acceptance.

### 3.3 CL-15: exit codes for RG1 exclusions and for clone, network and disk errors

- **Decision:** (a) does an RG1 run with excluded lint failures or post-cut-off commits end with 0 or 2? (b) SRS v2.3 gives exit 4 to clone, network or disk errors, but the Freeze defines only 0 to 3.
- **Now:** (a) RG1 runs end with 0. (b) Exit 1 as a placeholder, with a printed note that says it does not mean invalid input (`cli.py`, `engine.py`). This was already on `main` before PR #1.
- **Recommendation:** (a) exit 2, so that "complete with exclusions" means the same for both studies. That extends a frozen definition, so it needs an FCN. If you prefer no FCN, keep 0 and report the exclusions in metadata. (b) An FCN that adds exit 4 as SRS v2.3 states.
- **Approver and action:** the three signatories; an FCN for (b), and for (a) if exit 2 is chosen.
- **Affects:** FR-48, FR-49, FR-51, SRS 4.5.1; RE-01; scripts that read exit codes.
- **If approved:** small code change and new tests. **If rejected:** the placeholder stays, and exit 1 stays ambiguous.
- **Blocks:** final acceptance. Decide by G3 (28 Oct).

### 3.4 CL-19: exit code when the FR-03 check fails at run time

- **Decision:** exit 1 or exit 4 when a repository is private, missing or empty, or GitHub is unreachable, during an RG1 run.
- **Now:** exit 1 placeholder with the note. This was already on `main`.
- **Recommendation:** exit 1 for private, missing or empty repositories, because the run file names something that cannot be analysed. Exit 4 for network and rate-limit failures, decided with CL-15 (b).
- **Approver and action:** a clarification for exit 1; exit 4 needs the CL-15 FCN.
- **Affects:** FR-48, FR-03; RE-01.
- **Blocks:** final acceptance. Decide by G3 (28 Oct).

### 3.5 Run-file schema readings (found in the records, not in the change log)

- **Decision 1, `lint_cache` in RG1 run files.** The code refuses this key and says the Freeze schema omits it (Task 7 decision 3). The Freeze copy I hold (rev 116, RG1 run-file schema) does show `lint_cache: ~/.tdea/lintcache.db # optional default`, and so does SRS v2.3. Confirm which Freeze revision governs. If rev 116 governs, the code is wrong, and accepting the key is a fix that needs no FCN.
- **Decision 2, omitted `tau` and `seeds`.** The schema shows both without marking them optional, while FR-56 gives tau a default of 0.7 and FR-48 only records seeds. Now: validate refuses a missing value and asks for it to be set.
- **Decision 3, Day 5 readings.** A window's `commits: null` is read as "no list". A bare date is read as 00:00 UTC, and offsets are converted (`run_identity.py`).
- **Recommendation:** confirm rev 116 as governing, and accept `lint_cache` (a fix). Keep tau and seeds required, which is stricter and reproducible. Confirm the Day 5 readings.
- **Approver and action:** the three signatories, as a clarification of frozen text. No FCN, unless a reading changes FR-48.
- **Affects:** FR-48, FR-52; RE-01, RE-04; RG1 run identifiers.
- **Blocks:** RG1 run files must not change after data collection starts, so settle this before the re-pilot. It does not block merging, because the reading is already on `main`.

### 3.6 Bundle content hash

- **Decision:** the Freeze names a bundle content hash in the RG10 run identifier but does not define it.
- **Now:** SHA-256 over the sorted lines "path TAB file SHA-256" of every regular file in the bundle. Symbolic links and line breaks in file names are refused (`bundle.py`, provisional since 23 Oct).
- **Recommendation:** adopt this definition and publish it to the harness side with the bundle schema (G1 was meant to do that).
- **Approver and action:** the three signatories, with the harness side. It is part of the frozen bundle interface, so record it as a clarification, or as an FCN if the text must change.
- **Affects:** FR-48, the bundle interface (SRS 4.5.3), RG10 run identifiers.
- **Blocks:** genuine RG10 runs.

### 3.7 FCN-01, pre-drafted contingency

- **Decision:** FR-57's exploratory fields become Should, if the gate plan slips. Nothing is needed unless G5 is at risk.
- **Now:** not applied; FR-57's fields are implemented.
- **Recommendation:** leave it unapplied.
- **Blocks:** nothing.

## Group 4: acceptance testing, scope, fixtures and documentation

### 4.1 CR-01: Selenium automation

- **Decision:** approve, narrow or reject CR-01, which proposes taking Selenium automation out of scope.
- **Now:** pending. The 63 browser cases are in scope and not executed, and none is marked passed. A Playwright smoke check (21/21 on fixtures) is developer evidence only.
- **Recommendation:** narrow CR-01 to the automation tool only. The 63 browser cases stay in scope and are executed by hand, following each case's steps, with results recorded in the workbook. This keeps ASE-02 (all 145 cases executed and recorded) intact, which matches your default position, and drops only the Selenium scripting effort. If automation is wanted later, the Playwright check could be extended, but that would also need the change record.
- **Approver and action:** the records name no approver for a change request. The Freeze (section 11) names the "63 Selenium browser cases" and keeps all 145 cases unchanged, and ASE-02 is in its Definition of Done. So I recommend a change record signed by the three signatories.
- **Affects:** Freeze section 11; workbook DASHBOARD, REPORT EXPORT and other browser sheets; ASE-02, ASE-11.
- **If narrowed or approved:** manual execution effort for 63 cases, and the limitation is recorded. **If rejected:** a Selenium suite must be written, run on the browsers the cases name, and recorded.
- **Blocks:** final acceptance. It does not block merging or research.

### 4.2 TC-048 vs TC-051 and FR-16: empty .py files

- **Decision:** TC-048 expects an empty `__init__.py` to be analysed with density 0.0. TC-051 and FR-16 expect empty files to be logged and skipped. One of them must change.
- **Now:** TDEA follows FR-16 and TC-051. TC-048's rule (SLOC 0 gives density 0.0) is tested on a comment-only `__init__.py`. TC-048 is recorded as partly executed.
- **Recommendation:** correct TC-048's input to a non-empty file with SLOC 0. FR-16 stays as written, and TC-051 is untouched.
- **Approver and action:** a workbook correction. You approve it as workbook owner, but the Freeze (section 11) keeps TC-001 to TC-145 unchanged, so the signatories should countersign it.
- **Affects:** TC-048, FR-15, FR-16. In real repositories, empty `__init__.py` files count as file errors: the itsdangerous smoke run recorded 56 over 69 commits.
- **If approved:** TC-048 can be executed as corrected. **If FR-16 is changed instead:** 0-byte files get SLOC-0 rows, and TC-051 changes.
- **Blocks:** final acceptance (ASE-02).

### 4.3 Official product fixtures

- **Decision:** supply the official fixtures, or accept fixtures built to the workbook's descriptions.
- **Now:** FX-S and FX-ERR were built during the sprint from the workbook text (`make_fx_product.py`). FX-M and FX-RISK exist only as stand-ins inside the workbook tests. These are missing: FX-M, FX-L, FX-RISK, FX-100, FX-101, FX-102, FX-UP, FX-DOWN, FX-XL, FX-EMPTY and FX-PRIV. FX-EMPTY and FX-PRIV must be real GitHub repositories (empty and private), which the live FR-03 checks also need. The Freeze also says FX-RG1 is pushed to a public team repository; I have not verified that it was.
- **Recommendation:** accept generated fixtures under version control as the official ones, each with its builder and version. Create FX-EMPTY and FX-PRIV on GitHub.
- **Approver and action:** Product Owner; record the fixtures in the workbook's fixture list.
- **Affects:** TC-052 to TC-054, TC-069, TC-073, TC-080, TC-082, the dashboard, export and NFR cases, and the live FR-03 cases.
- **Blocks:** final acceptance.

### 4.4 Formal execution and recording of the workbook

- **Decision:** who executes TC-001 to TC-145 and RE-01 to RE-20 for the record, and fills in ACTUAL RESULT and STATUS with defect IDs (ASE-02, ASE-03, ASE-11).
- **Now:** nothing is recorded. My automated tests are developer evidence. 35 of the 39 metric and scoring cases pass as tests, and the other sheets were not assessed case by case.
- **Recommendation:** you and the Scrum Master assign execution. Automated tests can be cited as evidence where they follow the case's steps; the rest are executed manually.
- **Approver and action:** Product Owner and Scrum Master; workbook STATUS columns.
- **Blocks:** final acceptance.

### 4.5 Manual platform and install checks

- **Decision:** schedule TC-143 on the three named platforms, and TC-131 (a clean pip-only install that runs an analysis from the README within 10 minutes).
- **Now:** CI runs on ubuntu-22.04, macos-15 and windows-2025. GitHub no longer offers the macOS and Windows versions that TC-143 names, so CI stands in but does not replace the manual runs. TC-131 has not been run.
- **Approver and action:** Product Owner; workbook record.
- **Blocks:** final acceptance (ASE-07, ASE-08).

### 4.6 SRS 2.4: Git as a prerequisite

- **Decision:** add Git to the SRS prerequisites.
- **Now:** the SRS omits it, and the README states it.
- **Recommendation:** add it at the next SRS revision (editorial). No requirement changes.
- **Approver and action:** signatories, at the next SRS revision.
- **Blocks:** nothing now; ASE-09 consistency at the end.

### 4.7 Documentation deliverables and editorial notes (CL-11, CL-07, CL-08, CL-10)

- **Decision:** schedule the CL-11 deliverables, and accept three editorial notes.
  - CL-11 deliverables: the architecture document, class diagram v1.2, the research sequence diagrams and the user guide (US23). The README exists.
  - CL-07: FR-59 adds `tree_sha256` across the boundary; record a note.
  - CL-08: no action needed.
  - CL-10: check the SRM calendar at the next revision.
- **Now:** none of the CL-11 deliverables exist.
- **Approver and action:** Product Owner.
- **Blocks:** final acceptance (ASE-09).

## Research-data dependencies needing action

Neither RG1 nor RG10 has been answered, and no genuine study observation exists. The full detail stays in the private [readiness audit](https://claude.ai/artifact/4n9XDwYdzehQRNDRYSMEAq). Nothing from it has been copied to GitHub.

What the project holds, by evidence class:

| Class | What exists | What it can support |
| --- | --- | --- |
| Synthetic fixtures | FX-RG1 v1 to v4, FX-PAIRS and FX-RG10 v1 and v2, with invented labels | Only that the engine computes what the SRS specifies (RE-01 to RE-20). No research claim |
| Real-repository product smoke test | pallets/itsdangerous through the product pipeline, with FR-03 stubbed | Only that the product runs on real history. No RG1 or RG10 result |
| Historical pilot materials (Sept 2026) | RG1: 3 repositories, pilot tracking files, rater packets and labels, and the 22 Oct human-validation scoring. RG10: 60 pilot generations and the pilot harness results | Feasibility only. Their gates were not met, they come from the pilot's own scripts and not TDEA, and the pre-registered failure actions require re-pilots |
| Genuine study observations | None | — |

Who must act:

| Party | Action | Unblocks |
| --- | --- | --- |
| You (Product Owner) | Get CL-01 signed (3.1). Decide the run-file and export items that touch the study (3.2 to 3.6). Set the RG10 budget figure. Make sure the machine that runs the study can reach GitHub (clone and FR-03 API) | A formal route for every other decision; valid run files and exports |
| RM owner | Supply CL-03 lists. Decide CL-04 and CL-17. Confirm D-1 to D-18 and the provisional readings (2.9). Supply the RG1 sample (repositories, windows, cut-off) and, optionally, P2's AI-commit lists | Real RG1 runs, which are currently refused (exit 3) |
| RM owner and supervisor | Approve the RG1 re-pilot protocol, including the tracker route against OI-09 and the pre-specified values. Arrange two human raters and the blinding procedure | The RG1 re-pilot (RM-03, G6) |
| RM owner and supervisor | Approve the RG10 re-pilot protocol: more T1 opportunities, a revised analysis, a raw-API generator with at least 2 model families, the human checks, and the Option B wording (RM-09) | The RG10 re-pilot (RM-04, G7) |
| Research harness side (RM work) | Build the Option B harness and sandbox. It must emit the frozen bundle with execution records, environment fingerprint and generation metadata (model version, decoding parameters, token usage, seeds), and agree the bundle content hash (3.6) | TDEA evaluating any real RG10 output (G4) |
| External providers | Model API access for at least 2 families, and local open-weights inference | RG10 generation |

TDEA's own remaining part is small. It is the run or evaluation itself, once these inputs exist, plus code changes for whatever the decisions above change. TDEA never executes generated code; the harness does (NFR-26).

## PR #1 merge-readiness status

PR #1 is technically mergeable. CI is green and there are no conflicts. It is not accepted, though, and it is not scientifically ready. Green CI shows that the automated tests pass. It does not show that the workbook is executed, that the decisions are made, or that either research question can be answered.

### Head commit and PR description

- **Head:** `357ecde` on `sprint-implementation`, over base `519d13d`. 8 commits; GitHub reports it mergeable with no conflicts.
- **Description:** updated after the push, and it names 357ecde. It does not include the final CI result, which is in a [PR comment](https://github.com/ThE-GuY-sHuBhAm/Technical-Debt/pull/1#issuecomment-6362114570). Its list of open items is shorter than this sheet: it lists 4 missing fixtures instead of 11, and leaves out CL-13, CL-16, the 3.5 run-file readings and the bundle hash. I have not edited it again.

### Required CI status

- **Required checks:** none. `main` has no branch protection, so GitHub enforces no checks.
- **What ran:** all 28 check runs on 357ecde succeeded, 14 on push and 14 on pull\_request:
  - tests on ubuntu-22.04, macos-15 and windows-2025 × Python 3.10 to 3.12;
  - quality gates on 3.10 to 3.12;
  - the dashboard guard;
  - the live GitHub API job.
- **Possible flake:** on the previous head, macOS / 3.11 failed once in the unchanged `test_re12` (git exit 128, no stderr). It passed on re-run and on both runs of this head. The cause is unknown, so it is a possible flake, not a fix.

### RE-20 evidence

- **Tests:**
  - `test_rg1_exports_are_identical_with_the_cache_off_and_on`: a cold run reports 0 hits; a second cold run lints afresh; a warm run reports one hit per lint request and 0 fresh lints; the exports are identical.
  - `test_two_rg10_evaluations_export_identically`.
  - The unit test `test_lookups_are_counted_as_hits_and_misses`.
- **Results:** these passed locally, and in the Python 3.11 CI jobs on all three operating systems, which run `tests/research`.
- **Limits:** this is RE-20 on synthetic FX-RG1 and FX-RG10 only. It is not recorded in the workbook, and the RM-05 archive of the RE-20 result has not been made.

### Genuine FR-03 integration tests

The four tests in `tests/product/test_github_live.py` send unauthenticated requests to the real api.github.com:

1. `test_a_public_repository_passes_the_check`: psf/requests is accepted.
2. `test_a_missing_repository_is_not_found`: a 404 becomes the not-found error.
3. `test_a_rejected_token_is_an_authentication_failure`: a well-formed but unissued token gives the 401 error.
4. `test_the_web_api_reports_a_missing_repository`: `POST /api/analyses` returns 422 with the three-part error.

CI evidence: job "live GitHub API (FR-03)", 4 passed and 0 skipped, in both runs ([job 120341736223](https://github.com/ThE-GuY-sHuBhAm/Technical-Debt/actions/runs/39931835341/job/120341736223) and job 120341705052).

Not covered live: a valid token, a private repository (needs FX-PRIV and a token), an empty repository (FX-EMPTY) and rate limiting. Mocked tests cover these. The itsdangerous smoke run still uses the stub.

### Workbook cases

In the metric and scoring scope, TC-034 to TC-054 and TC-068 to TC-085, there are 39 cases:

| Result | Count | Cases |
| --- | --- | --- |
| Pass as automated tests | 35 | 13 end to end on stored rows, 4 on stand-in fixtures (TC-069, TC-073, TC-080, TC-082), the rest at component level |
| Partly executed | 1 | TC-048 (item 4.2) |
| Not executed | 3 | TC-052, TC-053 (FX-L, browser), TC-054 (FX-100, frontend) |

Outside that scope, the other 106 cases were not assessed case by case, and the 63 browser cases are not executed. No case is formally recorded: the workbook's ACTUAL RESULT and STATUS columns are unchanged.

### Missing fixtures and manual checks

- **Fixtures:** FX-M, FX-L, FX-RISK, FX-100, FX-101, FX-102, FX-UP, FX-DOWN, FX-XL, FX-EMPTY and FX-PRIV (item 4.3).
- **Manual checks:**
  - TC-143 on the three named platforms;
  - TC-131, a clean install within 10 minutes;
  - the 63 browser cases (item 4.1);
  - the final demo (ASE-10).

### Unresolved approvals and what genuinely blocks merging

- **Under the project records:** nothing formally blocks merging. No record defines a merge gate, and `main` is unprotected. The Freeze governs change control, and the Definition of Done governs acceptance at G8, not branch merges.
- **Under your 08:57 instruction:** every open item on this sheet is unresolved, so the PR stays unmerged until you decide which items you require.
- **My assessment of what merging changes on `main`:**
  - Only CL-14 (item 3.2) would put a new reading on `main` that departs from a frozen text's wording: the FR-62 export leaves out two columns FR-62 lists. I recommend recording an interim decision on it before merge.
  - The CL-15, CL-19 and `lint_cache` readings are already on `main` from 519d13d.
  - The other new readings (CL-05, CL-06, CL-18, CL-20, OI-01 to OI-06, the bundle hash, TC-048 handling) fill gaps where the frozen text is silent. They are disclosed and isolated.
- **Not merge blockers, but blocking elsewhere:**
  - **Final acceptance:** CR-01, the formal workbook execution, the fixtures, the manual checks, the documentation and CL-01.
  - **Genuine research:** the RM and supervisor items in group 2, and the protocols.
