# User roles

MVP roles are guest, registered golfer, round organizer (a registered golfer with round-specific authority), and platform administrator. Instructor and course representative roles are future roles. Role privileges must be enforced server-side and scoped to resources.

| Capability | Guest | Golfer | Organizer | Instructor (future) | Course representative (future) | Administrator |
|---|---|---|---|---|---|---|
| Browse public course directory | Read | Read | Read | Read | Read | Manage |
| Manage own profile | — | Yes | Yes | Future | Future | Limited support access |
| Discover golfers / connect | — | MVP | MVP | Future | — | Moderation only |
| Create/join public round | — | Yes | Yes | Future | — | Moderation only |
| Manage own round/participants | — | — | Yes | — | — | Moderation only |
| Private rounds/invitations | — | MVP | MVP | — | — | Moderation only |
| Course business data | — | — | — | — | Future own listing | Future |
| Reports and blocks | — | Submit | Submit | Future | — | Review reports |

Administrator access is narrow, logged, and used for moderation. No broad content access is assumed. Detailed admin permissions are a founder decision (Q-012). Organizers retain only round-scoped powers and cannot verify course reservations.
