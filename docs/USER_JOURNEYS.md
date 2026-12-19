# User journeys

All flows require server-side authorization and clear Spanish-first errors. A golf round is a social event. Course reservation is separately handled by golfers unless a future authorized integration exists.

| Journey | Outcome | Failure and edge cases |
|---|---|---|
| Register and onboard | Authenticated account | Invalid credentials, retry, interrupted onboarding |
| Create/edit profile | Minimal profile saved | Missing display name, unauthorized edit, optional data omitted |
| Discover golfers | Visible golfers filtered | Empty results, hidden profile, blocked user |
| Connect | Connection state updated | Duplicate request, block conflict, stale state |
| Create round | Public/private round scheduled | Invalid time/capacity/course, organizer ownership, reservation disclaimer |
| Find open round | Eligible rounds listed | No results, full/canceled/expired round |
| Join round | Participation confirmed or requested | Full capacity, duplicate join, private access, concurrent last spot |
| Manage participants | Organizer sees and updates authorized participants | Unauthorized organizer, participant left, capacity race |
| Invite golfers | Invite recorded/shared | Invalid recipient, already joined, private access, share cancellation |
| Cancel participation | Spot released | Round canceled, organizer departure, race for spot |
| Receive notification | Relevant in-app item visible | Duplicate event, stale item, privacy leakage |
| Discover courses | Course details visible | Empty directory, incomplete/uncertain data |
| Block/report | Safety action recorded | Self-report/block, duplicate report, abuse of reporting, admin access |

The overnight prototype implements registration/profile, course discovery, public round creation/discovery, direct join/leave, and upcoming rounds. Other journeys are commercial MVP or future scope. Reservation details are not inferred from round state.
