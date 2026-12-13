# TDEA Specification Freeze v1.0

Oct 5, 2026 · @Shubham

RG10 code runs only in the external research harness (Option B): TDEA never executes model-generated code and reads SHA-verified execution results instead. Author identities are pseudonymised at ingestion with a local HMAC key, so the research store, logs and exports hold author and committer identities only as keyed pseudonyms.

The product stays as it is: FR-01 to FR-47, the four product entities and all 145 Selenium cases are unchanged. This freeze governs implementation until SRS v2.3 and workbook v1.2 are issued.

## Decision 1 — RG10 sandbox: Option B

TDEA needs RG10 execution *results*, not execution itself. The research harness imports and tests each output in its own sandbox; TDEA verifies those results against the exact module it analyses and applies the rules.

Execution touches RG10 in two places only. The import half of insertability (C3) decides which outputs enter the rate denominators, and the hidden and project tests (C4) give the secondary outcome. The primary outcome, smell counts on added lines ÷ declared opportunities, is static.

| Criterion | Option A — TDEA executes | Option B — harness executes, TDEA reads results |
| --- | --- | --- |
| RG10 methodology | Complies, if the same sandbox works on every researcher machine | Complies unchanged: same question, conditions, outcomes and denominator rules. Only the component that runs the C3 import and C4 tests moves |
| SRS impact | FR-59, FR-60 and NFR-26 stay; needs the OI-08 exemption from NFR-21 and CON-06; building test environments with pip breaks the “No other hosts” rule | FR-59, FR-60 and NFR-26 rewritten; runtime-analysis exclusion restored; Sandbox interface removed; OI-08 closed with no exemption |
| Complexity in TDEA | 6–10 dev-days: process isolation, CPU, memory and time limits, network block, per-project test environments, cleanup after a kill, OS-specific code | 1.5–2.5 dev-days: execution-record schema and validation, SHA matching, rule application, public prepare\_module. Plus 2–3 days in the harness, outside TDEA |
| Security | Untrusted code runs beside the research store, the pseudonymisation key and any PAT in the environment; pure-Python network blocking can be bypassed by the code itself | Untrusted code never runs in TDEA. It runs in the harness container with no network and no access to the key or store; TDEA only parses and lints text |
| Windows / macOS / Linux | Strong isolation is Linux-only (namespaces, seccomp, cgroups); macOS and Windows get weaker limits or none | TDEA stays pure Python on all three; the harness runs wherever the RM side runs its container |
| pip-only installation | Fails: strong isolation needs Docker, bubblewrap or admin rights, and test environments need extra installs | Holds: TDEA adds no non-pip dependency; harness tooling is not part of the TDEA installation |
| Selenium impact | None (headless) | None (headless) |
| Seven-week feasibility | The riskiest work lands in S6, when RG10 data is due; a sandbox failure blocks RG10 | 2–3 days of routine work move to the harness, which exists anyway for generation; TDEA's part is small and is tested with the FX-RG10 fixture bundle |
| Reproducibility | Timeout outcomes vary with each laptop's speed and OS, so RG10 record files cannot be byte-identical | Execution happens once, in one pinned environment with a recorded fingerprint; re-evaluation in TDEA is deterministic and byte-identical |
| Research validity | Preserved only if limits behave identically on every machine | Preserved under the six conditions below; missing or mismatched results are listed, never dropped |

**Recommendation: Option B**, under six conditions that keep what TDEA analyses identical to what the harness executed:

1. **Same module and tree.** The harness builds every module with TDEA's public `prepare_module` (same `PREPARE_MODULE_VERSION`), hashes the tree it will execute with TDEA's tree\_sha256, and records both values: the modified module and the whole tree (variant copy, modified module and hidden tests). TDEA recomputes both and compares.
2. **Same interpreter.** Imports and tests run on Python 3.11.x, the research-profile interpreter. Records from any other version are rejected: Python 3.12 accepts f-strings that 3.11 rejects (PEP 701), so parse results can differ.
3. **Same tests.** Each record lists exactly the task's declared hidden and project test IDs. A mismatch makes only that output's test outcomes unevaluable; the output stays in the smell rates.
4. **Protocol sandbox kept.** One environment fingerprint for the whole bundle, with network “none”, per-import and per-test time-outs and resource limits; a bundle mixing fingerprints is rejected.
5. **Rules live in TDEA only.** Insertable = parses in TDEA ∧ import ok in the record ∧ both hashes match. Non-insertable outputs fail both suites; denominators follow FR-61.
6. **TDEA never executes, imports or evaluates bundle code** (NFR-26). An output with a missing, mismatched or wrong-version record is unevaluable and listed with the reason; the run ends complete with exclusions (exit 2).

Option B creates no separate RM tool. The RG10 methodology already places materials, prompts and generation in the research harness; Option B adds one stage to it. The RG10 protocol needs one procedural sentence saying the harness executes the outputs; hypotheses, conditions, outcomes and the analysis plan are unchanged.

## Decision 2 — Author identities: pseudonymise at ingestion

Identities are pseudonymised the moment a commit is read. TDEA classifies provenance on the raw strings in memory, replaces names and e-mails with keyed hashes, and only then writes anything. No author, committer or trailer identity, and no e-mail address in a commit message, reaches the research store, the logs or any export in raw form.

**Identity key** = HMAC-SHA-256(pseudonymisation key, normalised value), as 64 lowercase hex characters. E-mails are trimmed and case-folded; names are NFKC-normalised, trimmed, whitespace-collapsed and case-folded. An empty value gets no key (null). No `.mailmap` is applied.

**Pseudonymisation key** = 256 random bits in a local key file, created on first use with owner-only permissions. Its fingerprint (first 16 hex characters of SHA-256 of the key) is recorded with every run and export; the key itself is never stored elsewhere or exported.

| Location | Raw names and e-mails | What is held |
| --- | --- | --- |
| Temporary clone | Yes | Git objects as cloned; deleted after the repository's last unit (FR-10) |
| Process memory during ingestion | Yes, per commit | Provenance matching, key computation, message rewrite; then discarded |
| Research store (research.db) | No | Four keys per commit (author and committer, name and e-mail), trace status, tool, method, pattern IDs, bot flag, rewritten message |
| Logs and console | No | SHAs, paths and counts only |
| Lint cache | No | No author data; names written in code are not detected (R5) |
| Exports | No | author\_id and committer\_id (the e-mail keys), same-account flags, rewritten messages, SHAs, URLs; name keys are not exported |
| Key file | — | The key; local, owner-only |
| Product store (tdea.db) | Yes | Unchanged: author name and e-mail for dashboard display (FR-07) |

| Need | Computed from | When |
| --- | --- | --- |
| AI-traced provenance | Raw author, committer and Co-authored-by strings against the versioned AI pattern list | In memory, before keys exist |
| Non-traced and bot status | Raw strings against the AI and bot lists; an AI match wins over a bot match | In memory, before keys exist |
| Resolver provenance | c1's stored trace status and tool | From the store |
| Same-name and same-e-mail flags | Equality of the author name keys, and of the author e-mail keys, of c and c1; null if either key is null | From the store (keys are deterministic) |
| Account covariates (tenure, prior commits to the file, later activity) | The author e-mail key, used as the account | From the store |

**Message rewrite.** Identity trailers of the form `<Word>-by: Name <e-mail>` (Co-authored-by, Signed-off-by, Reviewed-by and similar) become `<Word>-by: id:<e-mail key>`, or `<Word>-by: id:none` when the trailer has no e-mail. Any other e-mail address in the message becomes `id:<e-mail key>`. Names in free text, @-mentions and identities inside code excerpts are not detected (risk R5).

The answers to the six questions:

- **Stored locally:** the research store with keys only, the key file, and the temporary clone during a run. The product store is unchanged.
- **Used for computation:** raw values only in memory, for pattern matching and key computation; everything downstream uses keys.
- **Exported:** e-mail keys as author\_id and committer\_id, the flags and the rewritten messages. Never exported: raw values, name keys, the key.
- **Pseudonymised:** author and committer names and e-mails, names and e-mails in identity trailers, and e-mail addresses anywhere in a message.
- **When:** at ingestion, before the first write. One export mode exists, so there is no “release” step to forget.
- **Local-only:** yes. TDEA has no upload, sync or sharing function; sharing an export is a release decision under the RM ethics plan.

Runs must use the same key to produce comparable keys, so the exporter refuses to combine runs with different key fingerprints. Pseudonymised is not anonymous: SHAs and URLs lead back to the public commit. The SRS text is the Personal data constraint in section 5 and NFR-27.

## 1. Final system scope

> The Technical Debt Evolution Evaluator (TDEA) is one locally installed Python application with two entry points over the same five-layer architecture. The web interface is the unchanged product (FR-01 to FR-47), which analyses a public GitHub Python repository commit by commit and presents debt trends, reports and comparisons.
>
> The command line runs the headless research engine (FR-48 to FR-62), which writes pseudonymised, record-level data to a separate research store and exports it for two studies: RG1, which follows Pylint warnings introduced by AI-traced and non-traced commits to a local fix or censoring, and RG10, which statically evaluates LLM outputs using execution results supplied by the research harness. TDEA does not generate LLM outputs, execute generated code or compute statistics.

Outside TDEA, in the research pipeline: repository sampling, RG10 materials, generation and execution (the research harness), all statistics, labelling and figures.

## 2. Final architecture

The research engine adds modules to four of the five layers and changes no existing module's behaviour. The one shared piece is the single-analysis lock that CON-03 already requires of both entry points.

&#91;embedded content: TDEA architecture · five layers, product and research zones, external research pipeline\]

Shaded research modules sit beside the unchanged product in every layer; only files and the `prepare_module` function cross TDEA's boundary.

| Layer | Existing modules (unchanged) | New research modules | What the new modules do |
| --- | --- | --- | --- |
| dashboard | HomeView, ProgressView, ResultsDashboard, ComparisonView, ApiClient | None | No research screen and no optional UI |
| api | AnalysisController, ResultsController, ExportController, ReportBuilder, ApiError | ResearchCli, ResearchExporter | ResearchCli: `tdea research validate \| run \| status \| export`, exit codes, PAT from the environment or a prompt; calls ResearchService only. ResearchExporter: CSV, JSON and JSONL record files, metadata.json, data\_dictionary.csv |
| aggregator | AnalysisService, AnalysisJob, ResultStore, DebtScorer, DebtAnalytics, the four product entities | ResearchService, ResearchJob, ResearchStore, LintCache, KeyStore, AnalysisLock | ResearchService: run lifecycle facade. ResearchJob: unit planning, resume, one transaction per unit. ResearchStore: research.db. LintCache: lintcache.db, a separate SQLite file shared by all stores, used by the analyzer through an interface. KeyStore: key file and fingerprint. AnalysisLock: an OS advisory lock (fcntl on POSIX, msvcrt on Windows) taken by both services and released when the process exits (CON-03) |
| analyzer | AnalysisEngine, MetricAnalyzer, LanguageAdapter, PythonAdapter, RadonAnalyzer, PylintAnalyzer, CommitAnalysis | ResearchEngine, ResearchProfile; RG1: ProvenanceClassifier, Pseudonymiser, PackageFilter, ScopeResolver, ItemMatcher, IntroductionDetector, ItemTracker, DisappearanceClassifier, CovariateExtractor; RG10: BundleLoader, prepare\_module, StaticChecker, ExecutionResultMatcher, AddedLineCounter | ResearchEngine: facade for one RG1 unit or one RG10 bundle. ResearchProfile: version checks, profile hash, Pylint subprocess. RG1 and RG10 components: sections 8 and 9 |
| git\_handler | UrlValidator, GitHubClient, LocalRepository, CommitSampler, CommitInfo | HistoryReader, CommitSelector, ResearchCommit | HistoryReader: first-parent history to the cut-off, blobs without checkout, hunks with renames, clone time and HEAD. CommitSelector: windows and SHA subsets. ResearchCommit: in-memory record with raw identities, never persisted |

