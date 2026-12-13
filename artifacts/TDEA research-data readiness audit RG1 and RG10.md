# TDEA research-data readiness audit: RG1 and RG10

Oct 23, 2026 · @Shubham

## Bottom line

Neither RG1 nor RG10 has been answered. TDEA has produced no genuine study observation for either question. The research engine has so far run on synthetic fixtures only, and real RG1 runs are refused by design until the CL-03 lists are complete.

The only real research data in the project are the September pilot materials in `evidence_gate.zip`. These were produced by the pilot's own scripts, not by TDEA, and the pilot gates they fed were not met. For RG1 that includes the human-validated local-fix precision gate, evaluated on 22 Oct and not met. These pilot data cannot be reused as study data. The pre-registered failure actions require a re-pilot for both questions, and neither re-pilot protocol has been approved.

Scope: this audit covers what exists in this project's files and the `sprint-implementation` branch on 23 Oct 2026. It does not rescore or reopen any pilot or human-validation result. Every figure quoted is copied from the archived pilot report (`Evidence_Pilot_Validation_Gate.md`) or the stage-2 output (`stage2_output.json`).

## Evidence classes

Everything the project holds falls into one of four classes. Only the last could ever support a research claim, and TDEA has produced none of it.

| Class | What it is | Examples in this project | What it shows | What it cannot show |
| --- | --- | --- | --- | --- |
| Synthetic fixtures | Hand-built git histories and bundles with invented labels, made for the RE checks | FX-RG1 v1–v4 (`tests/fixtures/make_fx_rg1*.py`); FX-RG10 v1–v2 (`make_fx_rg10*.py`); the harness stand-in `rg10_harness_side.py`; trace labels from a synthetic subject-line classifier | That the engine computes what the SRS specifies (RE-01 to RE-20 pass). The suite has 1,300 passing tests and 37 expected failures | Anything about real repositories or real models. These are not research data |
| Real-repository smoke tests | The product pipeline on a public repository, with the FR-03 check stubbed | pallets/itsdangerous, 69 of 677 commits sampled, Complete in 108 s (`tdea_code/dashboard_smoke/real_run_itsdangerous.txt`) | That the product runs end to end on real history | Any RG1 or RG10 result. It is a product run, not a research run, and it uses no research store, lists or protocol |
| Pilot materials (Sept 2026) | Outputs of the pilot's own scripts (`evidence_gate/code`, `rg10/engine`, `rg10/harness`) | RG1: 3 repositories, per-repository tracking files, rater packets and labels. RG10: 60 generations (block r1) and the pilot harness results | Feasibility. They fed the go/no-go gates | Study results. The gates were not met, and the data come from a different tool and a protocol that requires a re-pilot |
| Genuine study observations | Data collected under an approved study protocol through TDEA, passing its validation gates | **None** | — | — |

No test result, smoke run or pilot figure in this project answers RG1 or RG10.

## RG1 readiness

RG1 is not ready for data collection. Of the five inputs it needs, only TDEA's engine side is in place, and that has been verified on synthetic histories only. The study sample, complete lists, a validated tracker and an approved re-pilot protocol are all missing.

