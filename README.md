# Puerto Rico Golf Community

## Product
A mobile-first, Spanish-first platform to help golfers in Puerto Rico find playing partners and organize golf rounds. A round is a social scheduling event and does not book a course tee time.

## Status
M0 is verified and committed. M1 scaffolding is implemented and verified. Expo renders the Spanish placeholder on web and produces an iOS bundle, and FastAPI responds to its process health endpoint. Docker and all required local Supabase services now pass functional checks, including database connectivity. Docker Desktop port isolation was corrected and all four published Supabase ports verified on IPv4 and IPv6 loopback. See [Progress](docs/PROGRESS.md).

## Approved technology direction
React Native, Expo, TypeScript, Expo Router; Python, FastAPI, Pydantic; PostgreSQL and Supabase Auth/Storage; SQLAlchemy; Supabase CLI SQL migrations as the sole migration system. See [Architecture](docs/ARCHITECTURE.md) and [Decisions](docs/DECISIONS.md).

## Structure
`apps/mobile/` Expo Router app, npm lockfile and smoke test; `backend/` FastAPI app, uv lockfile and smoke tests; `supabase/` local CLI configuration; `docs/` product and engineering foundation.

## Roadmap
M1 validation is complete. Review the M2 database design separately using the Astra Pro routing role. The overnight prototype is a bounded subset of later milestones. Commercial MVP and future capabilities are distinct. See [Implementation Plan](docs/IMPLEMENTATION_PLAN.md).

## Local development (M1)

### Prerequisites

