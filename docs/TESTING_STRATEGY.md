# Testing strategy

Test each feature as it is built. Security and ownership are part of acceptance, not a later test phase.

| Layer | Tools / focus |
|---|---|
| Backend unit | Pytest; domain validation and state transitions |
| API/integration | Pytest against isolated test database; authentication and authorization |
| Database | Constraints, migration checks, seed data, concurrency and capacity |
| Mobile | Jest and React Native Testing Library; forms, navigation, states, accessibility |
| End to end | Maestro or suitable mobile E2E; primary two-golfer journey |
| Regression | Critical user journeys and privacy boundaries |

Prototype gates: two accounts authenticate; profile ownership holds; course discovery works; round creation and discovery work; join/leave behaves correctly; duplicate and over-capacity participation fail; concurrent final-spot attempts have one winner; both participants see the upcoming round; scheduled round is not presented as a reservation. Use synthetic test data. CI and release gates are future setup. A feature is done only when its acceptance criteria pass and limitations are recorded.