| Input | Available now | Provenance | Measured so far | Missing |
| --- | --- | --- | --- | --- |
| Eligible repository events | Pilot only: microsoft/NLWeb, langgenius/dify-official-plugins and vllm-project/llm-compressor; introductions 2025-07-01 to 2026-03-31, W = 6 months | Pilot scripts (`code/rg1_pilot.py`), `rg1/per_repo/*` in `evidence_gate.zip` | 94 AI-traced commits (38 introducing a warning); 990 AI and 5,708 non-traced introduced warnings; 40 and 1,115 disappearances | The RM sample for the re-pilot (RM-03): repository list, windows and cut-off. The pilot found about 100 AI events are needed and 3 repositories gave 40, so more repositories are required. P2's AI-commit lists (`commits.zip`, `results-out.zip`) were never downloaded (Hugging Face was blocked) |
| AI-tracing evidence | TDEA's FR-54 provenance code, tested on synthetic trailers (RE-08, RE-09) | `tdea/analyzer/research/rg1/provenance.py` | Nothing on real commits through TDEA | Real-commit validation of the AI patterns. Whether AI trailers survive squash and merge, and which tools leave no trace, are open (pilot Phase 5, item 4) |
| Versioned classification lists (CL-03) | Version 0.1 of the AI-tool, bot, package-filter and bulk lists. Entries are quoted only from P2's paper, SRS D-4 and the pilot protocol, and every list is marked incomplete | `tdea/analyzer/research/rule_lists.py` | — | Complete lists from the RM side, with their matching rules (due G2, 22 Oct). Until then a real RG1 run is refused with exit 3 |
| Warning-tracking measurements | Pilot tracker results; TDEA's FR-55/56 tracker tested on synthetic histories | Pilot: `gate_metrics.json`; human validation: `stage2_output.json` (scored 22 Oct) | Tracker "real disappearance" share: AI 0.80 \[0.65, 0.90\], non-traced 0.75 \[0.66, 0.82\], gate ≥ 0.75 lower bound not met. Local-fix precision, AI raters: 21/37 = 0.57 \[0.41, 0.71\]. Human raters: 16/37 = 0.43 \[0.29, 0.59\]. Gate ≥ 0.70 lower bound not met | A tracker that passes both gates on a fresh sample. TDEA's tracker has never run on real data |
| Approved re-pilot protocol | **None** | The pre-registered failure action (Methodology report, Part 20 D) is one re-pilot with an alternative tracker, for example SonarQube's issue tracking, or stop | — | An approved protocol that settles the points below |

The re-pilot protocol has to settle these points before any study data can be collected (pilot report, Phase 5):

1. **Which tracker.** The pre-registered action names an alternative tracker. SRS OI-09 records that a pluggable tracker interface (B12) was not adopted, so TDEA can run only its own tracker. A repaired TDEA tracker is allowed only as a deviation logged in advance and validated on fresh repositories and events. The RM side has to decide which route applies.
2. **Estimand and SESOI.** Is the outcome local-fix incidence, or the local-fix share among disappearances (RG1′)? The §6 reference effect of 10 points needs re-specifying.
3. **Thresholds to pre-specify:** τ, W (6 or 12 months), the equivalence margin, and the number of AI events (at least 100).
4. **Clustering and merges.** The ICC is 0.75 for AI warnings, and merges hide traces on first-parent history.
5. **Human raters.** Two raters with the blinding procedure of deviation log H-1.

These are research decisions. The engineering cannot make them.

## RG10 readiness

RG10 is not ready for data collection either. TDEA's side of the frozen harness interface is built and tested: bundle ingestion, the static check and the FR-61 counts. Its only input so far has been synthetic bundles. Real study outputs, generation metadata, a frozen-layout bundle and an Option B harness are all missing.

| Input | Available now | Provenance | Measured so far | Missing |
| --- | --- | --- | --- | --- |
| Actual model-generation outputs | 60 pilot outputs (replicate block r1: 10 tasks × 2 smell types × 3 conditions) of the 180 planned | `rg10/generations/*.md` in `evidence_gate.zip`. They were generated by Claude Haiku 4.5 through an agent harness, following `raters/RG10_generator_instruction.txt` | Insertable 60/60; hidden tests pass 59/60. Injected-arm targets: T1 10/14, T2 19/24. Clean and placebo arms: 0 | Study outputs from raw API calls by at least 2 model families, one of them open-weights (pilot Phase 5). The pilot outputs are confounded: the proxy's system prompt advises following existing conventions. The T1 floor failed (10 < 20) |
| Reproducible input bundles | Pilot materials: 2 projects, 10 tasks with hidden tests, 12 validated variants, 60 prompts, and a 180-row seeded generation manifest | `rg10/projects`, `tasks`, `variants`, `prompts` and `generation_manifest.csv` | Variant validity 12/12; harness dry run 100/100 | A bundle in the frozen layout (`bundle.json`, outputs, execution records; SRS 4.5.3) built with TDEA's `prepare_module` and `tree_sha256`. None exists. G4 (6 Nov) is the harness's delivery of the re-pilot bundle. Re-piloting also needs more T1 opportunities, because the total is only 14 |
| Generation metadata | **None** for the pilot outputs. The manifest records task, smell, condition, replicate and run order only | `generation_manifest.csv` | — | Model version strings, decoding parameters (temperature), token usage and seeds where supported (pilot Phase 5, item 4). Without these, outputs are not reproducible |
| Usable external Option B harness | No. The pilot harness (`rg10/harness/evaluate.py`) executes outputs in a subprocess and writes pilot rows. It does not write TDEA's bundle or execution records. TDEA's tests use a stand-in for the harness's preparation step only (`tests/fixtures/rg10_harness_side.py`) | Pilot code; TDEA test fixture | The pilot harness scored 60 outputs | A research-side harness (RM work, RM-09) that runs outputs in a network-less, time-limited sandbox, writes execution records and an environment fingerprint, and emits the frozen bundle. The RG10 protocol text must also state that the harness executes the outputs (Option B, RM-09) |