RG1 runs reuse URL validation (FR-02), the accessibility check (FR-03), the optional PAT (FR-04), cloning with full history (FR-06), clean-up (FR-10) and file-level failure isolation (FR-16) unchanged.

Frozen rules:

- **Adjacent imports only** (NFR-14): api → aggregator → analyzer → git\_handler. The CLI calls only ResearchService; the analyzer reaches the lint cache through an interface that the aggregator implements.
- **Raw identities stay below the aggregator.** They exist only in git\_handler and analyzer memory; the aggregator receives Pseudonymiser output only (Decision 2).
- **Separate files.** tdea.db keeps the four product entities unchanged; research.db holds 21 research entities and lintcache.db the shared lint cache (section 7). The key file sits outside all three.
- **No code execution.** RG10 reads a bundle directory produced by the research harness and never runs its code (Decision 1). The harness imports `prepare_module` from the installed TDEA package.
- **Research-only pipeline:** sampling → run file → TDEA RG1 run; materials → generation → execution → bundle → TDEA RG10 evaluation; both → exports → statistics outside TDEA.

## 3. Final FR-48 to FR-62

All fifteen are Must, verified by Test, and replace the v2.2 text of Module 9. FR-01 to FR-47 keep their v2.2 text, including the scope notes on FR-08, FR-19 and FR-22. The phase (P0–P4) is the delivery slot from section 12.

### FR-48 — Research run control · P1

| Field | Content |
| --- | --- |
| Statement | The system shall provide a command-line entry point, `tdea research`, in the same installation as the web interface, with four commands: `validate` checks a run file without side effects; `run` starts a run, or resumes the incomplete run with the same run identifier; `status` lists runs and their units; `export` writes exports (FR-62). A run file shall define either an RG1 run over repositories × committer-date windows, each window optionally limited to a list of commit SHAs, or an RG10 evaluation of one bundle (FR-58). The system shall validate the run file fully before any clone, print the run identifier first, report progress per unit, and exit with 0 (complete), 1 (invalid input), 2 (complete with exclusions), 3 (refused) or 4 (incomplete: a unit stopped on a clone, network or disk error; running again resumes). Starting a completed run again shall do nothing and exit 0. |
| Inputs | Run file (YAML, schema below); optional PAT from the environment variable `TDEA_GITHUB_TOKEN` or a prompt (`--ask-token`) |
| Outputs | Run identifier = first 12 hex characters of SHA-256 over the canonical run file without store, key\_file, lint\_cache and bundle, the profile hash, TDEA version, key fingerprint and, for RG10, the bundle content hash; console progress; exit code; three-part error messages (NFR-11) |
| Constraints and dependencies | One active analysis at a time, product or research (CON-03); a held lock gives exit 3. A run file containing a token is rejected and the PAT is never persisted (NFR-19). Validation rejects unknown keys, a missing W, a τ other than 0.5, 0.6, 0.7 or 0.8, a window with start ≥ end, overlapping windows in one repository, a cut-off in the future and a URL that fails FR-02. SHAs outside their window or absent from the history are rejected after the clone, before analysis (exit 1). Seeds are recorded only; TDEA uses no randomness. Depends on FR-02–FR-04, FR-06, FR-10, FR-52 |
| Acceptance criteria | RE-01: 2 repositories × 2 windows give 4 units and exit 0; after a kill, `run` again skips the finished unit; a run file without W, with overlapping windows or with a token is rejected before any clone (exit 1); a SHA list limits analysis to those commits; a second run while the lock is held exits 3; starting the completed run again exits 0 without work |

```yaml
kind: rg1                      # RG1 run file
store: research.db             # path; not part of the run identifier
key_file: ~/.tdea/research.key # optional default; not part of the run identifier
lint_cache: ~/.tdea/lintcache.db  # optional default; not part of the run identifier
seeds: {sampling: 20261005}    # recorded in metadata only
w_months: 6                    # required
tau: 0.7                       # one of 0.5, 0.6, 0.7, 0.8; all four are always stored
cutoff: null                   # optional UTC timestamp; default = clone time
repositories:
  - url: https://github.com/owner/name
    head: null                 # optional SHA; pins history for a reproduction run
    windows:                   # committer dates, start inclusive, end exclusive
      - {start: 2025-01-01, end: 2025-07-01}
      - {start: 2025-07-01, end: 2026-01-01, commits: [sha1, sha2]}
```

```yaml
kind: rg10                     # RG10 run file
store: research.db             # path; not part of the run identifier
bundle: bundles/rg10-repilot-01   # path; the bundle content hash identifies the bundle
smell_mapping: {T1: [W0718, W0702], T2: [C0209]}   # default
```

### FR-49 — Research history extraction · P0

| Field | Content |
| --- | --- |
| Statement | For each repository of an RG1 run, the system shall record the clone time (UTC) and the HEAD SHA at clone, use the clone time as the cut-off unless the run file sets one, and traverse the first-parent history of the default branch from HEAD (or the pinned HEAD) to the root. For every commit with a committer date at or before the cut-off it shall record the SHA, first-parent position, parent SHAs, merge flag, author and committer timestamps (UTC), and the changed paths with change type and rename source; names, e-mails and trailers are stored only as identity keys and the rewritten message (FR-54). A unit's selected commits shall be its SHA list when one is given, otherwise every commit in its window. |
| Inputs | Clone (FR-06); cut-off, windows, SHA lists and pinned HEAD from the run file |
| Outputs | Repository record (URL, clone time, HEAD SHA, default branch, cut-off); commit records; selection per unit |
| Constraints and dependencies | Windows apply to committer dates. A resumed run traverses from the recorded HEAD; a fresh clone without it is refused (exit 3, “history changed”). Raw identities stay in memory until FR-54 has run (NFR-27). Merge commits are recorded and processed through their first-parent diff (D-10). Commits dated after the cut-off are excluded and counted. Depends on FR-06; identity fields are filled by FR-54 |
| Acceptance criteria | RE-02: stored commits equal `git log --first-parent` from root to HEAD, in order; the merge commit has 2 parents and merge flag true; timestamps are UTC; stored trailers carry keys, not raw values; clone time and HEAD are recorded; only window commits, or listed SHAs, are selected |

### FR-50 — File versions, hunks and renames · P0

| Field | Content |
| --- | --- |
| Statement | The system shall read any file at any recorded commit from the Git object database without checking out a working tree. For each changed file of a commit that is selected or touches a tracked item's file, it shall compute the changed-line hunks against the first parent, with rename detection, so that a renamed file keeps its identity. |
| Inputs | Commit SHA; path or blob SHA |
| Outputs | File content; file-change records: change type (A, M, D, R), old and new path, old and new blob, rename similarity, lines added and removed, hunks as (old start, old length, new start, new length) |
| Constraints and dependencies | Rename threshold 50%, Git's default, recorded in run metadata (D-11). Git runs with fixed options (Myers diff, -M50%, a fixed rename limit) and ignores system and global configuration; git and GitPython versions are recorded. Binary files get no hunks. Merge commits are diffed against their first parent only. Depends on FR-49 |
| Acceptance criteria | RE-03: hunks equal `git diff -M` line ranges; a rename with edits is one R record with its changed lines; content is byte-identical to `git show`; no checkout occurs |

### FR-51 — Research lint profile · P1

| Field | Content |
| --- | --- |
| Statement | The system shall provide a pinned research lint profile, separate from the product analyzers: (a) Pylint 4.1.1 on Python 3.11, with astroid and radon pinned to exact versions, an explicit empty rcfile, C0103, C0114–C0116, C0301, C0303–C0305, C0411–C0415, E0401, E0611 and R0801 disabled, plugins and extension loading off, JSON output; (b) for RG1, each file linted alone, in an empty temporary directory, under its own file name (RG10 lints inside the variant copy, FR-61); (c) one record per message with symbol, message ID, category, message text, line and enclosing-scope qualified name (dotted classes and functions; module level outside any); (d) a versioned package-code filter excluding test, documentation, example, vendored, generated and migration files; (e) files that fail to lint (syntax or decode error, Pylint crash, time-out) excluded from that commit's introductions and counted. |
| Inputs | File content and name; the profile |
| Outputs | Lint messages (cached, NFR-25); lint status and failure reason; profile hash = SHA-256 of the canonical profile (interpreter major.minor, Pylint, astroid and radon versions, rcfile, disable list, enabled extras) |
| Constraints and dependencies | The product's radon and Pylint analyzers are unchanged (FR-11–FR-16). Pylint runs as sys.executable -I -m pylint, in the virtual environment research runs require, from a TDEA temporary directory with PYTHONPATH cleared; per-file time limit 120 s, recorded. The disable list is frozen as given by the RM protocol; any profile change yields a new profile hash. Depends on NFR-24 |
| Acceptance criteria | RE-04, RE-05: messages equal the Pylint CLI under the same options; disabled IDs never appear; a project pylintrc is ignored; failing files are excluded and counted; scope names are module level, `Cart.total` and `outer.inner`; non-package files produce no messages |

### FR-52 — Research store and run metadata · P1

