# API design proposal

Proposed `/api/v1` REST contract. Exact schema and wire formats are deferred until implementation planning. All protected domain requests use Supabase access tokens verified by FastAPI. Errors should have a stable code, user-safe message, and optional field details. Use cursor or page pagination consistently, bounded filters, and idempotency for retryable participation operations where appropriate.

| Group | Example operations | Access |
|---|---|---|
| Session | Auth flows via Supabase Auth | Public/auth provider |
| Profiles | `GET/POST /profiles/me`, `PATCH /profiles/me` | Authenticated owner |
| Courses | `GET /courses`, `GET /courses/{id}` | Public read; admin curation future |
| Rounds | `GET /rounds`, `POST /rounds`, `GET/PATCH /rounds/{id}` | Public eligible read; authenticated create; organizer update |
| Participation | `POST /rounds/{id}/participants`, `DELETE /rounds/{id}/participants/me` | Authenticated; server checks access/capacity |
| Connections | `/connections` | Authenticated, participant-scoped |
| Requests/invitations | `/rounds/{id}/requests`, `/invitations` | Authenticated, organizer/recipient scoped |
| Availability | `/availability` | Authenticated owner |
| Notifications | `/notifications` | Authenticated recipient |
| Safety | `/blocks`, `/reports` | Authenticated; restricted admin review |

Round responses must identify the event as a golf round and expose reservation state separately. Organizer-reported reservation must never be represented as verified. Future booking endpoints are excluded. Return conflict errors for full rounds, duplicate participation, invalid transitions, and concurrent capacity changes. Administrative endpoints require explicit narrow privileges and auditability.
