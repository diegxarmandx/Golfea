# Project progress

## Current phase

M1 — Development environment and application scaffolding: **Verified — all mandatory M1 acceptance criteria passed**.

## Milestones

| Milestone | Status | Notes |
|---|---|---|
| M0 | Verified | Documentation commit `06d34dc` |
| M1 | Verified | Expo, FastAPI, Supabase, DB and loopback port isolation passed |
| M2–M13 | Planned | M2 requires a separate Astra Pro design session and founder approval |

## M1 environment

| Tool | Observed |
|---|---|
| Host | macOS 26.3.1, ARM64 |
| Node / npm | 22.13.0 / 10.9.2 |
| Python | 3.13.2 selected; default python3 is 3.15.2 |
| uv | 0.14.0 installed in ignored `.tools/uv`; dependencies in ignored `backend/.venv` |
| Supabase CLI | 2.107.0 |
| Docker | Engine 29.10.2; hello-world pull/run and CLI connectivity passed |
| Git | 2.50.1; branch `feature/m1-project-scaffolding` |
| Watchman / Simulator | Watchman missing its libfmt 11 dependency; Metro/Jest use built-in watchers. simctl unavailable via active developer directory |

## Implemented

- React Native 0.88.2, React 19.3.0, Expo 58.1.4, Expo Router 58.1.1, TypeScript 6.0.3, Supabase JS 2.120.1, StyleSheet tokens, public environment settings, Spanish placeholder and npm lockfile.
- Jest 30.5.2, jest-expo 58.0.17, React Native Testing Library 14.1.1, ESLint 9.39.5 (compatible with Expo's lint plugins), eslint-config-expo 58.0.4, Prettier 3.10.3.
- FastAPI 0.168.3, Pydantic 2.14.4 / pydantic-settings 2.16.4, SQLAlchemy 2.1.10, psycopg 3.3.10, Uvicorn 0.58.0, Pytest 9.2.0, HTTPX2 2.18.1, Ruff 0.17.8 and uv lockfile.
- Local Supabase CLI configuration for PostgreSQL 17, Auth, Studio and Storage. Signup, seed execution and unused local services are disabled. Domain database schema, seed data, application migrations and feature implementation remain deferred.
- Q-001 and Q-002 resolved by founder approval. See `DECISIONS.md`. Local launch and checks are in the [README](../README.md).

## M1 acceptance and validation

| Criterion | Result |
|---|---|
| Mobile starts | Verified Expo Metro on localhost:8081, HTTP 200 |
| Placeholder renders | Verified in Chrome headless using the running Expo server; Spanish text present |
| FastAPI starts | Verified Uvicorn on localhost:8000 |
| Health returns 200 | Verified response `{"status":"ok"}` |
| Local Supabase starts | Passed: CLI start; Auth, Storage, REST, Studio HTTP 200; DB and required health-checked containers healthy |
| Database connectivity | Passed: existing SQLAlchemy check executed SELECT 1 using local DATABASE_URL |
| Environment documented | Passed: ignored local environment files populated from local status; README and iPhone instructions updated |
| Lockfiles exist | Verified npm package-lock.json and uv.lock |
| Lint/type/format | Verified ESLint, TypeScript, Prettier, Ruff check/format, Expo dependency compatibility |
| Scaffold smoke tests | Verified Jest (1 passed), Pytest (5 passed), including CORS, safe errors and database URL |
| No privileged credentials tracked | Verified Git ignore rules and reviewed environment examples |
| No commercial features | Verified scaffold only, no application SQL or feature endpoints |
| Local development isolation | Passed: after founder corrected Docker Desktop setting, Docker port mappings and macOS lsof confirmed 54321–54324 bind only to 127.0.0.1 and ::1; all four service HTTP probes and SELECT 1 passed again; stack stopped |

Additional validation: iOS JavaScript/Hermes bundle exported successfully. Actual iPhone Expo Go rendering and LAN connectivity remain unverified. No custom native modules are required by the scaffold. Expo SDK compatibility check passed. npm emitted deprecation warnings for ESLint 9 and several transitive test/tool packages; Expo lint peer compatibility currently requires ESLint 9. No full dependency security audit was performed.

## Next action

1. Docker is installed and all required service probes succeeded. The initial image pull hit a registry rate limit and recovered on retry.
2. Founder corrected Docker Desktop port binding. Restart and revalidation confirmed all four ports restricted to IPv4/IPv6 loopback. Supabase stopped successfully and no project containers remain running.
3. Optionally verify on physical iPhone using Expo Go matching SDK 58. Fix local Xcode/Simulator setup separately if simulator testing is desired.
4. M1 verified. Review work and obtain explicit commit authorization.
5. Separate Astra Pro session for M2. Consult `DATABASE_SCHEMA.md`, `ARCHITECTURE.md`, `API_DESIGN.md`, and `SECURITY_AND_PRIVACY.md`. Design only the approved prototype subset, including access boundaries, transactional capacity integrity, and distinct reservation semantics. Resolve Q-003/Q-004 and obtain founder approval before implementing schema/migrations.

## Final validation commands and simplicity review

- Backend: `uv run --locked pytest -q` (5 passed), `uv run --locked ruff check .`, `uv run --locked ruff format --check .`, `uv lock --check`, `python -m app.check_db` (in the backend venv); live HTTP 200 from Uvicorn.
- Mobile: `npm test` (1 passed), `npm run typecheck`, `npm run lint`, `npm run format:check`, `npx expo install --check` (online passed after an offline warning), `expo export --platform ios` (passed), `npm start -- --port 8081` (Chrome render passed).
- Supabase: `docker run --rm hello-world`, `supabase start --network-id golfea-loopback`, `supabase status -o json` (values withheld), `docker ps --filter name=golfea-local`, `supabase stop`. No app SQL, seeds, buckets or policies created.
- Simplicity review: existing framework entry points, engine helper, settings and client modules serve M1 requirements. No justified application code changes. Physical lines: 201 application source, 49 tests, 592 checked-in-intended configuration (including edited CLI config/comments); generated artifacts, lockfiles, dependencies and documentation excluded.
- All mandatory M1 criteria pass, including local network isolation. Native-device rendering remains optional and unverified.

## Git and handoff

M0 is committed. M1 work is unstaged and uncommitted on `feature/m1-project-scaffolding`. The pre-existing founder edit to `AGENTS.md` was preserved. No remote resources, commits, pushes, merges or deployments were created.
