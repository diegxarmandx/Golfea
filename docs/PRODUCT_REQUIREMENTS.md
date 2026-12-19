# Product requirements

Priorities use MoSCoW. Stages: P = overnight local prototype, M = commercial community MVP, F = future platform. AC references are in `ACCEPTANCE_CRITERIA.md`.

| ID | Priority / stage | Requirement | Dependencies | Acceptance |
|---|---|---|---|---|
| FR-001 | Must / P | Register and authenticate golfers | Auth | AC-001 |
| FR-002 | Must / P | Create a basic golfer profile | FR-001 | AC-002 |
| FR-003 | Must / P | Browse golf course directory and details | Seed course data | AC-003 |
| FR-004 | Must / P | Create and discover public social rounds | FR-002, FR-003 | AC-004 |
| FR-005 | Must / P | Join and leave rounds with capacity enforcement | FR-004 | AC-005 |
| FR-006 | Must / P | View upcoming rounds | FR-005 | AC-006 |
| FR-007 | Must / M | Edit preferences and discover golfers | FR-002 | AC-007 |
| FR-008 | Must / M | Connect with golfers | FR-007 | AC-008 |
| FR-009 | Must / M | Create private rounds and invite golfers | FR-008 | AC-009 |
| FR-010 | Must / M | Request to join and manage participants | FR-004 | AC-010 |
| FR-011 | Must / M | Manage availability and receive in-app notifications | FR-009 | AC-011 |
| FR-012 | Must / M | Configure privacy, block users, report abuse | FR-001 | AC-012 |
| FR-013 | Should / M | Share round invitations externally | FR-009 | AC-013 |
| FR-014 | Must / M | Separate round scheduling from tee-time reservations | FR-004 | AC-014 |
| NFR-001 | Must / P | Enforce authentication, ownership, least privilege, and capacity integrity | FR-001–006 | AC-015 |
| NFR-002 | Must / P | Support Spanish-first UI and English localization | FR-001 | AC-016 |
| NFR-003 | Must / M | Meet accessibility, privacy, reliability, and release expectations | M features | AC-017 |
| FR-015 | Will not / M | Payments, live booking, official handicap, GPS/shot tracking, feeds, advertising, AI swing analysis | — | Out of scope |

All features require security and data minimization appropriate to their data and actions. Specific implementation details await milestone planning and, for data structures, separate review.
