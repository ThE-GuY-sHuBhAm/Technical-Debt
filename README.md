# DebtArc — Technical Debt Evolution Evaluator

**Live demo:** [Open DebtArc on Render](https://tdea-demo.onrender.com/)

DebtArc is the project name used for presentation. The existing Python package and CLI retain the `tdea` identifier, and the captured dashboard screens show the current TDEA interface.

DebtArc analyzes how selected software-maintainability signals change across the Git history of a public GitHub repository. It focuses on Python source files and presents the results in a browser dashboard.

A single code-quality report describes a repository at one point in time. DebtArc adds a historical view: it measures selected signals at analyzed commits, calculates a repository-level Debt Score for each commit, and makes changes easier to explore.

DebtArc contains two related but separate areas:

- The **web product** accepts public GitHub repository URLs, analyzes Python files, stores results, and serves an interactive dashboard and REST API.
- The **headless research tools** implement RG1 and RG10 workflows. They are separate from the web product’s repository analysis and use separate SQLite research stores.

## Features

### Repository analysis

- Accepts public, non-empty GitHub repositories.
- Clones repository history with Git and analyzes commits from oldest to newest.
- Analyzes every commit when a repository has 100 commits or fewer. Above 100 commits, it selects every Nth commit, always including the first and latest commits. The default sampling interval is N = 2.
- Measures Python files with Radon and Pylint. Other file types are not analyzed.
- Isolates file-level analysis failures so one unreadable or invalid Python file does not stop the remaining files from being processed.
- Caches completed repository results in the product data store. The dashboard also offers a refresh option to analyze a repository again.

### Metrics and interpretation

For each analyzed Python file, DebtArc records:

- Lines of code, source lines of code, comments, and blank lines.
- Cyclomatic complexity and Radon rank for functions and methods.
- Maintainability Index.
- Pylint message counts for convention, refactor, warning, and error categories.
- Smell density, calculated as counted Pylint messages per source line of code.

DebtArc aggregates these values by commit and calculates a 0–100 Debt Score using normalized mean cyclomatic complexity, mean smell density, inverse Maintainability Index, and source-line growth:

~~~text
Debt Score = 100 × (
    0.30 × normalized mean cyclomatic complexity
  + 0.30 × normalized mean smell density
  + 0.25 × (1 − normalized mean Maintainability Index)
  + 0.15 × normalized source-line growth
)
~~~

The inputs are normalized across the analyzed commits of each repository. The score is a heuristic for exploring changes within a repository; it is not an absolute measurement of debt, and scores from different repositories are not directly comparable. A change greater than +5 points is classified as a **Debt Spike**; a change below −5 points is a **Refactoring Drop**; other changes are **Stable**.

### Dashboard

The React dashboard provides:

- Repository overview and analysis progress, including cancellation.
- Trends for source lines, cyclomatic complexity, Pylint messages, Maintainability Index, and Debt Score.
- Commit history with per-commit, per-file details.
- A sortable top-ten high-risk file list and detected debt patterns.
- A two-repository comparison view.
- CSV metrics exports, comparison CSV exports, and PDF reports.

The comparison view is named **Research Comparison** in the dashboard navigation. It compares two web-product analyses; it is separate from the RG1/RG10 research engine.

## Screenshots

These genuine screenshots capture the existing dashboard while it displays TDEA branding. They show a sample public repository; results depend on the repository analyzed.

### New analysis

![New analysis form and analysis history](docs/screenshots/new-analysis.png)

### Analysis in progress

![Analysis progress and cancellation control](docs/screenshots/analysis-progress.png)

### Repository overview

![Repository overview with Debt Score timeline and detected patterns](docs/screenshots/repository-overview.png)

### Metric trends

![Trend charts for source lines, complexity, smells, maintainability, and Debt Score](docs/screenshots/metric-trends.png)

### High-risk files

![Sortable high-risk file ranking](docs/screenshots/high-risk-files.png)

### Commit history

![Analyzed commit history with Debt Score changes](docs/screenshots/commit-history.png)

### Exports

![CSV and PDF export options](docs/screenshots/exports.png)

### Repository comparison

![Two-repository comparison view](docs/screenshots/research-comparison.png)

## Technology stack

| Area | Technologies | Purpose |
| --- | --- | --- |
| Backend and API | Python 3.10–3.12, Flask | Analysis orchestration, REST API, and serving the dashboard bundle |
| Data access | SQLAlchemy 2.x, SQLite, PostgreSQL, Psycopg 3 | Local product storage, hosted product storage, and separate research stores |
| Git access | GitPython and the Git command-line client | Clone public repositories and inspect commit history |
| Static analysis | Radon, Pylint, Astroid | Source metrics, cyclomatic complexity, maintainability, and lint-message counts |
| Reports and research configuration | ReportLab, PyYAML | PDF reports and YAML research run files |
| Frontend | React 18, JavaScript, JSX, CSS | Single-page dashboard |
| Charts | Chart.js 4, react-chartjs-2, annotation and zoom plugins | Interactive metric and comparison charts |
| Frontend build | Vite 5 and the Vite React plugin | Dashboard development server and production build |
| Tests | pytest, pytest-cov, Selenium | Python tests, coverage, and optional browser tests |
| Deployment | Docker, Gunicorn, Render Blueprint | Containerized web service |

The dashboard source lives in `dashboard/`. Its committed production bundle is in `tdea/api/dashboard/`, which Flask serves. Node.js and npm are needed to develop or rebuild the dashboard, but not to run the packaged Python application.

## Architecture

~~~mermaid
flowchart TB
    browser["Browser"]
    react["React dashboard<br/>Chart.js visualizations"]
    flask["Flask application<br/>static dashboard + REST API"]
    service["AnalysisService<br/>request validation, progress, cancellation"]
    github["GitHub REST API<br/>public repository metadata check"]
    clone["GitPython + Git<br/>clone and commit history"]
    analyzer["Radon + isolated Pylint<br/>Python source analysis"]
    aggregate["Commit aggregation<br/>Debt Scores, patterns, risk ranking"]
    productdb[("Product store<br/>SQLite locally / PostgreSQL when hosted")]
    cli["tdea research CLI"]
    research["ResearchService<br/>RG1 / RG10 workflows"]
    researchdb[("Separate SQLite<br/>research stores")]
    harness["Optional RG10 harness"]
    docker["Docker sandbox<br/>network disabled"]

    browser --> react
    react -->|"HTTP requests to /api"| flask
    flask --> service
    service --> github
    service --> clone
    clone --> analyzer
    analyzer --> aggregate
    aggregate --> productdb
    productdb -->|"results and progress"| flask
    cli --> research
    research --> researchdb
    harness -.->|assembles RG10 bundle| research
    harness --> docker
~~~

The web API validates a repository before starting analysis. Analysis runs in a background thread, and the dashboard requests progress and stored results through the same Flask API. The product store can use SQLite for local work or PostgreSQL through `DATABASE_URL`. Research databases remain separate SQLite stores.

The web analyzer reads source for static analysis; it does not import or run the repository as an application. The RG10 research harness is a separate tool: it can execute prepared study outputs inside a constrained Docker sandbox with networking disabled.

## Project structure

~~~text
.
├── dashboard/                 React/Vite dashboard source
│   └── src/views/              Dashboard pages
├── docs/
│   ├── research/               RG10 harness documentation
│   ├── screenshots/            Genuine dashboard screenshots
│   └── verification/           Test and metric-validation records
├── harness/
│   ├── docker/                 RG10 sandbox image
│   └── rg10_harness/           RG10 preparation, runner, and sandbox tools
├── tdea/
│   ├── aggregator/             Analysis orchestration, persistence, scoring, exports
│   ├── analyzer/               Product metrics and research analyzers
│   │   └── research/
│   │       ├── rg1/
│   │       └── rg10/
│   ├── api/                    Flask app, CLI, routes, PDF reporting
│   │   └── dashboard/          Committed production dashboard bundle
│   └── git_handler/            GitHub checks, URL validation, Git history and clones
├── tests/                      API, product, research, browser, and harness tests
├── tools/                      Quality gates and metric utilities
├── Dockerfile                  Render web-service image
├── pyproject.toml               Python package and dependency configuration
└── render.yaml                  Render Blueprint
~~~

## Requirements

- Python 3.10, 3.11, or 3.12.
- Git installed and available on `PATH`; GitPython invokes Git to clone repositories.
- Internet access to check GitHub repository metadata and clone the repository being analyzed.
- Node.js with npm only if you plan to develop or rebuild the dashboard.
- Docker only for the optional RG10 sandbox workflow or to build the deployment image.

## Installation and local run

Clone the repository and create a virtual environment:

~~~bash
git clone https://github.com/ThE-GuY-sHuBhAm/Technical-Debt.git
cd Technical-Debt
python -m venv .venv
~~~

Activate it:

~~~bash
# macOS / Linux
source .venv/bin/activate
~~~

~~~powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
~~~

Install the package and development dependencies:

~~~bash
python -m pip install -e ".[dev]"
~~~

To install only the application’s runtime dependencies, use `python -m pip install .` instead.

For local PostgreSQL development, install the deployment extra together with the development extra:

~~~bash
python -m pip install -e ".[dev,deployment]"
~~~

Start the web application:

~~~bash
tdea serve
~~~

Open [http://127.0.0.1:5000](http://127.0.0.1:5000). By default, the local product database is `~/.tdea/tdea.db`. The server defaults to host `127.0.0.1` and port `5000`. Use `tdea serve --help` for supported options, including `--host`, `--port`, and `--store`.

The tdea serve command uses the built-in Flask development server; the hosted Docker deployment uses Gunicorn. The Python package includes the committed dashboard bundle, so the local web application does not need Node.js.

## Environment variables

No environment variables are required for the default local SQLite setup.

| Variable | When it is used | Purpose |
| --- | --- | --- |
| `DATABASE_URL` | Optional locally; set for hosted PostgreSQL | Selects the product database. If absent, the web product uses SQLite at `~/.tdea/tdea.db`. Research stores remain separate SQLite databases. |
| `PORT` | Container deployment | The Docker command binds Gunicorn to this platform-provided port; it falls back to `10000` if unset. |
| `TDEA_GITHUB_TOKEN` | Optional headless research runs | Supplies a GitHub Personal Access Token to the research CLI. Alternatively, use `tdea research run RUN_FILE --ask-token` for a hidden prompt. |
| `TDEA_BROWSER_TESTS` | Optional browser tests | Set to `1` to enable Selenium browser tests in `tests/browser`. |
| `TDEA_CHROME_BINARY` | Optional browser tests | Path to a Chrome or Chromium executable when automatic browser discovery is unsuitable. |
| `TDEA_CHROMEDRIVER` | Optional browser tests | Path to a matching ChromeDriver executable when automatic driver discovery is unsuitable. |

The web dashboard accepts an optional GitHub token per analysis request. It is sent only for the repository metadata check and is not stored. Do not place a personal token in source code, the database URL, or a public issue.

## Tests and quality checks

Install the development extra as shown above, then run:

~~~bash
python -m pytest
python tools/check_pylint_scores.py --min-score 8.0
python -m pydocstyle tdea tests tools harness
python tools/check_dashboard_paths.py
~~~

Browser acceptance tests are skipped by default. To run them, install a compatible Chrome/Chromium browser and use Selenium Manager or configure `TDEA_CHROME_BINARY` and `TDEA_CHROMEDRIVER`:

~~~bash
TDEA_BROWSER_TESTS=1 python -m pytest tests/browser -v
~~~

PowerShell equivalent:

~~~powershell
$env:TDEA_BROWSER_TESTS = "1"
python -m pytest tests/browser -v
~~~

## Dashboard development

Start the backend with `tdea serve` in one terminal. In a second terminal:

~~~bash
cd dashboard
npm ci
npm run dev
~~~

Open the Vite development URL shown in the terminal (normally `http://127.0.0.1:5173`). Vite proxies `/api` requests to the local Flask server at `http://127.0.0.1:5000`.

Build the dashboard bundle with:

~~~bash
npm run build
~~~

The build writes to `tdea/api/dashboard/`. This generated bundle is package data and should be included when updating dashboard source.

## Headless research tools

The `tdea research` command group provides separate operations for YAML run files:

~~~bash
tdea research validate RUN_FILE
tdea research run RUN_FILE
tdea research run RUN_FILE --ask-token
tdea research status RUN_FILE
tdea research export --store STORE --out DIR --format csv RUN_ID
~~~

Research validation checks a run file without starting a run. Research runs can be started or resumed, and the export command writes records from completed runs. Research runs require Python 3.11 with the pinned Pylint 4.1.1, Astroid 4.3.3, and Radon 6.0.1 environment; the web product supports Python 3.10–3.12. The research CLI’s optional `TDEA_GITHUB_TOKEN` is separate from the per-request token field in the web dashboard.

The `harness/` package contains the optional RG10 harness. Its real-Docker smoke-test setup and requirements are documented in [docs/research/rg10-harness-smoke-test.md](docs/research/rg10-harness-smoke-test.md).

## REST API

The dashboard and external clients use the Flask API. Repository IDs below are integer IDs returned by DebtArc. The health endpoint is `GET /healthz`.

| Method and path | Purpose |
| --- | --- |
| `POST /api/analyses` | Submit one repository. JSON fields: `url`, optional `sampling_n`, `refresh`, and `token`. Returns `202` for a new analysis or `200` when results are already cached. |
| `POST /api/comparisons` | Submit two repositories for sequential analysis. JSON fields: `url_1`, `url_2`, and optional `sampling_n`, `refresh`, and `token`. |
| `GET /api/repositories` | List repositories in the product store. |
| `GET /api/repositories/{id}` | Get repository overview and current progress, if running. |
| `POST /api/repositories/{id}/cancel` | Request cancellation of an active analysis. |
| `GET /api/repositories/{id}/commits` | Get analyzed commit series for charts and history. |
| `GET /api/repositories/{id}/commits/{sha}` | Get per-file details for one analyzed commit. |
| `GET /api/repositories/{id}/high-risk` | Get the ranked high-risk file list. |
| `GET /api/repositories/{id}/patterns` | Get detected Debt Score patterns. |
| `GET /api/repositories/{id}/metrics?metric=…&sha=…&path=…` | Query a required metric name; optionally filter by commit SHA and file path. |
| `GET /api/repositories/{id}/export.csv` | Download the metrics CSV. |
| `GET /api/repositories/{id}/report.pdf` | Download the repository PDF report. |
| `GET /api/comparison?repo_1=…&repo_2=…` | Get two-repository comparison data. |
| `GET /api/comparison.csv?repo_1=…&repo_2=…` | Download comparison data as CSV. |

API errors use the JSON shape `{"error": {"type": "...", "cause": "...", "action": "..."}}`. The GitHub token may be passed in the analysis JSON body as `token` or through the `X-GitHub-Token` request header; it is not accepted in a URL query string.

## Deployment

The repository includes a Render Blueprint in `render.yaml` and a Dockerfile at the repository root. The configured service is a free Docker web service named `tdea-demo` with a `/healthz` health check. To deploy it:

1. Connect the repository to Render and select the `main` branch and root `render.yaml` Blueprint.
2. Set `DATABASE_URL` to a PostgreSQL connection string in Render’s environment-variable prompt. Keep the connection string private; do not commit it.
3. Deploy the Blueprint and confirm that `/healthz` returns HTTP 200 before opening the dashboard.

The Docker image installs the `deployment` extra (Gunicorn and Psycopg 3) and the Git executable. It serves the committed dashboard bundle; a Node build is not part of the container build. On startup, DebtArc creates its product tables in the selected PostgreSQL database. It refuses to use a product database containing unrelated tables. The `DATABASE_URL` setting only selects the web product store; research stores are not moved to PostgreSQL.

The deployment is public and has no login or user accounts. Repository results are shared by visitors to that service. Render’s free services can sleep while idle and use an ephemeral local filesystem; the external PostgreSQL database is used to persist web-product results. Review the provider’s current limits in the [Render Blueprint documentation](https://render.com/docs/infrastructure-as-code) and [free service documentation](https://render.com/docs/free).

## Known limitations

- Only public GitHub repositories are accepted, and only Python source files are measured.
- Repository history is cloned before commit sampling. A large repository can therefore require substantial network transfer and analysis time even when only some commits are measured.
- Above 100 commits, analysis is sampled. Results describe selected commits, not every change.
- Pylint messages are produced with Pylint’s default configuration in an isolated process; repository-specific Pylint configuration is not used.
- The Debt Score is a heuristic based on normalized signals and provisional scoring choices. Use it to explore a repository’s trend, not as a universal quality grade or an absolute cross-repository ranking.
- The public demo has no authentication. Anyone with its URL can submit public repository URLs and view shared results.
- The web service runs one process and permits one active analysis at a time. Another submission can be rejected while an analysis is running.
- GitHub API rate limits can prevent a new repository check. A token can be supplied per request in the dashboard; unauthenticated API traffic has a lower limit.
- Free hosting may spin down while idle. The first request after sleep may take longer, and local container files are not durable; keep product results in PostgreSQL.
