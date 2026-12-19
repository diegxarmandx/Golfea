# Changelog

Changes are recorded under an Unreleased heading until a release is approved.

## Unreleased
- M1 verification complete: founder corrected Docker Desktop port binding; ports 54321–54324 confirmed on IPv4/IPv6 loopback, all required service and database checks passed again, and local stack stopped.
- M1 final validation: Docker Engine, Supabase service health, SQLAlchemy SELECT 1, API health, mobile render/iOS export and all six automated tests passed. Initial wildcard port binding was identified; corrected and revalidated in the subsequent check.
- M1: added Expo SDK 58 scaffold with Expo Router, Spanish placeholder, StyleSheet tokens, public environment configuration, npm lockfile, linting, formatting, TypeScript checks and Jest smoke test.
- M1: added Python 3.13 FastAPI scaffold with versioned process health, SQLAlchemy connectivity check, Pydantic settings, CORS and safe initial errors, uv lockfile, Ruff and Pytest.
- M1: initialized local Supabase configuration and documented the founder-approved tooling decisions, local workflow and physical device configuration. Initial Docker prerequisite was subsequently resolved and Supabase validated.
- Established Phase 0 product, architecture, security, testing, roadmap, and governance documentation.
- No application behavior or infrastructure was implemented.
