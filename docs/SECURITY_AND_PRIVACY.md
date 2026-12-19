# Security and privacy

Security is built alongside each feature. M11 consolidates platform-wide privacy, moderation, reports, blocks, and administration; it is not the first security milestone.

| Area | Requirement |
|---|---|
| Identity | Supabase Auth; verify tokens server-side; safe session handling |
| Authorization | FastAPI checks resource ownership and role on every operation; deny by default |
| Database | Least-privilege backend role; restricted client grants; suitable RLS defense in depth |
| Storage | Private by default; policies restrict owner/path; validate size, type, ownership |
| Secrets | Environment/secret manager; never commit secrets or embed privileged keys in mobile |
| Privacy | Minimize profile data; clear visibility controls; protect availability and private rounds |
| Abuse | Rate limits, block/report workflows, restricted audited moderation access |
| Data lifecycle | Account deletion and retention rules to be reviewed and implemented |
| Operations | Redact logs, patch dependencies, separate environments, protect backups |

Apply controls in every milestone. Test unauthenticated access, cross-user reads/edits, private round access, storage policy bypass, capacity races, and admin privilege boundaries. Do not claim legal compliance. Professional review is required for age eligibility, privacy notices, deletion/retention, moderation, and applicable Puerto Rico/US requirements. See `OPEN_QUESTIONS.md`.