| Field | Content |
| --- | --- |
| Statement | The system shall persist all research records in a research store, a SQLite file separate from the product store (FR-19), with the entities of section 7. Each run shall record its identifier, kind, TDEA version, interpreter and Pylint versions, profile hash and profile, canonical run file, windows, W, τ, cut-off, clone times and HEAD SHAs, smell mapping, seeds, key fingerprint, rename threshold, astroid, radon, git and GitPython versions, versions of the AI, bot, package-filter and bulk-rule lists, `PREPARE_MODULE_VERSION`, start and end times and status. Results shall be keyed by run, whose identifier derives from the run file, profile and parameters (FR-48); the lint cache, kept in a separate SQLite file (lintcache.db; default \~/.tdea/lintcache.db, set by the run file's lint\_cache key), is the only data shared between runs and stores. |
| Inputs | Records from FR-49 to FR-61 |
| Outputs | research.db and its run metadata |
| Constraints and dependencies | The product store keeps exactly its four entities. Writes are transactional per unit (NFR-25). No raw identities (NFR-27). Depends on FR-48 |
| Acceptance criteria | RE-06: research tables exist only in research.db; tdea.db still holds only the four product tables; the metadata lists every field above; a run with one changed parameter gets a new identifier and recomputes everything except cached lint results |

### FR-53 — Debt-item identity and introduction · P1

| Field | Content |
| --- | --- |
| Statement | The system shall identify a debt item by its key: rule symbol + normalised flagged-line text (trimmed, inner whitespace collapsed) + enclosing-scope name. Between a file's parent version and its version at commit c, occurrences of a key shall be matched first through the diff's unchanged-line mapping, then in line order; occurrences left over after c are new, those left over before c have disappeared. Commit c introduces an item when the item is new at c, its line is on the added side of c's hunks, c is selected, c touches at least one package .py file, and c is not a bot commit. |
| Inputs | Lint messages of both versions (FR-51); hunks (FR-50); selection and provenance (FR-49, FR-54) |
| Outputs | Debt-item records: key, symbol, message ID, category, message, line, scope, normalised text, occurrence index, introducing commit, path and blob, introduction date (committer date) |
| Constraints and dependencies | A file that fails to lint in either version introduces nothing at c. A file added by c has an empty parent version. This exact rule (D-12) replaces the “count thresholds” wording of v2.2. Depends on FR-50, FR-51, FR-54 |
| Acceptance criteria | RE-07, RE-08: a line moved 5 lines keeps its item; of two identical lines in one function, one removed, one item persists and one disappears; one symbol in two scopes gives two items; only warnings on added or modified lines of selected, package-touching, non-bot commits are introduced |

### FR-54 — Commit provenance · P1

| Field | Content |
| --- | --- |
| Statement | Before a commit is stored, the system shall classify it from its raw author, committer and Co-authored-by strings as AI-traced — recording tool, detection method (author, committer or trailer) and all matching pattern IDs — or, if no AI pattern matches, as a bot commit when its author matches the non-AI bot list, otherwise as non-traced. It shall then replace the raw strings with identity keys and rewrite the message (NFR-27). No commit shall be labelled “human”. |
| Inputs | Raw commit strings (FR-49); versioned AI-pattern and bot lists |
| Outputs | Trace status (ai\_traced, non\_traced or bot), tool, method, pattern IDs and list versions; identity keys; rewritten message |
| Constraints and dependencies | Method precedence: author, committer, trailer. AI patterns win over bot patterns. Bot detection uses the author only, because hosting services commit on users' behalf (D-15). Bot commits introduce nothing and are left out of base rates, but tracking passes through them. P2's patterns are re-implemented and cited, never copied (section 5). Depends on FR-49 |
| Acceptance criteria | RE-08, RE-09: bot commits introduce nothing; AI-trailer, AI-committer and AI-author commits are AI-traced with the right tool and method; the dependency-bot commit is a bot commit; the plain commit is non-traced; no label equals “human”; no raw fixture identity appears in research.db |

### FR-55 — Forward tracking and censoring · P2

| Field | Content |
| --- | --- |
| Statement | For each introduced item, the system shall examine the later first-parent commits that touch the item's file, following renames, and find the first commit c1 whose version no longer contains a match for the item (FR-53 rule). Following ends at the first commit dated after the end of W (introduction date + W calendar months) or after the cut-off; an item without c1 by then is censored with reason “window” or “cut-off”, and its censoring date is the earlier of the two. The system shall record the introduction date, c1 SHA and date, time-to-event in days, censoring date and reason, path and blob before and after c1, and the warning's line and text before c1. |
| Inputs | Debt items; history (FR-49); versions and hunks (FR-50); lint (FR-51) |
| Outputs | Tracking fields of each debt item |
| Constraints and dependencies | Committer dates, UTC; time-to-event = c1 date − introduction date, in days to 4 decimals. A negative interval (clock skew) is kept and flagged. A file that fails to lint at a later commit ends the match there (mode f, FR-56). The linear scan is the reference; bisection is optional and allowed only if it matches the linear scan on every validation item. Depends on FR-53 |
| Acceptance criteria | RE-10: item A's c1 is found after a rename with the correct time-to-event; item B is censored at W (“window”); item C at the cut-off (“cut-off”); if bisection exists, it returns the linear-scan c1 for every item |

### FR-56 — Disappearance mode, local fix and resolver · P2

| Field | Content |
| --- | --- |
| Statement | The system shall give each disappearance at c1 one mode, in this order of precedence: (a) bulk/tooling — c1 changes a lint or formatter configuration (a1), changes more than 20 files, each with over 90% of its changed lines formatting-only (a2), or has a formatter or lint commit message (a3); (b) file removed; (c) function deleted — no counterpart scope; (d) rewritten — counterpart similarity below τ; (e) local fix — similarity ≥ τ and c1 touches the warning's line; (f) artifact, including a file that fails to lint at c1 when (a) and (b) do not apply. Modes shall be stored for τ = 0.5, 0.6, 0.7 and 0.8 (default 0.7) with all signals: bulk sub-reasons, counterpart method and similarity, line-touch variants and parse-failure reason. The system shall also record c1's trace status and tool, the same-name and same-e-mail flags between the authors of c and c1, the local-fix share among disappearances per unit and τ, and base-rate counts of later non-bot commits touching the file within W, by provenance, with the AI-traced share. |
| Inputs | c1's versions, hunks, message and configuration changes; the item's scope and line; the four τ values |
| Outputs | Disappearance, item-mode (one per τ), base-rate and unit-summary records |
| Constraints and dependencies | Counterpart, similarity, formatting-only, bulk lists and line touch follow D-1 to D-5 and D-13; module-level items skip (c) and (d) (D-14). Mode and local-fix labels carry unvalidated = true. Flags compare identity keys (Decision 2). Depends on FR-54, FR-55 |
| Acceptance criteria | RE-11, RE-12: one fixture disappearance per mode gets its mode; a bulk commit that also fixes the line is “bulk”; a same-name rewrite at similarity 0.55 that touches the line is “local fix” at τ = 0.5 and “rewritten” at 0.6–0.8; resolver tool and both flags correct; base rate 3 AI-traced and 5 non-traced, share 0.375, commits after W not counted |

### FR-57 — Covariate extraction · P2

| Field | Content |
| --- | --- |
| Statement | For each debt item the system shall compute: file origin; pre-introduction volatility; file size and age; baseline warning density under the research profile; commit size; month of introduction; author (author\_id); repository; and the rewritten commit message. As exploratory fields it shall compute account tenure (days since the author's first recorded commit), the author's prior commits to the file, and the author's commits in the W window after introduction. |
| Inputs | History, versions, lint and identity keys (FR-49 to FR-54) |
| Outputs | Covariate records; exploratory fields marked in the data dictionary |
| Constraints and dependencies | Definitions follow D-6 to D-9. “Author” is the author e-mail key. Baseline density is null for a file added by c. Depends on FR-49 to FR-54 |
| Acceptance criteria | RE-13: for 3 fixture items every covariate equals the hand calculation; exploratory fields are present and marked |

### FR-58 — RG10 bundle ingestion · P3

| Field | Content |
| --- | --- |
| Statement | The system shall ingest an RG10 bundle produced by the research harness (layout in section 9) and validate it before evaluation: bundle.json; condition variants per smell × {clean, placebo, injected}, dose optional; tasks with ID, project, target module, marker, function names, hidden and project test IDs and declared opportunities for every type in the smell mapping; manifest rows (gen\_id, prompt file, output file, task, smell, condition, dose, replicate, run order); outputs; generation metadata (model ID and version, date and time, decoding settings, seed where supported, exact system prompt or wrapper or “none”, prompt hash, token usage, retries, status); and execution records. |
| Inputs | Bundle directory; smell mapping from the run file |
| Outputs | Bundle, variant, task, declared-opportunity, output and execution records; a list of missing outputs |
| Constraints and dependencies | A schema error rejects the bundle with exit 1, naming file, row and field: a missing field, unknown task, duplicate gen\_id, a marker not found exactly once, a declared type absent from the mapping, or a `prepare_module_version` different from TDEA's, or execution records that do not share one environment fingerprint with network “none”. A manifest row without its output file is kept as “missing output” and listed, never dropped. Execution records are checked per output in FR-59. Depends on FR-48 |
| Acceptance criteria | RE-14: FX-RG10 loads completely; a task without declared opportunities is rejected naming task and field; 2 deleted outputs are listed as missing; a different prepare\_module version is rejected |

### FR-59 — Output extraction and insertability · P3

| Field | Content |
| --- | --- |
| Statement | For each output, the system shall build the modified module with `prepare_module`: take the first complete fenced code block tagged python, py or python3; record “none” when there is no such block, “multiple” when more follow, and “unterminated” as an error; insert the block after the task marker, indented like the marker line (D-16), in a temporary copy of the condition's variant; an output with status none or unterminated gets no modified module and is non-insertable (D-17). It shall record the inserted line range and n\_added\_lines, parse the module under Python 3.11, flag new imports and redefinitions, and compute the SHA-256 of the module and, with tree\_sha256, of the executed tree (variant copy, modified module, hidden tests). An output is insertable only if its module parses and its execution record has the same two hashes, Python 3.11.x and import status “ok”. |
| Inputs | Variant, task and output text; the output's execution record |
| Outputs | Extraction status, inserted range, n\_added\_lines, parse result and error, new imports, redefinitions, module and tree SHA-256, import status, insertable flag, evaluability (ok, missing output, missing execution, SHA mismatch, Python mismatch, or inconsistent record: import not attempted for a parsing module, or test results after a failed import); a test-ID mismatch leaves evaluability ok (D-18) |
| Constraints and dependencies | `prepare_module` and tree\_sha256 are public analyzer functions sharing one version constant: prepare\_module is pure (no I/O, clock or randomness) and tree\_sha256 only reads files; text is decoded as UTF-8 with LF line endings before hashing. A module that does not parse is non-insertable and needs no execution record. A parsing module without a valid matching record is unevaluable: listed, left out of rates and test outcomes, and the run ends complete with exclusions (exit 2). The module is never imported (NFR-26). Depends on FR-58 |
| Acceptance criteria | RE-14 to RE-16: missing and wrong-version records make their outputs unevaluable; the five extraction cases give none, inserted, multiple, unterminated and none, with the variant file unchanged; the harness-side call returns the same text and SHA-256; a syntax error is non-insertable; a recorded import error is non-insertable; a tampered module or tree SHA makes the output unevaluable; `import json` and a redefinition are flagged |

### FR-60 — Test-outcome recording · P3

| Field | Content |
| --- | --- |
| Statement | The system shall record, for each insertable output, the per-test outcomes (pass, fail, error, timeout) and durations of the hidden and project tests from its execution record, and a result per suite that passes only if every test passed. Every non-insertable output shall be recorded as failing both suites. The system shall not run tests itself. |
| Inputs | Execution records; insertability (FR-59) |
| Outputs | Test-result records (source harness); suite results per output (source harness or rule) |
| Constraints and dependencies | The hidden- and project-suite test IDs in a record must equal the task's declared IDs; otherwise only that output's test outcomes are unevaluable (suite results null) and the output stays in the FR-61 rates (D-18). The harness records a collection or session error as “error” for every declared test it prevented. Time-outs are recorded as reported; TDEA applies none of its own. Depends on FR-59, NFR-26 |
| Acceptance criteria | RE-17: recorded outcomes equal the fixture execution records; non-insertable outputs fail both suites with source “rule”; a record missing a hidden test leaves the output in the rates with null suite results |

### FR-61 — RG10 smell counts and rates · P3

| Field | Content |
| --- | --- |
| Statement | The system shall run the research profile, with every rule in the smell mapping also enabled, on each modified module inside its variant copy; map messages to smell types through the configurable mapping (default T1 = W0718 + W0702, T2 = C0209); and count only messages on added lines. It shall record per-detection rows (symbol, message ID, line, message, on-added-line flag), counts for all symbols on added lines, and per output and type: the count, the declared opportunities, the target-type flag and the rate = count ÷ declared opportunities. |
| Inputs | Modified modules (FR-59); smell mapping; declared opportunities |
| Outputs | Detection, symbol-count and type-count records |
| Constraints and dependencies | Rates exist for insertable, evaluable outputs only. A type with 0 declared opportunities in a task has no rate for that task, with the reason recorded. Non-insertable and unevaluable outputs are listed with reasons, never dropped. A lint failure leaves counts null with reason “lint failure”. TDEA computes no observed-opportunity denominator. RG10 lint results are not cached, because the variant context matters. Depends on FR-51, FR-59 |
| Acceptance criteria | RE-18: fixture task 1 gives T1 = 2 and T2 = 1, ignores the W0702 already above the marker, and gives rates 1.0 and 1.0; task 2 has no T2 rate; the non-insertable output has no rate and fails its suites; all-symbol counts are stored |

### FR-62 — Record-level research export · P2 (RG1), P3 (RG10)

| Field | Content |
| --- | --- |
| Statement | The system shall export, from the command line, every record of one or more runs of the same kind, complete or complete with exclusions, as CSV, JSON or JSONL: one file per entity of section 7 except the lint cache, plus metadata.json (run metadata, exclusions, key fingerprint, export time, TDEA version, SHA-256 of every record file) and data\_dictionary.csv (file, column, type, unit, description, unvalidated and exploratory flags). RG1 records shall include the c1 SHA, before and after path and blob, the warning line before c1 and the hunks; RG10 records shall include the per-detection rows and counts of FR-61. |
| Inputs | Run identifiers; format; output directory |
| Outputs | Export directory |
| Constraints and dependencies | Record files hold identity keys only (NFR-27) and carry unvalidated = true on mode and local-fix fields. Runs of different kinds or key fingerprints are refused (exit 3). Record files leave out run, clone and completion times, local paths and the export time, which go to metadata.json only. Rows are ordered by primary key; files are UTF-8 without BOM with LF line endings, CSV uses RFC 4180 quoting, and numbers use fixed formatting, so re-exported record files are byte-identical. The product exports (FR-40 to FR-43) are unchanged. Depends on FR-52 |
| Acceptance criteria | RE-19: equal record counts in all three formats; required RG1 and RG10 fields present; a message with commas and quotes stays in one CSV cell; no raw identity anywhere; unvalidated flags present; mixed fingerprints refused; a second export's record files are byte-identical |

### Frozen defaults

These settle the open rules this freeze found in the handoff. The RM side may change any of them until 22 Oct 2026 without reopening the freeze; later changes go through change control (Appendix B).

| ID | Default | Used by |
| --- | --- | --- |
| D-1 | Counterpart: the scope with the same qualified name in c1's version; if none, the most similar scope of the same kind in the file with similarity ≥ 0.8; if none, the scope is deleted. Closes OI-11 | FR-56 (c), (d) |
| D-2 | Similarity: difflib `SequenceMatcher` ratio, autojunk off, over the scope's Python tokens, ignoring NL, NEWLINE, INDENT, DEDENT and COMMENT | FR-56 (c) to (e) |
| D-3 | Formatting-only line: a changed line in a hunk whose removed and added sides have identical token sequences, ignoring NL, NEWLINE, INDENT and DEDENT | FR-56 (a2) |
| D-4 | Bulk lists, versioned: (a1) dedicated lint and formatter config files, plus lint or formatter sections of pyproject.toml, setup.cfg and tox.ini; (a3) a case-insensitive message pattern list | FR-56 (a1), (a3) |
| D-5 | Line touch: exact = the warning's line lies in a removed range of c1's hunks (decides mode e); near = within 3 lines; scope = any changed line in the scope | FR-56 (e) |
| D-6 | File origin: trace status of the first-parent commit that added the file, following renames back | FR-57 |
| D-7 | Volatility: commits touching the file in \[t − 6 months, t) ÷ 6, bots included; file age exported separately | FR-57 |
| D-8 | Baseline density: research-profile messages in the parent version ÷ its SLOC (radon, as in FR-15); null for a new file | FR-57 |
| D-9 | File size: physical lines at c. Commit size: lines added + removed, and files changed, in c | FR-57 |
| D-10 | Merge commits: processed through their first-parent diff and exported with the merge flag; excluding them is an analysis choice | FR-49, FR-53 |
| D-11 | Rename threshold: 50% (Git default) | FR-50 |
| D-12 | Matching within a key: the diff's unchanged-line mapping first, then line order; replaces the handoff's “count thresholds” | FR-53 |
| D-13 | Formatting sweep: more than 20 files, each with over 90% of its changed lines formatting-only | FR-56 (a2) |
| D-14 | Module-level items skip modes (c) and (d) | FR-56 |
| D-15 | Bot detection uses the author only; an AI match wins over a bot match | FR-54 |
| D-16 | Inserted code is indented like the marker line | FR-59 |
| D-17 | Extraction status none or unterminated: no modified module; the output is non-insertable, fails both suites and needs no execution record | FR-59, FR-60 |
| D-18 | A test-ID mismatch in an execution record makes only that output's test outcomes unevaluable; the output stays in the rates | FR-60, FR-61 |

## 4. Final NFR-24 to NFR-27

All four are Must, verified by Test, and replace the v2.2 texts; NFR-26 and NFR-27 are retitled to match Decisions 1 and 2. TDEA's code still runs on Python 3.10 to 3.12 (NFR-22); only research runs require 3.11.

| ID | Title | Statement | Acceptance criteria | Checks |
| --- | --- | --- | --- | --- |
| NFR-24 | Research reproducibility | A research run shall refuse to start (exit 3) unless the interpreter that runs Pylint (sys.executable, in a virtual environment) is Python 3.11.x and reports Pylint 4.1.1 and the pinned astroid and radon versions, and shall record the interpreter, tool, git and TDEA versions, the profile hash and the canonical run file. RG1 runs with the same run file (HEAD and cut-off pinned), TDEA version and key shall produce byte-identical record files; so shall RG10 evaluations of the same bundle. | Runs under Python 3.12 or with another Pylint, astroid or radon version exit 3, naming the expected versions. Three RG1 runs of FX-RG1 into fresh stores, one after deleting lintcache.db, give record files with identical SHA-256 hashes; two evaluations of FX-RG10 do too. | RE-04, RE-20 |
| NFR-25 | Resumable, cached runs | An interrupted run shall resume, when started again with the same run file, without recomputing completed units. Each unit (one repository-window, or one RG10 bundle) shall be committed in one transaction. RG1 lint results shall be cached in lintcache.db by blob SHA, file name and profile hash, and a cache hit shall equal a fresh lint. | After a kill once the first unit has committed, a restart leaves that unit's records and completion time unchanged and lints none of its files again; the killed unit leaves no partial records; record files with the cache on and off are identical. | RE-01, RE-20 |
| NFR-26 | Non-execution of generated code | The system shall never execute, import or evaluate code from an RG10 bundle. It shall handle bundle code only as text, through Python's ast parser, and through Pylint run as `sys.executable -I -m pylint` from a TDEA temporary directory with PYTHONPATH cleared, the explicit empty rcfile, no plugins, no init-hook, extension loading off and a per-module time limit. It shall write only to its temporary directory, the research store, lintcache.db, the export directory, its log and, on first use, the key file. | FX-RG10's hostile outputs (import-time code that writes a sentinel file, connects to a local listener, spawns a subprocess or loops forever) leave no sentinel file, give the listener no connection and finish within the limits; a module nested 10,000 levels deep is recorded as not parsing without crashing the run; a pylintrc with an init-hook inside a variant has no effect. Passes on Linux, macOS and Windows. | RE-16, RE-17 |
| NFR-27 | Pseudonymisation at ingestion | Author and committer names and e-mails, including those in identity trailers and any e-mail address in a commit message, shall be replaced with HMAC-SHA-256 identity keys before any research data is written. The key shall be 256 random bits in a local file with owner-only permissions, never written to the research store, logs or exports. Its fingerprint shall be recorded with every run and export, and exports mixing fingerprints shall be refused. | A search of research.db, the logs and every export for each raw name and e-mail in the fixture history, trailers included, finds none. The same normalised identity gives the same key with the same key file and a different key with another. The key's value appears in no stored file; the key file is mode 0600 on Linux and macOS and inside the user profile on Windows. A two-run export with different fingerprints exits 3. | RE-09, RE-19 |

## 5. Final constraint changes

Four texts change and no Linux exemption is needed. The quoted wording goes into SRS v2.3 as written.

**5.1 Personal data** (section 5.3, replaces the v2.2 text):

> No personal data is transmitted by TDEA. Author names and e-mail addresses that product runs store for display (FR-07) stay on the user's machine. Research runs use names and e-mail addresses only in memory, to classify provenance and compute keyed pseudonyms, and store and export only those pseudonyms (NFR-27). The pseudonymisation key is never written to research data or exports; its only other copy is the researcher's offline backup. Names written in free text or code are not detected, and pseudonymised data is not anonymous, because commit SHAs and repository URLs identify public commits. Any release of research exports outside the study team is decided under the Research Methodology ethics plan, not by TDEA.

**5.2 Licensing** (section 5.3, replaces the v2.2 text):

> Detection patterns and file filters described in prior work whose code carries no licence (study P2 in \[13\]) shall be re-implemented from the published description and cited in the code and documentation. No code, pattern file or filter list from that work shall be copied into, or distributed with, TDEA.

**5.3 Runtime-analysis scope** (section 1.2, out-of-scope item, replaces the v2.2 text):

> Dynamic or runtime analysis of any code, including execution of model-generated code. For RG10, import checks and test runs are performed by the research harness outside TDEA; TDEA only verifies and records their results (FR-58 to FR-60, NFR-26).

**5.4 Linux sandbox exemption: not required.** TDEA executes no generated code, so NFR-21 (cross-platform operation) and CON-06 (pip-only installation) apply to the whole system without exception. OI-08 closes with the text:

> Closed in v2.3: RG10 execution moved to the research harness (Decision 1, Option B); no exemption from NFR-21 or CON-06 is needed.

Three texts follow from these and change with them:

- **Section 4.3, software interfaces:** the Sandbox row is replaced by “Research harness (external) · Files · RG10 bundle directory with execution.jsonl · local file system · supplies the outputs, generation metadata and execution results that TDEA evaluates (FR-58 to FR-60); TDEA never runs their code.” A row “PyYAML · Library · Python API · in-process · reads research run files (FR-48)” is added.
- **Section 4.4, “No other hosts”:** “The system shall not open outbound connections to any host other than GitHub (github.com, api.github.com).” The v2.2 sandbox sentence is deleted.
- **Section 2.6, last assumption:** “The research pipeline outside TDEA supplies the repository lists, windows, any commit subsets and the RG10 bundles, including execution results produced in its own sandbox, and performs all statistical analysis on the exported data.”

## 6. Final glossary additions

The SRS v2.3 glossary adds 25 terms and revises 11; the definitions below are exact. Unchanged from v2.2: c1, Censoring, Declared opportunity, First-parent history, Product run, Refactoring Drop / Event, Resolution, RG1 / RG10, τ and W.

| Term | Definition | Status |
| --- | --- | --- |
| Added lines | The lines of a modified module inserted from an output's code block; only messages on them are counted (FR-61). | New |
| AI-traced commit | A commit whose raw author, committer or Co-authored-by trailer matches the versioned AI-tool pattern list; recorded with the tool, the detection method and the matching pattern IDs (FR-54). | Revised |
| Base rate | For a debt item, the number of later non-bot commits touching its file within W, by provenance, with the AI-traced share (FR-56). | New |
| Bot commit | A commit with no AI match whose author matches the versioned non-AI bot list; it introduces no debt items and is left out of base rates (FR-54). | New |
| Bundle (RG10) | The directory the research harness produces for one RG10 evaluation: bundle.json, variants, tasks and hidden tests, manifest, outputs, generation metadata and execution records (FR-58). | New |
| Counterpart | The scope in c1's version that continues a debt item's enclosing scope: the same qualified name, otherwise the most similar scope of the same kind with similarity ≥ 0.8 (D-1). | New |
| Cut-off | The data cut-off of a research run: the clone time unless the run file sets an earlier one; commits dated after it are ignored (FR-49). | Revised |
| Debt item | One Pylint warning instance under the research profile, identified by its item key and occurrence (FR-53). | Revised |
| Disappearance mode | The label of a debt item's disappearance at c1: bulk/tooling, file removed, function deleted, rewritten, local fix or artifact; stored for τ = 0.5 to 0.8 and unvalidated (FR-56). | New |
| Environment fingerprint | The harness's description, one per bundle, of where outputs were executed: container image digest, Python and pytest versions, time-outs, CPU and memory limits, network setting (section 9). | New |
| Execution record | The research harness's result for one output: module and tree SHA-256, Python version, import status and error, per-test outcomes and versions (section 9). | New |
| Formatting-only line | A changed line in a hunk whose removed and added sides have identical Python token sequences, ignoring line breaks and indentation (D-3). | New |
| Identity key | HMAC-SHA-256 of a normalised name or e-mail address under the pseudonymisation key, as 64 hex characters; the only form in which identities are stored or exported (NFR-27). | New |
| Identity trailer | A commit-message line of the form “\<Word>-by: Name \<e-mail>”, such as Co-authored-by or Signed-off-by. | New |
| Insertable output | An RG10 output whose modified module parses under Python 3.11 in TDEA and imports successfully according to an execution record with the same module and tree SHA-256 (FR-59). | Revised |
| Introduction | The commit c in which a debt item first appears, on a line c added or modified, where c is selected, touches package code and is not a bot commit (FR-53). | Revised |
| Item key | Rule symbol + normalised flagged-line text + enclosing-scope name (FR-53). | New |
| Key fingerprint | The first 16 hex characters of SHA-256 of the pseudonymisation key; recorded with every run and export. | New |
| Local fix | A disappearance at c1 where the counterpart scope has similarity ≥ τ, c1 touches the warning's line and c1 is not a bulk change (FR-56). The label is not yet validated. | Revised |
| Non-traced commit | A commit with no detected AI trace that is not a bot commit. It is not assumed to be human-written; this SRS never labels a commit “human” (FR-54). | Revised |
| Package code | Python files that pass the versioned package-code filter, which excludes test, documentation, example, vendored, generated and migration files (FR-51). | New |
| prepare\_module | The pure, public TDEA function that extracts an output's code block and inserts it after the task marker; the harness and TDEA both call it, so both handle the same module (FR-59). | New |
| Pseudonymisation key | The 256-bit random secret in a local key file under which identity keys are computed; identified in metadata only by its fingerprint (NFR-27). | New |
| Research harness | The research-side tooling outside TDEA that prepares RG10 materials, generates outputs, executes them in its own sandbox and assembles the bundle. | New |
| Research profile | The pinned configuration for research runs: Python 3.11, Pylint 4.1.1 with exact astroid and radon versions, an explicit empty rcfile and a fixed disable list (FR-51). | Revised |
| Research run | An RG1 analysis or RG10 evaluation started with `tdea research run` (Module 9). | Revised |
| Research store | The local SQLite file holding research records, separate from the product store and from the shared lint cache (lintcache.db); it contains identity keys, never raw identities (FR-52). | Revised |
| Resolver | The author of c1, described by c1's trace status and tool and by the same-account flags (FR-56). | New |
| Run file | The YAML file that defines a research run (FR-48). | New |
| Run identifier | The first 12 hex characters of SHA-256 over the canonical run file without store, key\_file, lint\_cache and bundle, the profile hash, TDEA version, key fingerprint and, for RG10, the bundle content hash; the same inputs resume the same run (FR-48). | New |
| Same-account flags | Two flags comparing the author of c with the author of c1: equal author-name keys, and equal author-e-mail keys (FR-56). | New |
| Sandbox | The research harness's isolated, network-less, time-limited environment in which RG10 outputs are imported and tested; it is not part of TDEA. | Revised |
| Selected commit | A commit in a unit's SHA list when one is given, otherwise any commit in its window; only selected commits can introduce debt items (FR-49). | New |
| Smell mapping | The run-file mapping from RG10 smell types to Pylint rules; default T1 = W0718 + W0702, T2 = C0209 (FR-61). | New |
| Unevaluable output | An RG10 output whose module parses but lacks a valid matching execution record; listed with its reason, never dropped, and left out of rates (FR-59). | New |
| Unit | The work item of a research run that is committed in one transaction: one repository and window (RG1), or one bundle (RG10) (NFR-25). | New |

## 7. Final research data model

Research data sits in two SQLite files: research.db holds 21 entities in the run, RG1 and RG10 groups, and lintcache.db holds the 2 lint-cache entities, shared by all runs and stores and never exported. None references the four product entities, which stay unchanged in tdea.db; no foreign key crosses files.

&#91;embedded content: Research data · 21 entities in research.db, 2 in lintcache.db\]

Every RG1 and RG10 record reaches its run through one parent chain; the lint cache stands apart, and tdea.db has no link to any of it.

| Entity | Key | Main attributes | Relationships |
| --- | --- | --- | --- |
| run | run\_id | Kind (rg1, rg10), status, TDEA, Python, Pylint, astroid, radon, git and GitPython versions, profile hash and profile, canonical run file, W, τ, cut-off, seeds, key fingerprint, rename threshold, rule-list versions, prepare\_module version, start and end times | 1–\* repository, unit; 1–0..1 bundle |
| lint\_cache | blob\_sha, file\_name, profile\_hash | In lintcache.db: lint status (ok, failed), failure reason | 1–\* lint\_message; shared by all runs and stores |
| lint\_message | lint\_cache key + ordinal | In lintcache.db: symbol, message ID, category, message, line, scope name | \*–1 lint\_cache |
| repository | repository\_id | run\_id, URL, default branch, clone time, HEAD SHA, cut-off | \*–1 run; 1–\* commit, unit |
| unit | unit\_id | run\_id, repository\_id, window start and end, SHA-list hash, status, completion time, counts (selected commits, introductions, lint failures, commits after cut-off) | \*–1 repository; 1–\* commit (selected), debt\_item, unit\_summary |
| unit\_summary | unit\_id, tau | Disappearances, local fixes, local-fix share | \*–1 unit |
| commit | commit\_id | repository\_id, unit\_id (null unless selected), SHA, first-parent position, parent SHAs, merge flag, author and committer timestamps, four identity keys, rewritten message, trace status, tool, method, pattern IDs, clock-anomaly flag | \*–1 repository; 1–\* file\_change |
| file\_change | change\_id | commit\_id, change type, old and new path, old and new blob, rename similarity, package flag, lines added and removed, hunks | \*–1 commit |
| debt\_item | item\_id | unit\_id, introducing commit\_id, item key, symbol, message ID, category, message, line, scope, normalised text, occurrence, path, blob, introduction date; c1 commit\_id and date, time-to-event, censoring date and reason, path and blob before and after c1, line and text before c1, clock-anomaly flag | \*–1 unit; \*–1 commit (introducing); \*–0..1 commit (c1); 1–0..1 disappearance; 1–1 base\_rate, covariate |
| disappearance | item\_id | Bulk sub-reasons a1–a3, file removed, parse-failure reason, counterpart method and scope, similarity, line touch (exact, near, scope), resolver trace status and tool, same-name and same-e-mail flags | 1–1 debt\_item; 1–4 item\_mode |
| item\_mode | item\_id, tau | Mode (a to f), local-fix flag, unvalidated = true | \*–1 disappearance |
| base\_rate | item\_id | AI-traced count, non-traced count, AI-traced share, window end | 1–1 debt\_item |
| covariate | item\_id | File origin, volatility, file size, file age, baseline density, commit lines and files, month, author\_id; exploratory: account tenure, prior commits to the file, later activity | 1–1 debt\_item |
| bundle | bundle\_id | run\_id, path, schema version, harness version, prepare\_module version, environment fingerprint, smell mapping, content hash | 1–1 run; 1–\* variant, task, output |
| variant | variant\_id | bundle\_id, smell, condition, dose, project, file hashes | \*–1 bundle; 1–\* output |
| task | task\_id | bundle\_id, project, target module, marker, function names, hidden and project test IDs | \*–1 bundle; 1–\* declared\_opportunity, output |
| declared\_opportunity | task\_id, smell\_type | Declared count | \*–1 task |
| output | gen\_id | bundle\_id, task\_id, variant\_id, replicate, run order, prompt and output files, generation metadata, extraction status, inserted range, n\_added\_lines, parse result and error, new imports, redefinitions, module and tree SHA-256, import status, insertable, evaluability, suite results and their source | \*–1 bundle, task, variant; 1–0..1 execution; 1–\* test\_result, detection, symbol\_count, type\_count |
| execution | gen\_id | Module and tree SHA-256, Python version, import status and error, execution time, harness and prepare\_module versions | 1–1 output |
| test\_result | gen\_id, suite, test\_id | Outcome (pass, fail, error, timeout), duration, source | \*–1 output |
| detection | detection\_id | gen\_id, symbol, message ID, line, message, on-added-line flag | \*–1 output |
| symbol\_count | gen\_id, symbol | Count on added lines | \*–1 output |
| type\_count | gen\_id, smell\_type | Count, declared opportunities, target flag, rate, exclusion reason | \*–1 output |

## 8. Final RG1 pipeline

RG1 runs in 15 steps: one outside TDEA before the run, 13 inside it, one outside after the export. Steps 4 to 6 run once per repository; steps 7 to 13 run per unit. The pilot measured 4 to 11 minutes per repository-window.

1. **Outside — sampling.** The RM side picks repositories, windows, W and, where the protocol requires, the non-traced commit subset, and writes the run file.
2. **TDEA — validate and lock.** ResearchCli passes the run file to ResearchService, which validates it (FR-48), checks Python 3.11 and the pinned Pylint, astroid and radon versions (NFR-24), takes the CON-03 lock and computes the run identifier; an incomplete run with that identifier is resumed.
3. **TDEA — plan units.** ResearchJob expands repositories × windows into units and skips completed ones (NFR-25).
4. **TDEA — acquire.** URL and accessibility checks (FR-02, FR-03, optional PAT FR-04), full clone (FR-06); clone time and HEAD recorded, or the pinned HEAD verified (FR-49).
5. **TDEA — read history.** HistoryReader reads the first-parent history from the root to HEAD, up to the cut-off, with changed paths and renames (FR-49, FR-50); CommitSelector marks each unit's selected commits.
6. **TDEA — classify and pseudonymise.** ProvenanceClassifier labels each commit from its raw strings; Pseudonymiser replaces them with identity keys and rewrites the message, before any write (FR-54, NFR-27).
7. **TDEA — versions and hunks.** For each selected commit touching package code (PackageFilter), the parent and new versions of its changed .py files and their hunks are read (FR-50).
8. **TDEA — lint.** ResearchProfile lints each version alone, through LintCache; failing files are excluded and counted (FR-51, NFR-25).
9. **TDEA — items and introductions.** ScopeResolver names scopes, ItemMatcher matches item keys across each commit, and IntroductionDetector records introduced items (FR-53).
10. **TDEA — track.** ItemTracker follows each item through later commits touching its file, across renames, to c1 or to censoring at W or the cut-off (FR-55).
11. **TDEA — classify disappearances.** DisappearanceClassifier assigns modes for τ = 0.5 to 0.8 with all signals, resolver status, same-account flags and the local-fix share, and counts base rates (FR-56).
12. **TDEA — covariates.** CovariateExtractor computes the covariates and exploratory fields (FR-57).
13. **TDEA — commit the unit.** ResearchStore writes the unit in one transaction (NFR-25); after a repository's last unit its clone is deleted (FR-10).
14. **TDEA — export.** `tdea research export` makes ResearchExporter write the record files, metadata.json and data\_dictionary.csv (FR-62).
15. **Outside — statistics.** Competing-risks models, GEE, Cox or Fine–Gray, TOST, κ labelling and figures run on the export.

## 9. Final RG10 pipeline

The research harness owns everything that runs model code; TDEA owns everything that scores it. The two meet at two points only: the harness calls TDEA's `prepare_module`, and TDEA reads the harness's bundle. The pilot measured 2.2 seconds of evaluation per output.

&#91;embedded content: RG10 pipeline · harness steps 1–5, TDEA steps 6–13\]

Only step 4 runs model code, and it sits outside TDEA; the bundle and `prepare_module` are the only things that cross.

**In the research harness (outside TDEA)**

1. **Materials.** Variants per smell × {clean, placebo, injected}, dose optional; tasks with marker, hidden tests and declared opportunities.
2. **Generation.** The manifest is run against the model; outputs and generation metadata (C9) are written.
3. **Preparation.** TDEA's `prepare_module` builds each modified module, and TDEA's tree\_sha256 hashes the tree about to be executed; both hashes are recorded.
4. **Execution in the sandbox.** Python 3.11, no network, time-outs and resource limits: each parsing module is imported in its variant copy, and if the import succeeds the declared hidden and project tests run; a collection error counts as “error” for each test it prevented.
5. **Bundle.** The directory below is assembled, with one execution record per parsing output and one environment fingerprint for the whole bundle.

**In TDEA**

6. **Validate** the bundle: schema, markers, smell mapping, prepare\_module version, one environment fingerprint; list missing outputs (FR-58).
7. **Rebuild** each module with `prepare_module`; record extraction status, inserted range and n\_added\_lines (FR-59).
8. **Check statically:** parse under Python 3.11, flag new imports and redefinitions, compute the SHA-256 (FR-59).
9. **Match execution records** on module and tree SHA-256 and Python 3.11; mark each output insertable, non-insertable or unevaluable, and check its test IDs (FR-59, FR-60).
10. **Record test outcomes;** non-insertable outputs fail both suites (FR-60).
11. **Lint and count:** research profile plus mapped rules, inside the variant copy; added-line messages only; rates per declared opportunity (FR-61).
12. **Commit** the bundle as one unit (NFR-25); unevaluable outputs are listed as exclusions and the run exits 2.
13. **Export** the records (FR-62).

**Outside TDEA, after the export:** exact or Firth tests and condition summaries.

Bundle layout, frozen as the harness–TDEA interface:

```text
<bundle>/
  bundle.json        schema_version, bundle_id, harness_version, prepare_module_version,
                     env_fingerprint, created_at
  variants/<smell>/<condition>[-<dose>]/   project tree of each variant
  tests/<task_id>/   hidden test files of each task
  tasks.jsonl        task_id, project, target_module, marker, function_names,
                     hidden_tests, project_tests, declared_opportunities
  manifest.jsonl     gen_id, prompt_file, output_file, task_id, smell, condition, dose, replicate, run_order
  outputs/           raw model outputs, UTF-8 text
  generation.jsonl   gen_id + C9 generation metadata
  execution.jsonl    gen_id + execution record (table below)
```

| Execution-record field | Type | Rule |
| --- | --- | --- |
| gen\_id | string | Matches one manifest row |
| module\_sha256 | 64 hex characters | SHA-256 of `prepare_module`'s text as UTF-8 with LF line endings; must equal TDEA's |
| tree\_sha256 | 64 hex characters | Computed before execution by TDEA's public tree\_sha256 (versioned with prepare\_module): SHA-256 over sorted UTF-8 lines “path TAB file SHA-256”, with POSIX paths relative to the variant root, the modified module as UTF-8 with LF endings and the task's hidden tests under .hidden\_tests/\<task\_id>/; must equal TDEA's |
| python\_version | string | Must start with “3.11.” |
| prepare\_module\_version | string | Must equal TDEA's |
| import\_status | ok, error or not\_attempted | not\_attempted only for a module that does not parse |
| import\_error | string or null | Exception type and message |
| tests | list of {suite, test\_id, outcome, duration\_s} | Present when import\_status is ok; suite is hidden or project; outcome is pass, fail, error or timeout; the IDs must equal the task's declared hidden and project tests, otherwise only the test outcomes are unevaluable |
| env\_fingerprint | object | Must equal bundle.json's: image digest, Python and pytest versions, import and test time-outs, CPU and memory limits, network “none” |
| executed\_at | UTC timestamp | Recorded |
| harness\_version, tdea\_version | string | Recorded |

A missing or rejected record makes only that output unevaluable. Re-running the harness for those outputs and re-evaluating the bundle costs seconds per output.

## 10. Backend test specification RE-01 to RE-20

Twenty backend checks verify every new requirement; none uses a browser. They run under pytest on Python 3.11 with Pylint 4.1.1. IDs and count match workbook v1.1; RE-05 and RE-18 keep their content and the other 18 change (Appendix A).

Fixtures:

- **FX-RG1** — a Git repository built by a deterministic script (fixed identities and dates) and also pushed to a public team repository for the command-line checks. It has a merge commit, commits at +05:30, Co-authored-by trailers (one from an AI tool), AI-tool committer and author commits, a dependency-bot commit, a rename with edits, tests/, docs/, examples/, vendor/ and migrations/ folders, a generated file, one disappearance per mode, a commit with a Signed-off-by trailer and an e-mail in its body.
- **FX-PAIRS** — hand-built before/after commit pairs for matching and introduction.
- **FX-RG10** — a bundle with 2 smells × {clean, placebo, injected}, 2 tasks, manifest, generation metadata, execution records and crafted outputs (extraction, insertability, counting, hostile and tampered cases), plus one variant holding a pylintrc with an init-hook.
- **smell\_profile.py, scopes.py** — single files for the profile and scope checks. **FX-S, FX-ERR** — existing product fixtures, reused unchanged.

### RG1 and run-control checks

| ID | Purpose | Fixture | Procedure | Expected result | Verifies |
| --- | --- | --- | --- | --- | --- |
| RE-01 | Commands, run-file validation, exit codes, units and resume | FX-RG1 and FX-S, 2 windows each, W = 6, τ = 0.7 | 1) `validate`, then `run`. 2) Kill after the first unit commits; `run` again. 3) Run files without W, with overlapping windows, with a token. 4) A window with a SHA list. 5) Start a run while another holds the lock. 6) Start the completed run again. 7) Make one clone fail mid-run (simulated network error), then run again | 4 units, exit 0; the restart skips the finished unit, leaving its records and completion time unchanged and re-linting nothing; step 3 exits 1 before any clone with three-part errors; step 4 analyses only the listed SHAs; step 5 exits 3; step 6 exits 0 without work; step 7 exits 4 and the next run resumes | FR-48, NFR-25 |
| RE-02 | First-parent history, metadata, cut-off and selection | FX-RG1 | 1) Run. 2) Compare stored commits with `git log --first-parent --format="%H %P %aI %cI"`. 3) Read the trailer commit's message. 4) Read clone time, HEAD and selection. 5) Re-run with pinned HEAD and an earlier cut-off | Same SHAs and order, root to HEAD; merge commit has 2 parents and merge flag true; timestamps in UTC; trailers hold keys; clone time and HEAD recorded; only window commits selected; in step 5, commits after the cut-off are ignored and counted | FR-49 |
| RE-03 | File versions, hunks and renames | FX-RG1: util.py lines 10–14 edited, then renamed to helpers.py with 2 lines changed | 1) Read the edit commit's hunks. 2) Read the rename record. 3) Compare helpers.py with `git show`. 4) Watch the working tree | Hunks equal `git diff -M` ranges; one R record with its 2 changed lines; content byte-identical; no checkout; threshold 50% in metadata | FR-50 |
| RE-04 | Pinned profile and its enforcement | smell\_profile.py (C0103, C0301 and W0611 triggers); FX-ERR; a repository pylintrc that enables C0103 | 1) Run under Python 3.12. 2) Run with another Pylint, astroid or radon version. 3) Run under 3.11 and 4.1.1. 4) Compare with `pylint --rcfile=<empty> --disable=<list> --output-format=json` per file | Steps 1 and 2 exit 3 naming the expected versions; messages equal the CLI; C0103 and C0301 never appear despite the pylintrc; W0611 does; FX-ERR's failing files are excluded and counted | FR-51, NFR-24 |
| RE-05 | Scope names and package filter | scopes.py; FX-RG1 | 1) Lint scopes.py. 2) Run FX-RG1 | Scopes are module level, `Cart.total` and `outer.inner`; excluded folders and the generated file produce no messages | FR-51 |
| RE-06 | Separate store and complete metadata | FX-RG1 | 1) Run. 2) `.schema` on research.db and tdea.db. 3) Read the run metadata. 4) Re-run with W = 9 | Research tables only in research.db and lint-cache tables only in lintcache.db; tdea.db still has the four product tables; every FR-52 metadata field present; W = 9 gives a new run identifier and recomputed results, with lint-cache hits | FR-52 |
| RE-07 | Item identity and matching | FX-PAIRS: (a) line moved 5 lines; (b) two identical lines in one function, one removed; (c) one symbol in two functions; (d) a flagged line changed only in whitespace | Run matching on each pair | (a) same item; (b) one item persists, one disappears; (c) two items; (d) same item | FR-53 |
| RE-08 | Introduction rule | FX-PAIRS and FX-RG1: warnings on added, modified and untouched lines; a commit outside the window; a tests-only commit; a bot commit adding a warning; a merge commit | Run introduction detection; read introductions per commit | Only added and modified lines introduce; the outside-window, tests-only and bot commits introduce nothing; the merge commit's introductions carry the merge flag | FR-53, FR-54 |
| RE-09 | Provenance and pseudonymisation at ingestion | Synthetic commits: AI co-author trailer; AI-tool committer; AI-tool author; dependency-bot author; AI agent with a \[bot\] author; plain commit; Signed-off-by trailer plus an e-mail in the body | 1) Classify. 2) Read status, tool and method. 3) Search labels for “human”. 4) Dump research.db and the logs; search for every raw name and e-mail | First three AI-traced with the right tool and method; dependency bot is a bot commit; the AI \[bot\] author is AI-traced; plain commit non-traced; no “human”; no raw name or e-mail in the dump or logs; trailer and body e-mail replaced by keys | FR-54, NFR-27 |
| RE-10 | Tracking, censoring and time-to-event | FX-RG1: item A disappears after a rename; B persists past W; C persists to the cut-off before W ends; D's c1 is dated before its introduction | 1) Run with W = 6. 2) Read c1, dates and time-to-event. 3) If bisection exists, re-run in linear-scan mode | A: c1 after the rename, correct time-to-event; B censored “window”; C censored “cut-off”; D kept with a negative interval and the clock-anomaly flag; bisection equals the linear scan | FR-55 |
| RE-11 | Disappearance modes and τ variants | FX-RG1: formatter commit over 25 files; file removed; function deleted; same-name rewrite at similarity 0.55 touching the line; local fix at 0.9; parse failure; bulk commit that also fixes the line; module-level item fixed in place | Read the mode at τ = 0.5 to 0.8 and the signals | Each case gets its mode; bulk-and-fix is “bulk”; the 0.55 rewrite is “local fix” at τ = 0.5 and “rewritten” at 0.6–0.8; the module-level item is “local fix”; signals stored; unvalidated = true; local-fix share per unit and τ | FR-56 |
| RE-12 | Resolver, same-account flags and base rate | Synthetic history: item by developer A, resolved by an AI-traced commit from A's account; later commits on the file within W: 3 AI-traced (c1 included), 5 non-traced, 1 bot; 2 after W | Read resolver fields and base-rate counts | Resolver AI-traced with the right tool; both flags true; base rate 3 and 5, share 0.375; the bot commit and the 2 after W not counted | FR-56 |
| RE-13 | Covariates | FX-RG1, 3 items | Hand-compute with D-6 to D-9; compare | Every covariate matches; month, author\_id, repository and message filled; exploratory fields present and marked | FR-57 |

