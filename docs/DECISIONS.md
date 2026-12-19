# Decisions

Status values: Accepted means founder-approved direction; Proposed means documented for review; Superseded means replaced by a later record.

## Record format
ID; status; context; decision; alternatives; rationale; trade-offs; consequences.

| ID | Status | Decision | Alternatives / rationale / consequences |
|---|---|---|---|
| ADR-001 | Accepted | React Native, Expo, TypeScript, Expo Router mobile direction | Native apps or web-first; supports mobile-first shared code |
| ADR-002 | Accepted | FastAPI modular monolith with Supabase Auth, PostgreSQL, Storage | Supabase-only or custom identity; domain rules centralized, Python service adds operations |
| ADR-003 | Accepted | Supabase CLI SQL is the sole migration authority | Alembic rejected as parallel migration system |
| ADR-004 | Accepted | Scheduling-first product stages; no booking integration in MVP | Avoids partnership dependency; rounds do not imply reservations |
| ADR-005 | Accepted | Direct client access to application tables restricted; FastAPI owns domain authorization | Founder-approved boundary; exact grants and policies remain proposed for M2 review |
| ADR-006 | Proposed | Reservation statuses `NOT_RESERVED`, `ORGANIZER_REPORTED`, future `COURSE_VERIFIED` and `INTEGRATION_CONFIRMED` | Requires separate reservation domain and future verification source |
| ADR-007 | Accepted | Local development uses Supabase CLI with Docker and FastAPI; local only | Founder approved for M1 (Q-001); runtime, startup and localhost isolation verified |
| ADR-008 | Accepted | npm for mobile and uv for Python; commit dependency lockfiles when authorized | Founder approved for M1 (Q-002); reproducible local dependencies |
| ADR-009 | Accepted | Expo Router, React Native StyleSheet, TypeScript, Pydantic settings, SQLAlchemy 2.x, environment-based configuration | Founder approved for M1; preserves the hybrid architecture |

M1 implementation choices within this direction: Expo SDK 58, Python 3.13, process-only `/api/v1/health`, separate read-only database connectivity command, and a temporary internal name (Golfea Dev). Storage/Auth are configured locally; signup, seed data, Realtime and unused local services are disabled until needed. Production identity, schema, access roles and hosting require their own review.

Detailed schema, migration ordering, locking strategy, and reservation evidence design require separate review. Record future decisions here and update affected documentation.
