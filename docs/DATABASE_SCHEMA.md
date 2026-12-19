# Database schema proposal

**Provisional conceptual design only.** Detailed schema decisions and migration plans require separate founder review. Supabase CLI SQL is the accepted single migration authority; no executable migrations are part of Phase 0.

## Candidate entities

| Stage | Entity | Purpose and ownership |
|---|---|---|
| P/M | Auth user | Supabase Auth identity; provider-managed identifier |
| P/M | Golfer profile | Display name and optional public profile fields; owned by golfer |
| P/M | Golf course | Directory and location/details; platform-curated initially |
| P/M | Golf round | Organizer, course, schedule, visibility, capacity, lifecycle; organizer-owned |
| P/M | Round participant | User's participation and state; user-scoped, organizer may manage permitted transitions |
| M | Preferences / availability | User-owned discovery and scheduling preferences |
| M | Connection | Directional or mutual relationship, design pending |
| M | Join request / invitation | Round and user coordination, access-controlled |
| M | Notification | Recipient-owned; avoid sensitive payloads |
| M | Block / report | Reporter-owned safety record; restricted moderation access |
| F | Waitlist, messages, instructor, service, appointment, business account | Deferred product capabilities |

Candidate fields, types, keys, foreign keys, constraints, indexes, retention, and RLS policies are intentionally not finalized. The model must minimize personal data and not calculate official handicaps.

## Domain states
Keep round status, participation status, and reservation status separate. Reservation proposal: `NOT_RESERVED` → `ORGANIZER_REPORTED` → future `COURSE_VERIFIED` or `INTEGRATION_CONFIRMED`; verification source and evidence are future design questions. A scheduled round never means reserved.

```mermaid
erDiagram
 AUTH_USER ||--o| GOLFER_PROFILE : has
 GOLFER_PROFILE ||--o{ GOLF_ROUND : organizes
 GOLF_COURSE ||--o{ GOLF_ROUND : location
 GOLF_ROUND ||--o{ ROUND_PARTICIPANT : includes
 GOLFER_PROFILE ||--o{ ROUND_PARTICIPANT : participates
```

## Integrity requirements
Prevent duplicate active participation and capacity overflow; define organizer occupancy; pending requests and unaccepted invitations do not count as confirmed spots. Use transactional capacity revalidation and a consistent concurrency strategy. Detailed locking, state transitions, indexes, retention, and migration sequence need Q-003/Q-004 review before M2.