### RG10, export and reproducibility checks

| ID | Purpose | Fixture | Procedure | Expected result | Verifies |
| --- | --- | --- | --- | --- | --- |
| RE-14 | Bundle and execution-record validation | FX-RG10 and damaged copies: a task without declared opportunities; 2 output files deleted; bundle.json with another prepare\_module version; one record with python\_version 3.12.4; one parsing output without a record; records with two environment fingerprints | Ingest FX-RG10, then each copy separately | FX-RG10 loads fully; the missing field exits 1 naming task and field; the 2 outputs are listed as missing; the version mismatch and the mixed fingerprints exit 1; the 3.12 record and the missing record make those outputs unevaluable and the run exits 2 | FR-58, FR-59 |
| RE-15 | Code extraction and prepare\_module parity | Outputs: no code block; one python block; a py block then a python3 block; an unterminated block; only a js block; a marker inside a class body | 1) Evaluate. 2) Read status and inserted range. 3) Check the variant file. 4) Call `prepare_module` as the harness does; compare text and SHA-256 | none, inserted, multiple (first used), unterminated, none; the class-body insertion is indented like the marker; the variant file is unchanged; text and SHA-256 identical | FR-59 |
| RE-16 | Insertability from execution records | Outputs: syntax error (no record); import of a missing module (record: error); new `import json` (record: ok); redefinition of an existing function (ok); clean code (ok); clean code with a tampered module\_sha256; clean code with a tampered tree\_sha256 | Evaluate; read insertable, new-import, redefinition and evaluability fields | Syntax and import errors non-insertable; the other three insertable; `import json` flagged; redefinition flagged; both tampered outputs unevaluable (SHA mismatch), listed, run exits 2; TDEA imports nothing | FR-59, NFR-26 |
| RE-17 | Non-execution and test-outcome recording | Hostile outputs whose import-time code writes a sentinel, connects to a local listener, spawns a subprocess or loops forever; a module nested 10,000 levels deep; the variant with an init-hook pylintrc; outputs with recorded pass, fail, error and timeout; a record missing one hidden test | 1) Evaluate on Linux, macOS and Windows. 2) Check sentinels and the listener. 3) Read outcomes and suite results | No sentinel, no connection, evaluation within limits; the nested module recorded as not parsing, run intact; the init-hook has no effect; outcomes equal the records; non-insertable outputs fail both suites with source “rule”; the incomplete record leaves its output in the rates with null suite results | FR-60, NFR-26 |
| RE-18 | Counts on added lines and rates | Task 1 (2 declared T1, 1 declared T2): output adds a bare `except:` (W0702), an `except Exception` (W0718) and a `.format()` call (C0209), with a W0702 already above the marker. Task 2: 0 declared T2. One non-insertable output | 1) Evaluate. 2) Read detections, counts and rates. 3) Compute by hand | T1 = 2, T2 = 1; the existing W0702 not counted; rates 1.0 and 1.0; task 2 has no T2 rate; the non-insertable output has no rate and fails its suites; all-symbol counts stored | FR-61 |
| RE-19 | Export content, privacy and refusal | Runs of FX-RG1 and FX-RG10; a second FX-RG1 run made with another key file; a commit message with commas, quotes and a newline | 1) Export each run as CSV, JSON and JSONL. 2) Count records. 3) Search all exports for raw names and e-mails. 4) Load the CSV with pandas. 5) Export both FX-RG1 runs together. 6) Export again; compare hashes | Equal counts in all formats, plus metadata.json and data\_dictionary.csv; RG1 and RG10 fields of FR-62 present; no raw identity; the message stays in one cell; unvalidated and exploratory flags present; step 5 exits 3; step 6: record files byte-identical | FR-62, NFR-27 |
| RE-20 | Byte-identical results, with and without cache | FX-RG1 run file with pinned HEAD and cut-off, same key; FX-RG10 | 1) Run into a fresh store. 2) Delete lintcache.db; run into a second store. 3) Run into a third store with a warm cache. 4) Export each; hash. 5) Evaluate FX-RG10 twice; hash | All RG1 record files have identical SHA-256 hashes; the warm run reports cache hits; both RG10 exports are identical | NFR-24, NFR-25 |

