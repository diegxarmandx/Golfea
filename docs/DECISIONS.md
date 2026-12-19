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
| ADR-005 | Proposed | Direct client access to application tables restricted; FastAPI owns domain authorization | Central server checks, with database privileges/RLS defense in depth |
| ADR-006 | Proposed | Reservation statuses `NOT_RESERVED`, `ORGANIZER_REPORTED`, future `COURSE_VERIFIED` and `INTEGRATION_CONFIRMED` | Requires separate reservation domain and future verification source |
| ADR-007 | Proposed | Local development uses Supabase local stack plus FastAPI | Alternatives require founder/tooling review before M1 |

Detailed schema, migration ordering, locking strategy, and reservation evidence design require separate review. Record future decisions here and update affected documentation.
