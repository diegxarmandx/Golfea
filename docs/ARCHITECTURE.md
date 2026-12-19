# Architecture

## Accepted direction
Expo/React Native/TypeScript mobile client; FastAPI modular monolith; PostgreSQL managed by Supabase; Supabase Auth and Storage; SQLAlchemy 2.x; Supabase CLI SQL as sole migration authority; versioned REST. Future dashboard: Next.js/TypeScript/Tailwind. See `DECISIONS.md`.

```mermaid
flowchart LR
 M[Expo mobile] -->|Auth/session| A[Supabase Auth]
 M -->|Bearer token, REST| F[FastAPI modular monolith]
 F -->|Verify identity| A
 F -->|Least privilege| P[(PostgreSQL)]
 M -->|Authorized files| S[Supabase Storage]
```

## Ownership and security
Supabase Auth owns identity and sessions. FastAPI verifies tokens and owns domain authorization, validation, business rules, and domain API. PostgreSQL enforces integrity and transactions. Mobile clients have no direct application-table access. Use least-privilege backend database access, appropriate Postgres grants and RLS, and private Storage policies with ownership, type, and size checks. Never ship privileged keys in the app.

## Data and operations
Keep one deployable modular backend. Separate development, staging, and production configuration. Use UTC timestamps and retain course timezone for display. Document consistent errors, safe logs, backups, monitoring, and rate limits before release. Local Supabase using the CLI and Docker is approved (ADR-007). M1 exposes a process-only FastAPI health endpoint and a separate backend database connection check. Realtime, push, and external integrations are deferred.

## Round domain
A round is a social scheduled event. A tee-time reservation is a separate course booking. Keep round lifecycle, participation state, and proposed reservation status independent. Reservation values are provisional: `NOT_RESERVED`, `ORGANIZER_REPORTED`, `COURSE_VERIFIED`, `INTEGRATION_CONFIRMED`. Only future authorized course/integration sources may verify. Detailed schema and transaction design await review.

## Trade-offs
The hybrid approach centralizes domain rules while retaining managed identity and storage. It adds a Python service to operate. Supabase-only reduces services but concentrates domain behavior in database policies/functions; custom identity increases security and maintenance work. The accepted hybrid is a foundational direction, while detailed access roles remain proposed.