Coverage: each of FR-48 to FR-62 and NFR-24 to NFR-27 is verified by at least one check, as the last column shows.

## 11. Existing Selenium confirmation

All 145 existing test cases, TC-001 to TC-145, remain unchanged. The 63 Selenium browser cases and the 82 backend, API and manual cases keep their IDs, steps, data and expected results from workbook v1.1.

| Sheet | Cases | Changed by this freeze |
| --- | --- | --- |
| INPUT VALIDATION | 16 | 0 |
| REPO ACQUISITION | 17 | 0 |
| STATIC ANALYSIS | 21 | 0 |
| DATA PERSISTENCE | 13 | 0 |
| DEBT SCORING | 18 | 0 |
| DASHBOARD | 16 | 0 |
| REPORT EXPORT | 11 | 0 |
| RESEARCH COMPARISON | 10 | 0 |
| NON-FUNCTIONAL | 23 | 0 |
| **Total** | **145** | **0** |

Why none changes:

- No screen, route or UI flow is added or changed; the dashboard layer is untouched and no optional UI is adopted.
- FR-01 to FR-47 keep their v2.2 text, and the product store keeps its four entities, so TC-055 to TC-057 still hold.
- Product history extraction is untouched. Research runs read history through the new HistoryReader, so TC-020 and TC-022 keep their `git log` oracles and FX-S counts.
- Option B removes the platform notes the gap analysis foresaw. TC-143 needs none, because the research engine has no platform-specific code; TC-144 needs none, because the RE checks are a separate suite pinned to Python 3.11.

