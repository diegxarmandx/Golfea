# Implementation plan

Prototype work is a limited subset and does not mark a full commercial milestone complete.

| Milestone | Objective and dependency | Completion evidence |
|---|---|---|
| M0 | Documentation foundation | Links and consistency validated; this phase |
| M1 | Local environment/scaffolding; M0 | Local tools run; no cloud required |
| M2 | Database foundations/migrations; M1 and separate schema review | Reviewed schema, migration and integrity tests |
| M3 | Authentication/onboarding; M1–2 | Two users authenticate securely |
| M4 | Navigation/design components; M1 | Accessible functional navigation |
| M5 | Profiles/preferences; M2–4 | Ownership and privacy criteria pass |
| M6 | Discovery/connections; M5 | Filters, connection rules, abuse boundaries pass |
| M7 | Course directory; M2–4 | Seeded course browse/details pass |
| M8 | Round creation/management; M3–5, M7 | Organizer permissions and lifecycle pass |
| M9 | Participation/invitations; M8 | Capacity, private access, concurrency pass |
| M10 | Notifications/availability; M5, M8–9 | Owner privacy and delivery criteria pass |
| M11 | Privacy/moderation/admin completion; cross-cutting | Blocking, reports, deletion, admin controls pass |
| M12 | Full testing, optimization, security review; feature-complete | Regression and review evidence |
| M13 | Commercial release preparation; M12 | Release checklist and support readiness |

M6 can proceed independently of M7 after M5. M7 precedes M8; M8 precedes M9; M12 and M13 are sequential. Security work is embedded throughout.

## Overnight local prototype
1. M1 local setup and scaffold. 2. Reviewed prototype subset of M2 and synthetic seeds. 3. Minimal M3 auth. 4. Basic M5 profile and M4 navigation. 5. M7 directory. 6. M8 public round creation/discovery. 7. M9 join/leave and capacity. 8. Upcoming rounds and essential tests. Stop at the last validated checkpoint if time expires; document incomplete work. Primary journey: register → profile → course → create round → second golfer joins → both see scheduled round.

Every milestone requires scoped tasks, acceptance scenarios, security checks, tests, and progress update before it can be marked verified. Detailed implementation decisions require relevant approvals in `OPEN_QUESTIONS.md`.
