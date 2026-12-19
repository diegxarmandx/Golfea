# Codex instructions

## Project
Build a Spanish-first golf scheduling community for Puerto Rico. Read the relevant files in `docs/` before work. `PRODUCT_REQUIREMENTS.md`, `MVP_SCOPE.md`, `DECISIONS.md`, and `OPEN_QUESTIONS.md` are the product and architecture references. Keep the overnight local prototype, commercial community MVP, and future platform distinct.

## Routing
| Work | Model role |
|---|---|
| Product and high-level architecture decisions | Founder and ChatGPT |
| Repository investigation, routine documentation, mechanical tasks | Luna Low |
| Feature architecture, implementation planning, database schema and migration planning | Astra Pro |
| Repository scaffolding, backend and migration implementation | Sol High |
| Frontend/UI, authentication, authorization, security-sensitive implementation | Sol Extra High |
| Formal testing and validation | Sol Medium |
| Code review | Sol High; Sol Extra High for complex or security-sensitive work |

These names are routing roles. Use an available equivalent when needed. Model routing does not grant product approval.

## Working rules
- Inspect Git status and preserve existing work. Work only within the founder-approved scope and milestone.
- Obtain founder approval before significant architecture changes, new features, scope expansion, detailed schema implementation, shared-environment migrations, commits, pushes, external resources, infrastructure, or financial commitments.
- Keep FastAPI as domain API and authorization authority. Supabase Auth owns identity and Supabase Storage serves authorized files. Restrict direct client access to application tables. Use least privilege, server-side ownership checks, suitable RLS and storage policies.
- Supabase CLI SQL is the sole migration authority. Do not add Alembic migrations.
- Never store secrets in the repository or expose privileged credentials to mobile clients.
- Add security, authorization, data minimization, and ownership checks with each applicable feature. Do not defer these foundations to M11.
- Do not claim a feature complete without validating its acceptance criteria. Label work planned, in progress, mocked, implemented, verified, blocked, or deferred.
- Update `docs/PROGRESS.md`, `docs/CHANGELOG.md`, relevant docs, decisions, and questions as work proceeds. Record handoff and validation evidence.
- Keep changes practical for a solo founder. Avoid premature abstractions, scope creep, and unnecessary enterprise processes.
- Consult relevant product and technical documents before implementation. Preserve Spanish-first UX and English localization support.
- A golf round is a social scheduling event. It is not a tee-time reservation. Never imply a course booking is verified without an authorized verification source.

## Definition of done
The approved acceptance criteria pass; authorization and failure cases are checked; changes are reviewed; documentation and progress are updated; unverified behavior and limitations are stated. No functionality is called production-ready without appropriate validation.