- Node.js 22.13+ within 22.x, 24.3+ within 24.x, or 26.x, with npm. Tested Node 22.13.0 / npm 10.9.2.
- Python 3.13 and uv. Tested Python 3.13.2 / uv 0.14.0. Python is selected with `backend/.python-version`.
- Supabase CLI 2.107.0 and a running Docker-compatible runtime for the local stack. Tested Docker Desktop 4.103.0 (founder-reported) and Docker Engine 29.10.2. Before starting Supabase, configure Docker Desktop **Settings → Resources → Network → Port binding behavior → Localhost by default** and apply the setting. This machine published ports on all interfaces despite the custom network option. The founder corrected this setting and validation confirmed loopback listeners. The setting affects Docker Desktop globally.
- Optional: Expo Go matching SDK 58 on a physical phone. Current Expo Go supports the current SDK. Native device rendering still requires verification. See [Expo Go compatibility](https://docs.expo.dev/troubleshooting/expo-go-version-mismatch/).

### Install dependencies

From the repository root, if uv is unavailable, bootstrap it locally (no global install):

```sh
python3.13 -m venv .tools/uv
.tools/uv/bin/python -m pip install uv==0.14.0
export PATH="$PWD/.tools/uv/bin:$PATH"
```

Run the export in each terminal that needs the local uv executable. If uv is already on PATH, the bootstrap is unnecessary.

```sh
(cd apps/mobile && npm ci)
(cd backend && uv sync --locked --python 3.13)
test -e apps/mobile/.env || cp apps/mobile/.env.example apps/mobile/.env
test -e backend/.env || cp backend/.env.example backend/.env
```

Only create the .env files if they do not already exist. Keep all actual credentials out of Git.

### Start and stop local Supabase

Once Docker is running, from the repository root:

```sh
docker network create -o com.docker.network.bridge.host_binding_ipv4=127.0.0.1 golfea-loopback
supabase start --network-id golfea-loopback
supabase status
```

Create the Docker network only once, or reuse it on subsequent runs. After startup, inspect the bindings with `docker ps --filter name=golfea-local --format '{{.Names}} {{.Ports}}'` and check macOS listeners with `lsof -nP -iTCP -sTCP:LISTEN | rg ':(54321|54322|54323|54324)'`. Stop the stack immediately if wildcard listeners remain. The reported macOS Docker Desktop issue and workaround are documented in [Supabase issue #51027](https://github.com/supabase/supabase/issues/51027). The CLI manages Postgres (54322), the local API/Auth/Storage gateway (54321), and Studio (54323). The first startup may download container images. Use [Supabase local development guidance](https://supabase.com/docs/guides/local-development) for local network isolation. No application tables or seed files are required for M1.

The validation session configured ignored local .env files. On a fresh checkout, copy only the local **publishable key** from `supabase status` into `apps/mobile/.env`. Copy the local database URL into `backend/.env` as `DATABASE_URL` (the database helper selects the psycopg driver). This connection is for a local infrastructure smoke check. M2 must separately design the application database role and privileges. Never put a database URL or secret/service-role key into mobile configuration. The full status output contains privileged values, so keep it local.

Verify connectivity without creating tables:

```sh
cd backend
uv run --locked python -m app.check_db
```

Stop from the repository root when finished:

```sh
supabase stop
```

### Run FastAPI and Expo

In separate terminal windows from the repository root:

```sh
cd backend
uv run --locked uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload --no-access-log
```

```sh
cd apps/mobile
npm start
```

Open the web preview at http://localhost:8081, or use `npm run web`. Check process health with `curl http://127.0.0.1:8000/api/v1/health` (expected HTTP 200, `{"status":"ok"}`). Process health is independent of database readiness. The placeholder runs without Supabase credentials.

### Physical iPhone on trusted private Wi-Fi

Use the Mac's Wi-Fi IPv4 address (check System Settings or `ipconfig getifaddr en0` if Wi-Fi is en0). Keep the Mac and phone on the same trusted private network. Use the IP in `apps/mobile/.env`, replacing the example loopback addresses for `EXPO_PUBLIC_API_BASE_URL` and `EXPO_PUBLIC_SUPABASE_URL` (ports 8000 and 54321 respectively). For this LAN-only test, keep DB, Studio, and mail ports restricted to loopback and arrange trusted-device-only access to port 54321 using host network/firewall configuration. Do not start the stack on an unrestricted network, port-forward, or use a public tunnel. Verify the actual listeners before proceeding. The M1 placeholder itself can be opened in Expo Go without Supabase connectivity. Restore loopback operation after testing.

Start FastAPI with `--host <Mac-private-IP>` instead of `127.0.0.1` and start Expo using `npm run start:lan`. Scan the QR code in SDK 58-compatible Expo Go; if the current Expo Go version requires account sign-in/local-network permission, follow Expo's [physical iOS device setup](https://docs.expo.dev/get-started/set-up-your-environment/?device=physical&mode=expo-go&platform=ios). No custom native dependencies are part of this scaffold. Native clients do not require CORS; if testing a browser at the LAN IP, add its exact origin to the backend's JSON `CORS_ORIGINS` list. Stop LAN services when done.

### Checks

```sh
cd apps/mobile
npm test
npm run lint
npm run typecheck
npm run format:check
npx expo install --check
```

```sh
cd backend
uv run --locked pytest
uv run --locked ruff check .
uv run --locked ruff format --check .
uv lock --check
```

Use `npm run format` and `uv run --locked ruff format .` to apply formatting. Both lockfiles belong in version control when the founder authorizes a commit. There is no production environment configuration in this milestone.

## Documentation index
See [Product vision](docs/PRODUCT_VISION.md), [requirements](docs/PRODUCT_REQUIREMENTS.md), [MVP scope](docs/MVP_SCOPE.md), [roles](docs/USER_ROLES.md), [journeys](docs/USER_JOURNEYS.md), [architecture](docs/ARCHITECTURE.md), [database proposal](docs/DATABASE_SCHEMA.md), [API proposal](docs/API_DESIGN.md), [design direction](docs/DESIGN_SYSTEM.md), [security and privacy](docs/SECURITY_AND_PRIVACY.md), [testing](docs/TESTING_STRATEGY.md), [implementation plan](docs/IMPLEMENTATION_PLAN.md), [acceptance criteria](docs/ACCEPTANCE_CRITERIA.md), [business model](docs/BUSINESS_MODEL.md), [risks](docs/RISK_REGISTER.md), [decisions](docs/DECISIONS.md), [open questions](docs/OPEN_QUESTIONS.md), [changelog](docs/CHANGELOG.md), and [progress](docs/PROGRESS.md).

## Contributors
Read `AGENTS.md` and relevant documentation before work. Preserve uncommitted work and obtain approval for gated decisions and actions.