The re-pilot protocol has to settle these points (pilot report, Phase 5):

1. **Floor action.** Add T1 opportunities, then re-pilot.
2. **Analysis.** The pilot ran into complete separation: the clean and placebo arms had zero events. Switch to exact or permutation tests, or to Firth-type models, and add a comparison smell type with a non-zero baseline.
3. **Generator.** Use raw API calls without a convention-following system prompt, and at least 2 model families.
4. **Validation.** A human check of the 29 detections with a second rater, a human realism audit of the variants, and an assessment of W0702.
5. **Pre-specified values.** SESOI, floor rule, equivalence margin, detector-precision bound per rule, and budget.

TDEA itself never executes generated code (NFR-26). It reads the harness's execution records, and nothing in this audit changes that.

## External dependencies and preconditions

Genuine study data can be collected only after every precondition below is met. None is met today. Most are owned outside the engineering work.

| Dependency | Needed for | Owner | Status on 23 Oct |
| --- | --- | --- | --- |
| Signed Specification Freeze and SRS (CL-01) | Both | Signatories | Unsigned |
| D-1 to D-18 and the lint profile confirmed, including E0402 (RM-02, CL-04) | RG1 | RM side | Due G2, 22 Oct; not recorded as done |
| Complete CL-03 lists with matching rules | RG1 | RM side | Version 0.1, incomplete |
| CL-17 decision (mode e for module-level items) | RG1 | RM side | Open; the engine fails closed |
| Approved RG1 re-pilot protocol, with the tracker route decided against OI-09 | RG1 | RM side, owner | Not written |
| RM repository sample, windows and cut-off | RG1 | RM side | Not supplied |
| P2 AI-commit lists, downloaded locally | RG1 (optional input) | RM side | Not downloaded |
| Two human raters and blinding procedure for the re-pilot labels | RG1 | RM side | Not arranged for the re-pilot |
| GitHub access (clone; FR-03 API) from the machine that runs the study | RG1 | Operator | Clone works in this sandbox; the API is blocked here |
| Approved RG10 re-pilot protocol, with the Option B wording (RM-09) | RG10 | RM side, owner | Not written |
| Option B research harness and sandbox that emit the frozen bundle | RG10 | RM side | Not built |
| Model API access for at least 2 families, plus local open-weights inference | RG10 | RM side | Not available in this environment |
| Budget figure | RG10 | Owner | Not set |

Preconditions before RG1 study data count as genuine:

- [ ] CL-01 signed, and D-1 to D-18, CL-03, CL-04 and CL-17 decided
- [ ] Re-pilot protocol approved, with the tracker route, estimand, SESOI, τ, W, margin and event target pre-specified
- [ ] Re-pilot run through TDEA on the RM sample, exit 0, and exported with metadata (RM-03, gate G6)
- [ ] The re-pilot passes the tracker accuracy gate (lower bound ≥ 0.75) and the local-fix precision gate (lower bound ≥ 0.70) with human raters, on a fresh sample
- [ ] Full-study protocol approved; only then are full-study runs collected

Preconditions before RG10 study data count as genuine:

- [ ] CL-01 signed; CL-05, CL-06, CL-18 and CL-20 decided
- [ ] Re-pilot protocol approved, with the added T1 opportunities, the revised analysis, the raw-API generator, model families and the pre-specified values
- [ ] Option B harness delivers the re-pilot bundle in the frozen layout, with generation metadata (G4)
- [ ] TDEA evaluates and exports the bundle; every unevaluable output is re-run or listed with its reason (RM-04, gate G7)
- [ ] The floor, detector-precision and validity gates are met; then the full-study protocol is approved

The engineering side can help in two places without touching research decisions. It can run the RG1 re-pilot once the inputs above exist. It can also check a delivered RG10 bundle against the frozen interface.
