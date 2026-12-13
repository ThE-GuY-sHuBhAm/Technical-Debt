# TDEA research approval requests

Oct 23, 2026 · @Shubham

This note lists the research decisions that TDEA's research engine is waiting on, grouped by who must give them. It contains no study data.

Until each decision is made, the code applies a provisional reading. That reading is named in the code and is not a decision. Nothing here has been approved. No frozen specification has been changed.

To answer an item, write the decision, your name and the date beside it, or comment on it. Items marked FCN need a Freeze Change Notice signed by all three signatories, and only after the Freeze itself is signed (item S1).

| Name | Role |
| --- | --- |
| Shubham Shaw | Product Owner |
| Diya Ghosh | Scrum Master |
| Jayapradha J | Faculty Supervisor |

The RM side is the Research Methodology owner of RG1 and RG10.

## For all three signatories

| # | Request | Kind | Proposed answer | Decide by |
| --- | --- | --- | --- | --- |
| S1 | **CL-01: sign the Specification Freeze v1.0 (rev 116).** SRS v2.3 and workbook v1.2 rest on it. Change control, including every FCN below, starts only after this. | Sign-off | Sign | Now; it gates S2 and S3 |
| S2 | **CL-14 (proposed FCN-02).** FR-62 exports one file per Appendix C entity, so commit records would carry four identity keys. Decision 2 says name keys are never exported. | FCN | FR-62, SRS 4.5.4, Appendix C and RE-19 follow Decision 2: no name-key columns, and the e-mail keys are exported as author\_id and committer\_id. Effort about 0.5 dev-day (estimate). The code already leaves the name keys out, provisionally. | 29 Oct (FR-62 work package) |
| S3 | **CL-15(b) and CL-19 (exit code 4).** SRS v2.3 gives exit 4 to clone, network and disk errors, but the Freeze defines exits 0 to 3 only. The code prints exit 1 with a note as a placeholder. | FCN | Add exit 4 as SRS v2.3 states. Network and rate-limit failures during an RG1 run give exit 4. Private, missing or empty repositories give exit 1. | G3, 28 Oct |
| S4 | **CL-15(a): exit code of an RG1 run with exclusions.** Should it be 0 or 2? | FCN only if 2 | Exit 2, so that "complete with exclusions" means the same for RG1 and RG10. Alternative with no FCN: keep 0 and report the exclusions in metadata. | G3, 28 Oct |
| S5 | **RG1 run-file readings.** (1) The code refuses `lint_cache` in RG1 run files, but Freeze rev 116 and SRS v2.3 list it as optional. (2) tau and seeds are required in run files. (3) A null window commit list means no list; a bare date means 00:00 UTC. | Clarification | (1) Confirm rev 116 governs, and accept `lint_cache`. That is a code fix and needs no FCN. (2) Keep tau and seeds required. (3) Confirm. | Before the RG1 re-pilot |
| S6 | **RG10 bundle content hash.** It is named in the run identifier but never defined. The code uses SHA-256 over sorted lines of "path TAB file SHA-256". | Clarification, with the harness side | Adopt this definition and publish it with the bundle schema. | Before genuine RG10 runs |

## For the RM side (with the supervisor where noted)

| # | Request | Kind | Proposed answer | Decide by |
| --- | --- | --- | --- | --- |
| R1 | **CL-03: supply the versioned AI-tool, bot, package-filter and bulk lists.** Each list gets a version and a hash recorded in run metadata. Until the lists exist, every real RG1 run is refused with exit 3. | RM input | Supply the lists. TDEA will not invent entries. | Overdue (G2, 22 Oct) |
| R2 | **CL-04: E0402 under lone-file linting.** Keep it enabled or disable it. | RM decision; disabling needs an FCN (new profile hash) | Keep enabled, unless the RM side has evidence against it | Overdue (G2) |
| R3 | **RM-02: confirm D-1 to D-18 and the research profile as used.** | Confirmation | Confirm | Before the RG1 re-pilot |
| R4 | **CL-13 and CL-16: traceability.** Confirm the handoff → FR → RE mapping in SRS 6.4, and that the workbook traces FR → RE only. | Confirmation | Confirm | Before final acceptance (RM-01) |
| R5 | **CL-17: how mode (e), local fix, applies to module-level items.** The engine currently fails closed on such items. | RM decision; needs an FCN after G2 | RM to define | Overdue (G2) |
| R6 | **CL-18: RG10 outputs.** Every output with a modified module is linted and its counts stored. The rate covers insertable, evaluable outputs only. | Clarification | Confirm | P3, 10 Nov |
| R7 | **CL-20, with the Product Owner.** (a) An RG10 run with missing outputs ends with exit 2. (b) Restarting a completed run does nothing and exits 0. | Clarification | Confirm both | P3, 10 Nov |
| R8 | **Engineering readings approved "provisionally until G2".** These include D-2 similarity, D-3 formatting-only lines, bulk a2 counting, base-rate history order, the counterpart and repeated-name scopes, radon SLOC, the Day 8 covariate readings, the RG10 new-import and redefinition definitions, and the RG10 execution-record readings. | Confirmation; a change needs change control | Review as one list and confirm each one the re-pilot protocol does not change | Before either re-pilot |
| R9 | **RG1 and RG10 re-pilot protocols, with supervisor approval.** The RG1 tracker route must be chosen first: an external tracker, TDEA's tracker under a pre-logged deviation, or stopping. | RM protocol | RM to write; supervisor to approve | Before G5 (9 Nov) and G4 (6 Nov) |

## For the Product Owner

| # | Request | Kind | Proposed answer | Decide by |
| --- | --- | --- | --- | --- |
| P1 | **CL-05: RG10 run-file keys.** Only the four frozen keys (kind, store, bundle, smell\_mapping) are allowed. | Clarification | Confirm, with no FCN | P3, 10 Nov |
| P2 | **CL-06: `tdea research validate` checks the run file only.** The bundle is checked when the run starts. | Clarification | Confirm | P3, 10 Nov |