The 20 RE checks are backend checks on their own sheet, not Selenium cases; the workbook total stays 165.

## 12. Implementation phases

Thirty-three working days remain between 5 Oct and 20 Nov, after the Tamil Nadu holidays on 19 and 20 Oct (check the SRM calendar). The research engine needs 31.5 to 51 developer-days. With one developer at the low estimate it finishes on 19 Nov with 1.5 days to spare; the high estimate does not fit, so the acceleration option below is decided at G0.

&#91;embedded content: Implementation timeline · 5 Oct to 20 Nov 2026, gates G0 to G8\]

With one developer the whole engine sequence is the critical path; a slip anywhere on it moves the RG1 re-pilot and the RM analysis.

**Critical path:** P0 (FR-49, FR-50) → P1 (FR-51, FR-54, FR-52, FR-53, FR-48) → P2 (FR-55, FR-56, FR-57, NFR-25, FR-62) → RG1 re-pilot runs → RG1 analysis. RG10 follows on the same developer: P3 (FR-58 to FR-62) → RG10 analysis. `prepare_module` goes to the harness early, at G1.

| Work package | Phase | Dev-days (low–high) | Depends on |
| --- | --- | --- | --- |
| FR-49 history extraction (HistoryReader, CommitSelector) | P0 | 1.5–2.5 | Freeze |
| FR-50 blobs, hunks, renames | P0 | 1.5–2.5 | FR-49 |
| Fixture generator: FX-RG1, FX-PAIRS, single files | P0–P1 | 2–3 | Freeze |
| Pylint 4.1.1 check on Python 3.10 to 3.12 | P0 | 0.5 | — |
| FR-51 profile, ScopeResolver, PackageFilter | P1 | 1.5–2.5 | FR-50 |
| FR-54 and NFR-27: classifier, Pseudonymiser, KeyStore | P1 | 2–2.5 | FR-49 |
| FR-52 research store, metadata, LintCache | P1 | 2–2.5 | FR-51 |
| FR-53 item keys, matching, introductions | P1 | 2–4 | FR-51, FR-54 |
| FR-48 CLI, run file, ResearchService, ResearchJob, lock | P1 | 2–3 | FR-52 |
| `prepare_module` and bundle schema, published to the harness | P1 | 0.5–1 | Freeze |
| FR-55 tracking and censoring (linear scan) | P2 | 1.5–2.5 | FR-53 |
| FR-56 modes, τ variants, resolver, base rate | P2 | 3–5 | FR-55; defaults confirmed 22 Oct |
| FR-57 covariates | P2 | 1.5–2.5 | FR-53 |
| NFR-25 resume and one transaction per unit | P2 | 1–2 | FR-48 |
| FR-62 RG1 export and data dictionary | P2 | 1.5–2.5 | FR-56, FR-57 |
| FR-58 bundle and execution-record validation, FX-RG10 | P3 | 1.5–2.5 | `prepare_module` |
| FR-59 static checks and SHA matching | P3 | 1–1.5 | FR-58 |
| FR-60 test-outcome recording | P3 | 0.5–1 | FR-59 |
| FR-61 counts and rates | P3 | 1.5–2.5 | FR-59 |
| FR-62 RG10 export | P3 | 0.5–1 | FR-61 |
| RE-20 and cross-platform runs of the RE suite | P4 | 1–2 | All of the above |
| SRS v2.3, workbook v1.2, class diagram v1.2, research sequence diagrams, README section | P1, P4 | 1.5–2 | Freeze |
| **Total, research engine** |  | **31.5–51** |  |

