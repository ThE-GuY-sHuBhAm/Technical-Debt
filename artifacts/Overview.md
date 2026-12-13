# TDEA Stage 3: re-pilot protocols and decisions

Oct 23, 2026 · @Shubham

> **Stage 4 started 2026-10-24T04:36:52Z (ODL-12)**, when E-7 was locked. No earlier record defines Stage 4, so it is taken from Shubham's 04:36Z instruction: resolve the pre-generation prerequisites in "Before genuine data". Generation stays NO-GO until he authorizes it. Live status per item is in the Before genuine data tab.

Neither study can collect genuine data yet. This doc holds draft re-pilot protocols for RG1 and RG10, every open decision with a recommendation, and the next engineering task. Nothing here is approved until you decide it.

## Where things stand

TDEA's engine side of both studies is built and tested on synthetic fixtures only. Every remaining blocker is a decision, an input from you, or research-side tooling.

| Needed before genuine data | RG1 | RG10 | Who |
| --- | --- | --- | --- |
| Governance route and time-stamped protocol | G-1, G-2 | G-1, G-2 | You decide |
| Approved re-pilot protocol | Draft v0.1 (tab 2) | Draft v0.1 (tab 3) | You decide |
| Measurement route | Tracker route R1-1 | Primary contrast R10-1 | You decide |
| Content only you can supply | CL-03 lists (S-1) | Models, API key, budget (R10-4, R10-8) | You |
| Second human rater | R1-8 | R10-9 (same person) | You arrange |
| Engine rules still open | CL-17, E0402, CL-14 (S-2 to S-4) | C9 key names (S-12) | You decide; I implement |
| Research tooling outside TDEA | Persistence check, packet builder, sample draw | Option B harness (sandbox, execution records, bundle) | Me |
| Materials | Sample drawn from P2's list | Six added T1 tasks (R10-6) | Me drafting, you approving |
| Run | Your machine (R1-11) | Harness on a Docker host | You run; I support |

## Decide first

These six unblock the most. The register tab has 54 entries in all, each with a dropdown for your decision.

1. **G-1, governance route.** Recommended: an owner decision log, with owner change notes (OCN) in place of co-signed FCNs, the gap stated wherever it matters. Every other decision is recorded through it.
2. **R1-1, RG1 tracker route.** Recommended: TDEA's frozen tracker plus a persistence check fixed before data, recorded as a deviation from the named example (SonarQube). It decides whether more RG1 engineering is needed.
3. **S-1, CL-03 lists.** Only you can supply them, from P2's published description. Until then TDEA refuses every real RG1 run.
4. **R1-8 and R10-9, a second human rater.** Both studies' human gates need two people. Without one, RG1's κ gate cannot be evaluated and RG1 cannot pass.
5. **R10-4 and R10-8, models and budget.** An Anthropic API key, a machine that can run a 7B open-weights model, and a cap (USD 30 proposed).
6. **R10-1 with R10-6, RG10 contrast and materials.** Injected vs placebo as the primary contrast, and six added tasks for T1 opportunities.

## Governance

The Freeze takes effect only when all three signatories sign, and any change to a frozen item needs all three (Appendix B). You alone cannot meet that, so I recommend a transparent owner route rather than a workaround (G-1).

- **Constraint, exactly:** Freeze Appendix B names Shubham Shaw (Product Owner), Diya Ghosh (Scrum Master) and Jayapradha J (Faculty Supervisor). The sign-off table is blank (CL-01). The no-FCN window for D-1 to D-18 and the rule lists closed on 22 Oct.
- **Resolution:** an owner decision log (ODL-nn) for clarifications and confirmations, and owner change notes (OCN-nn) in the FCN format for anything that changes frozen behaviour. Each entry states that the co-signatures were not obtained. The sign-off table stays blank, and nothing is ever labelled FCN, signed or approved by others.
- **Integrity safeguards** for a single researcher: protocols and seeds time-stamped by hash before data (G-2); fixed scoring rules; a second human rater; September results never rescored or pooled.
- **What I will not do:** fill the sign-off table, describe an owner decision as co-signed, or make a public commit or other outward step without your go.

## Engineering

**Next concrete task: E-2, Freeze revision 116 conformance in the research CLI.** Accept `lint_cache` in RG1 run files (FR-48 schema, FR-52) and end a unit stopped by a clone, network or disk error with exit 4, so that the next run resumes (FR-48; RE-01 step 7, now a strict expected failure). Both are stated by the governing Freeze, so no decision is needed. I start it now on PR #1's branch, after E-1.

| # | Task | Status | Blocked by |
| --- | --- | --- | --- |
| E-1 | Bring PR #1's branch up to date by merging main into it (no rebase), as approved with Path B | Starting now | Nothing |
| E-2 | Freeze rev 116 conformance: `lint_cache` key and exit 4 | Starting now | Nothing |
| E-3 | Option B harness, execution and assembly stages, outside the `tdea` package: prepare with TDEA's `prepare_module` and `tree_sha256`, run in a Docker sandbox with no network, write execution records and the environment fingerprint, assemble one bundle per project. Checked end to end by TDEA on FX-RG10, and privately on the pilot materials. No generation | Next | Nothing for these stages; generation waits for R10-4 |
| E-4 | RG1 persistence check, packet builder and gate scorer (reusing the pilot's Wilson, Newcombe and κ functions) | Waiting | R1-1, R1-2 |
| E-5 | Engine changes for decided items: CL-17, E0402, C9 key check, CL-19 exit split | Waiting | S-2, S-3, S-12, S-6 |
| E-6 | Sample-draw script: P2 list at a pinned commit, pool filters, hold-out, committed seed | Waiting | R1-7 |
| E-7 | Six RG10 tasks drafted for your approval | Waiting | R10-6 |
| E-8 | Architecture document (US23) | Queued | P-12 |

Each increment is reported with the requirement, the code changed, the tests run, the evidence, the remaining blocker and the next task. Nothing from pilot or re-pilot data goes into the public repository.
