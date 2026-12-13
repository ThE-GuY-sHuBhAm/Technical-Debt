# TDEA public demo on Render's free web service

This guide deploys the existing React dashboard and Flask API as one Docker web
service. The product's four tables live in a separate Neon PostgreSQL database;
RG1/RG10 research data and code continue to use their existing SQLite design. No
login, paid worker, Redis service, or Render database is required.

## Before deploying

The service accepts any valid public GitHub repository URL. TDEA clones full Git
history even when it samples commits for analysis, so very large repositories can
take longer and use more of the free service's compute. Results are shared and cached
for all visitors. The existing application runs one analysis at a time; another
submission while it is busy is rejected and can be retried later.

The first analysis of each repository can take a while. Render's free web instance can
sleep after inactivity, and a sleeping instance takes time to wake. Visitors should
wait for an in-progress analysis page to finish before closing it. If the service is
restarted during an analysis, its result is marked interrupted and can be submitted
again.

## 1. Create the free PostgreSQL database

1. Create one free Neon project named `TDEA` in the Singapore region, matching the
   Render service region.
2. Use the default branch Neon creates (the Console may call it `production`) and its
   default PostgreSQL database. No extra branch or database is needed.
3. In the Neon Console, select **Connect**, then choose that branch, its compute, the
   default database, and the database role. Turn off **Connection pooling** to copy a
   direct connection string for this single web service. Keep the string private; it
   contains the database password. Do not put it in Git, `render.yaml`, or a message.
4. Leave Neon Auth and Object Storage off; TDEA does not use them. Do not add sample
   tables. TDEA creates its own existing product tables when the web process starts.

TDEA does not change the table definitions or use this database for RG1/RG10 research
stores.

## 2. Deploy the repository to Render

1. Push the `codex/frontend` branch to the GitHub repository if that is where you want
   Render to build from. This deployment setup itself does not commit or push changes.
2. In Render, create a **Blueprint** from that repository and select the
   `codex/frontend` branch.
3. Render reads [`render.yaml`](../render.yaml) and proposes one free Docker web
   service. Do not add a Render Postgres database, worker, or Key Value service.
4. When Render asks for Blueprint values, enter the Neon URI as `DATABASE_URL`.
5. Deploy the Blueprint. The health check uses `/healthz`; the app binds to Render's
   assigned `PORT` and uses one Gunicorn worker with four request threads so the
   existing in-process job state remains in one process.
6. In the Render service's Environment page, confirm `DATABASE_URL` is present. Keep
   the Neon URI private; never put it in source files or public issue trackers.

The Docker image installs the project's `deployment` extra (`gunicorn` and Psycopg 3)
and Git, then serves the committed dashboard build. Node.js is not needed on Render.

## 3. Demonstrate the app

Open the Render URL and enter any public GitHub repository URL. After its first
successful analysis, the result is stored in Neon and reused by later visitors.
The comparison view can use two different public repositories. CSV and PDF exports,
result views, and the rest of the current dashboard use the same API as the local app.

## Free-tier behavior and data

- The free web instance may sleep when idle; its local filesystem is temporary. TDEA
  uses it only for Git clones and temporary analysis work. Persistent product results
  live in Neon.
- Neon free usage has limits. A long or repeated analysis consumes compute, so avoid
  repositories with very large histories when possible.
- Render service logs are temporary. PostgreSQL analysis audit entries are written to
  the service log stream; local SQLite audit files retain their existing behavior.
- There is no user login. Anyone who can reach the URL can view shared results and
  submit public repository URLs.
- This configuration runs one web process and one analysis at a time. It is suitable
  for a small interview demonstration, not a multi-worker production service.

## Local container launch

For a local Docker check, set `DATABASE_URL` and run the image with a local port
mapping. Keep the Neon URI in a local secret manager or an untracked environment file,
never in the repository. The regular local launch remains `tdea serve` and continues
to default to SQLite when `DATABASE_URL` is unset.
