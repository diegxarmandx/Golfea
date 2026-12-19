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

## Code Simplicity and Maintainability

### 1. Core Philosophy

This project is developed and maintained primarily by a solo software engineer. Prioritize simplicity, readability, maintainability, and development speed over architectural sophistication.

Always implement the simplest solution that fully satisfies the approved requirements.

Every additional line of code, abstraction, dependency, and architectural layer introduces a maintenance cost. Treat unnecessary complexity as a technical defect.

Code should be easy for a single developer to understand, modify, debug, and extend without requiring extensive investigation.

### 2. Engineering Principles

Follow these software engineering principles:

- **KISS (Keep It Simple, Stupid):** Prefer straightforward solutions over unnecessarily sophisticated implementations.
- **YAGNI (You Aren't Gonna Need It):** Do not implement functionality, abstractions, or infrastructure for hypothetical future requirements.
- **DRY (Don't Repeat Yourself):** Avoid duplicating business logic and sources of truth. However, do not introduce premature abstractions simply to eliminate minor code duplication.
- **WET (Write Everything Twice):** Accept limited duplication when it is simpler and clearer than introducing an abstraction prematurely.
- **Rule of Three:** Consider extracting a reusable abstraction when a pattern appears three times and the abstraction provides a meaningful benefit.
- **SOLID:** Apply these principles pragmatically where they improve maintainability. Do not introduce interfaces, inheritance hierarchies, or design patterns solely to demonstrate compliance.
- **Separation of Concerns:** Keep responsibilities clearly separated without creating unnecessary architectural layers.
- **High Cohesion, Low Coupling:** Keep related functionality together and minimize unnecessary dependencies between modules.
- **Principle of Least Astonishment:** Code should behave in predictable ways and follow established project conventions.
- **Fail Fast:** Detect invalid states and configuration errors early, with clear and actionable error messages.

### 3. Code Generation Rules

When implementing a feature:

- Write only the code necessary to satisfy its requirements and acceptance criteria.
- Prefer native language features, framework capabilities, and existing dependencies.
- Prefer composition over inheritance.
- Prefer explicit, readable logic over clever or overly generic implementations.
- Use descriptive names instead of compensating for unclear code with excessive comments.
- Keep functions and components focused on a clear responsibility.
- Avoid excessive indirection and deeply nested logic.
- Avoid unnecessary wrappers, adapters, factories, managers, interfaces, and utility classes.
- Do not create separate files for trivial functionality unless doing so meaningfully improves organization.
- Do not introduce dependencies for functionality that can be implemented clearly with existing tools.
- Avoid excessive boilerplate and repetitive configuration.
- Do not implement multiple alternative solutions when one approved solution is sufficient.
- Remove unused imports, dead code, abandoned implementations, and obsolete configuration.

### 4. Architecture Constraints

Maintain a simple modular monolith unless an approved architectural decision establishes otherwise.

Do not introduce the following without a demonstrated requirement and explicit developer approval:

- Microservices.
- Event-driven infrastructure.
- CQRS.
- Event sourcing.
- Complex dependency injection frameworks.
- Generic repository frameworks.
- Custom ORM abstractions.
- Internal SDKs.
- Unnecessary service layers.
- Complex global state management.
- Custom component frameworks.
- Distributed caching.
- Message brokers and task queues.
- Premature performance optimizations.
- Speculative extensibility mechanisms.

Do not recreate functionality already provided adequately by FastAPI, SQLAlchemy, PostgreSQL, Supabase, React Native, or Expo.

Architectural complexity must be justified by actual requirements, not hypothetical future scale.

### 5. Code Size and Readability

Minimize the amount of code required to deliver each feature without sacrificing correctness, security, or readability.

- Prefer concise implementations over verbose implementations.
- Avoid unnecessarily large files, functions, and components.
- Split code when it improves comprehension, not simply to satisfy arbitrary file-size limits.
- Do not fragment a simple feature across numerous files and architectural layers.
- Avoid excessive comments that merely restate what the code does.
- Document important business rules, architectural decisions, and non-obvious behavior.
- Do not use code golf, obscure syntax, or overly condensed expressions to reduce line counts.

The objective is minimal maintainable code, not the lowest possible number of lines.

### 6. Pragmatic Abstraction

Before introducing an abstraction, evaluate:

1. What existing problem does this abstraction solve?
2. Is the problem currently present?
3. Would a direct implementation be simpler?
4. Does the abstraction reduce overall complexity?
5. Will it make the code easier for a solo developer to maintain?

If the abstraction cannot be justified by a current requirement, do not introduce it.

### 7. Refactoring Discipline

Refactor only when it:

- Removes unnecessary complexity.
- Improves readability.
- Eliminates meaningful duplication.
- Resolves an identified defect.
- Improves testability.
- Supports an approved feature requirement.

Avoid unrelated refactoring, speculative redesigns, and large-scale restructuring during feature implementation.

Preserve existing working behavior and minimize the scope of changes.

### 8. Simplicity Does Not Override Correctness

Code simplicity must never come at the expense of:

- Authentication and authorization.
- Security and privacy.
- Database integrity.
- Transactional consistency.
- Concurrency safety.
- Input validation.
- Appropriate error handling.
- Accessibility.
- Automated testing.
- Approved functional requirements.

Implement these concerns using the simplest reliable approach available.

### 9. Mandatory Complexity Review

Before completing any implementation, review the changes and ask:

- Can this implementation be simplified?
- Is every new file necessary?
- Is every new dependency justified?
- Is every abstraction solving a real problem?
- Are there unnecessary architectural layers?
- Can existing framework functionality replace custom code?
- Is there redundant or unused code?
- Would another developer understand this implementation without extensive explanation?
- Does the implementation introduce functionality outside the approved scope?

Simplify the implementation wherever doing so improves maintainability without compromising correctness.

### 10. Definition of Maintainable Code

An implementation is considered maintainable when it is:

- Simple.
- Readable.
- Predictable.
- Focused.
- Testable.
- Secure.
- Easy to debug.
- Free of unnecessary abstractions.
- Consistent with existing project conventions.
- Proportionate to the complexity of the problem being solved.

**When choosing between two equally correct solutions, always prefer the one with less code, fewer dependencies, fewer architectural layers, and lower maintenance costs.**

Build for today's approved requirements. Extend the architecture when actual requirements justify it.