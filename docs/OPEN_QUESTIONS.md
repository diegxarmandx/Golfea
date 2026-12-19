# Open questions

Priorities: High blocks the listed milestone or release; Medium can be resolved during planning; Low is a future opportunity. Recommendations are not approvals.

| ID | Category / priority | Question and recommendation | Blocks |
|---|---|---|---|
| Q-003 | Architecture / High | Approve detailed prototype schema and constraints | M2 |
| Q-004 | Architecture / High | Review migration order, policies, rollback and concurrency design | M2 |
| Q-005 | Product / Medium | Initial auth providers? Proposed email/password | M3 |
| Q-006 | Legal / High | Minimum age and related privacy obligations | Public registration |
| Q-007 | Privacy / High | Profile visibility defaults? Proposed authenticated community visibility with minimal disclosure | M5–6 |
| Q-008 | Product / Medium | Round capacity default and organizer occupancy? Proposed four including organizer | M8 |
| Q-009 | Product / Medium | Allow organizer-reported reservations in MVP? Clearly labeled if approved | Commercial round flow |
| Q-010 | Product / Medium | Should MVP include self-reported completion? Never infer from elapsed schedule | Completion metric |
| Q-011 | Product / Medium | Course data source, curation and update responsibility | M7 commercial |
| Q-012 | Security / High | Founder-operated moderation access, audit and escalation policy | M11 |
| Q-013 | Business / Medium | Hosting providers and operating budget | Deployment |
| Q-014 | Legal / High | Professional review of privacy, retention, deletion and moderation | Commercial launch |
| Q-015 | Design / Low | Commercial product name and branding | Public release |
| Q-016 | Product / Medium | Measurable commercial launch and retention thresholds | M13 |

Resolve each question with founder approval where indicated, then update `DECISIONS.md` and affected documentation. Do not fabricate market or legal answers.

## Resolved during M1

| ID | Resolution | Decision |
|---|---|---|
| Q-001 | Founder approved local Supabase CLI with Docker and FastAPI | ADR-007 |
| Q-002 | Founder approved npm and uv, with dependency lockfiles | ADR-008 |

Docker availability and local port isolation are resolved and verified. No outstanding M1 blockers. M2 schema design and migration planning remain open (Q-003, Q-004).