Low figures assume the RM pilot scripts port cleanly; high figures assume new code. Each figure includes the package's RE checks.

Gates:

1. **G0 — Oct 9, 2026, S3 Review.** Freeze signed; the history and hunk parts of RE-02 and RE-03 pass with identity keys stubbed; Pylint, astroid and radon pins checked on Python 3.10 to 3.12; the acceleration option and the US12–US15 owner decided.
2. **G1 — Oct 16, 2026.** `prepare_module` and the bundle schema published to the harness.
3. **G2 — Oct 22, 2026, S5 Planning.** RM confirms or changes D-1 to D-18 and the profile, including E0402; afterwards they change only through change control.
4. **G3 — Oct 28, 2026.** P1 done: RE-02 to RE-09 pass and one unit runs from the command line through introductions.
5. **G4 — Nov 6, 2026.** The harness delivers the RG10 re-pilot bundle.
6. **G5 — Nov 9, 2026.** P2 done: RG1 engine complete; RE-01, RE-10 to RE-13 and the RG1 part of RE-19 pass; RG1 re-pilot runs start.
7. **G6 — Nov 11, 2026, S6 Review.** RG1 re-pilot export delivered to the RM side.
8. **G7 — Nov 17, 2026.** P3 done: RG10 bundle evaluated and exported; RE-14 to RE-18 pass.
9. **G8 — Nov 20, 2026, S7 Review.** Definition of Done met (section 13).

If a gate slips, apply these in order:

1. **Acceleration option.** Diya takes the fixture generator, FR-48 and NFR-25 (5 to 8 dev-days), which brings G3, G5 and G7 about a week earlier. It depends on her Track A load and is decided at G0.
2. **RG10 later.** RG10 evaluation finishes by 19 Nov; the RG10 analysis window shrinks to one day.
3. **FCN-01, pre-drafted.** FR-57's exploratory fields become Should, and RE-13 checks them only when present.

Bisection stays unbuilt in every case; it is not in the estimates.

Never descoped: τ variants, censoring, unvalidated flags, pseudonymisation, run metadata, resume and the non-execution checks.

Assumptions behind the plan:

- The baseline assumes Shubham works on the engine full-time from 5 Oct. Coursework hours come straight off the 1.5 days of slack, which is why the acceleration option matters.
- US12 to US15, planned under Shubham's ownership in S4, move to Diya or slip; decided at G0.
- Track A keeps its sprint plan: US09 and US11 in S3, US12 to US15 in S4, US16 to US18 in S5, US19 and US20 (FR-44 to FR-47) in S6, US21 to US24 in S7.
- The harness (generation and execution) is RM work outside the ASE backlog and is not in these figures; Option B adds 2 to 3 days to it.

