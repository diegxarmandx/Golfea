# Acceptance criteria

| ID | Given / When | Then |
|---|---|---|
| AC-001 | A new user provides valid registration details | Account is created; invalid or duplicate details receive safe errors |
| AC-002 | An authenticated golfer saves a display name | Profile is available to its owner; another user cannot edit it |
| AC-003 | A golfer opens course discovery | Seeded courses and details appear; empty results have a useful state |
| AC-004 | An organizer selects a course and valid future schedule | A public social round is created and discoverable; UI says no course reservation is made |
| AC-005 | An eligible golfer joins or leaves | Participation updates once; duplicate, full, canceled, and unauthorized actions fail safely |
| AC-006 | A confirmed participant opens upcoming rounds | The scheduled round appears to both organizer and participant |
| AC-007 | A golfer updates optional preferences and searches | Results honor visibility and filters; empty results are handled |
| AC-008 | A golfer connects to another | Connection state is consistent; duplicate and blocked interactions are handled |
| AC-009 | Organizer creates private round/invites | Only authorized invitees can view or act; unauthorized access is denied |
| AC-010 | Organizer reviews a join request | Allowed transitions preserve capacity; invalid transitions fail |
| AC-011 | User manages availability/notifications | Only authorized user sees private data and notifications |
| AC-012 | User blocks or reports another | Safety record is created; blocked interactions are denied; admin access is restricted |
| AC-013 | User shares an invitation | Share content identifies the round and does not imply a reservation |
| AC-014 | Round is created or reservation status changes | Round and reservation remain distinct; only authorized future source can verify |
| AC-015 | Any protected API/storage action is attempted | Unauthenticated, cross-owner, least-privilege, and concurrency checks hold |
| AC-016 | User selects Spanish or English | Core flows display localized text and support diacritics |
| AC-017 | Commercial release candidate is tested | Accessibility, privacy, errors, deletion, abuse controls, and regressions meet approved thresholds |

Prototype critical test: two distinct accounts complete AC-001–006. Concurrent attempts for one remaining spot yield at most one confirmed participant. An elapsed or scheduled round is never counted as evidence of actual attendance. Thresholds for commercial launch require founder review.