## 13. Definition of Done

The evaluator is complete when both lists are ticked. Each item has evidence a reviewer can open.

**Advanced Software Engineering lab**

- [ ] FR-01 to FR-47 implemented as in SRS v2.3 (unchanged from v2.2).
- [ ] All 145 test cases executed and recorded in workbook v1.2; every Must case passes; any Should failure carries a defect ID.
- [ ] FR-48 to FR-62 implemented; RE-01 to RE-20 pass under pytest on Python 3.11 with Pylint 4.1.1.
- [ ] NFR-01 to NFR-23 met by their acceptance criteria; NFR-24 to NFR-27 met through their RE checks.
- [ ] Statement coverage ≥ 70% for git\_handler, analyzer and aggregator, research modules included (NFR-13); every file scores ≥ 8.0 in pylint (NFR-12); public docstrings complete (NFR-15).
- [ ] Import-graph check finds no non-adjacent imports, research modules included (NFR-14).
- [ ] Product suite and RE suite pass on Linux, macOS and Windows (NFR-21, TC-143).
- [ ] A clean pip-only install runs a product analysis and a research run from the README within 10 minutes (CON-06, NFR-09).
- [ ] SRS v2.3, workbook v1.2, class diagram v1.2 and the research sequence diagrams issued and consistent with this freeze; README, user guide and architecture document updated (US23).
- [ ] Final demo (US24): a product analysis in the browser, then a research run and export of FX-RG1 from the command line.
- [ ] No open defect against a Must requirement.

**Research Methodology lab (evaluator side)**

- [ ] Every handoff capability A1–A10, B1–B11 and C1–C9 traces to an FR and an RE check in SRS v2.3 and workbook v1.2; conditional B12, B13, C10 and E1 recorded as not adopted (OI-09).
- [ ] Frozen defaults D-1 to D-18 confirmed or changed by the RM side by 22 Oct; the values used appear in run metadata.
- [ ] RG1 re-pilot run on the RM sample completes with exit 0 and is exported with metadata; the export reports the AI-traced introduction count. Reaching about 100 events is the sample's job, not the engine's.
- [ ] RG10 re-pilot bundle evaluated and exported; every unevaluable output fixed by re-running the harness or listed with its reason.
- [ ] Reproducibility evidence archived: run files, metadata.json, export hashes and the RE-20 result.
- [ ] Privacy evidence archived: the NFR-27 search results; key file backed up offline; release decision recorded under the ethics plan.
- [ ] Every export carries the unvalidated flag on mode and local-fix fields and ships with its data dictionary.
- [ ] P2 re-implementation cited in code and documentation; a review finds no P2 code in the repository.
- [ ] The RG10 protocol's procedure says the research harness executes the outputs (Option B).

Outside the evaluator's Definition of Done, as RM work on the exports: statistics, power, κ labelling, sensitivity analyses, figures, RG10 materials and generation.

## 14. Open risks

Nine risks remain after the two decisions; schedule capacity (R1) is the largest. The sandbox risks (OI-08, isolation, cross-platform limits) and the raw-identity storage risk are gone.

| ID | Risk | Likelihood | Impact | Mitigation |
| --- | --- | --- | --- | --- |
| R1 | Capacity: the engine needs 31.5–51 dev-days against 33 working days (Tamil Nadu holidays on 19–20 Oct) on one developer, with US12–US15 and coursework competing | High | The RG1 re-pilot starts no earlier than 9 Nov and RG10 is exported on 17 Nov, so analysis time is short | Gates G3 and G5, the acceleration option and the US12–US15 owner decided at G0; FCN-01 pre-drafted |
| R2 | RM changes a frozen default or the profile after 22 Oct. The profile as given is expected to report E0402 on relative imports under lone-file linting | Medium | FR-56 and FR-57 rework; every unit re-run | RM decides E0402 and D-1 to D-18 at G2; defaults are parameters or versioned lists; later changes go through change control |
| R3 | Mode and local-fix labels stay unvalidated (pilot precision 0.57) | Medium | RG1 claims about local fixes may not hold | Unvalidated flag, four τ values and all signals exported; validation is RM work |
| R4 | The harness misses 6 Nov, or produces records under the wrong Python or from mixed environments | Medium | RG10 evaluation and analysis slip past 17 Nov | `prepare_module` and schema by 16 Oct; FX-RG10 records serve as the harness's reference; `validate` rejects bad records early |
| R5 | Re-identification: SHAs, URLs, message free text and code excerpts lead back to people | Certain (residual) | Privacy harm if exports are published openly | Release decided under the ethics plan; TDEA cannot remove it |
| R6 | Pylint 4.1.1 with its pinned astroid fails on Python 3.10 or 3.12, breaking the shared product pin | Low | NFR-22 at risk for product runs | Checked at G0; fallback is a separate product pin, research stays on 3.11 |
| R7 | Re-pilot compute: 4–11 min per repository-window, so 60 units take 4–11 hours | Medium | G6 slips | Resume, lint cache and overnight runs from 9 Nov |
| R8 | A force-push or deleted repository blocks resume or reproduction | Low | That unit cannot resume (exit 3) | HEAD and cut-off recorded; clones archived with `git bundle` outside TDEA under raw-data rules |
| R9 | Key loss breaks linkage across runs; key exposure allows dictionary attacks on known names | Low | High for privacy and linkage | Offline backup, owner-only permissions, fingerprint in every metadata file |

## Appendix A — Changes against SRS v2.2 and workbook v1.1

SRS v2.3 and workbook v1.2 carry these changes; anything not listed stays as in v2.2 and v1.1. Requirement IDs, the 145 test cases and the four product entities do not change.

| Item | In SRS v2.2 or workbook v1.1 | After the freeze |
| --- | --- | --- |
| 1.2 out of scope, runtime analysis | RG10 import checks and test runs in scope | Fully excluded; the harness executes (5.3) |
| 1.3 glossary | 44 entries | 25 added, 11 revised: 69 entries (section 6) |
| 2.4 and 4.3, analysis tools | radon ≥ 6.0; pylint pinned at 4.1.1 | astroid and radon also pinned to exact versions (radon within ≥ 6.0); research runs use a virtual environment |
| 2.6 last assumption | Research pipeline supplies bundles | Adds execution results from its own sandbox |
| 3 conventions, Sprint row | Module 9 sprints provisional (OI-10) | Module 9 phases and gates follow section 12 |
| FR-48 | Run file validated before cloning | Four commands; exit codes 0–4 with “complete with exclusions” and “incomplete”; run identifier without local paths; τ limited to the stored values; completed runs exit 0; PAT rules; YAML schema |
| FR-49 | First-parent commits with identities | Full first-parent history to the cut-off; selection = SHA list or window; identities as keys; resume from the recorded HEAD |
| FR-50 | Hunks for each changed file | Hunks for selected and tracked commits; fixed git options; 50% rename threshold recorded |
| FR-51 | Pinned profile, sprint S3 | Lone-file linting for RG1, scope definition, astroid and radon pinned, isolated Pylint call through sys.executable, time limit, profile hash; phase P1 |
| FR-52 | Results keyed by profile and parameters | Results keyed by run; lint cache in lintcache.db; more metadata fields |
| FR-53 | “Count thresholds” for repeated keys | Exact matching rule (D-12); bot commits introduce nothing |
| FR-54 | AI-traced or non-traced, bots excluded | Bot status, precedence rules (D-15), pattern IDs; pseudonymisation before storage |
| FR-55 | c1, censoring, optional bisection | End-of-W rule, censoring date, clock-skew flag; bisection only if it matches the linear scan |
| FR-56 | Modes, τ variants, resolver flags, base rates | D-1 to D-5, D-13, D-14; flags compared on keys; local-fix share per unit and τ; bots out of base rates |
| FR-57 | Covariate list | Definitions D-6 to D-9; author = e-mail key |
| FR-58 | Bundle contents | Adds hidden-test files, project test IDs, execution records, one environment fingerprint, validation rules |
| FR-59 | Import run in TDEA's sandbox | Import result from the harness record; module and tree SHA linkage through prepare\_module and tree\_sha256; none or unterminated is non-insertable (D-17); evaluability defined |
| FR-60 | Sandboxed test execution | Retitled Test-outcome recording; no execution; a test-ID mismatch affects test outcomes only (D-18) |
| FR-61 | Counts and rates | Mapped rules enabled; lint-failure handling; no RG10 caching; no observed-opportunity denominator |
| FR-62 | Pseudonymised releases only | All exports keys-only; runs with exclusions exportable; volatile fields only in metadata.json; data dictionary; mixed fingerprints refused; byte-identical record files |
| NFR-24 | MD5 over three runs | Exit 3 on mismatch, checked in the interpreter that runs Pylint; astroid and radon pinned; SHA-256; RG10 included; HEAD and cut-off pinned |
| NFR-25 | Cache by blob and profile | Cache in lintcache.db, keyed by blob, file name and profile; unit defined |
| NFR-26 | Sandboxed execution | Non-execution of generated code; isolated Pylint call |
| NFR-27 | Pseudonymised releases; flags computed before pseudonymisation | Pseudonymisation at ingestion, key file, fingerprint |
| 4.1 user interfaces, command line | Run, evaluate and export commands; every command validates its run file | validate, run, status and export; validate and run check the run file; three-part errors; run identifier and progress on the console |
| 4.3 and 4.4 interfaces | Sandbox row and sentence | Research harness row, PyYAML row; sandbox sentence deleted |
| 5.3 Personal data, Licensing | v2.2 texts | Texts 5.1 and 5.2 |
| Traceability matrix | FR-49 to FR-51 in S3; sandbox wording | Phases from section 12; summaries reworded; FR-54 adds RE-08, FR-59 adds RE-14, NFR-27 adds RE-09 |
| Open issues | OI-08, OI-10, OI-11 open | OI-08 closed (5.4); OI-10 closed (section 12); OI-11 closed by D-1, confirmed at G2; OI-09 unchanged |
| Workbook RE-01 to RE-20 | v1.1 texts | Section 10: 18 changed; RE-05 and RE-18 unchanged |
| Workbook fixtures | FX-RG1, FX-PAIRS, FX-RG10 | Expanded as in section 10 |
| Workbook TC-001 to TC-145, totals | 145 cases, 165 in all | Unchanged |

## Appendix B — Sign-off and change control

The freeze takes effect when all three sign, targeted for the S3 Review on Oct 9, 2026. Until SRS v2.3 and workbook v1.2 are issued, it governs wherever it differs from SRS v2.2 or workbook v1.1.

| Name | Role | Decision | Date |
| --- | --- | --- | --- |
| Shubham Shaw | Product Owner |  |  |
| Diya Ghosh | Scrum Master |  |  |
| Jayapradha J | Faculty Supervisor |  |  |

Change control after sign-off:

1. A change to any frozen item (architecture, FR-48 to FR-62, NFR-24 to NFR-27, data model, bundle interface, RE-01 to RE-20) needs all three signatories and is logged as a freeze change note, FCN-01 onwards, with the reason, affected IDs and effort in dev-days.
2. Until Oct 22, 2026, the RM side may change D-1 to D-18 and the rule lists without an FCN; the values used are recorded in run metadata.
3. SRS v2.3 and workbook v1.2 are produced from this document plus any FCNs; this document then becomes a record.
4. Implementation choices that change no requirement, such as names and internal structure, are developer decisions, not changes.
