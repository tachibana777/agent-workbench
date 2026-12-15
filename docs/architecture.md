# Architecture

```text
objective -> classifier -> planner -> router -> executor (adapter-owned)
                                      |             |
                                      +-> verifier <-+
checkpoint manager persists phase, evidence, and next action
```

The `workbench` package owns portable contracts and deterministic preparation. Provider adapters, when added, must implement an explicit boundary and expose their verification status. The core does not make network calls or execute arbitrary user-supplied commands.

## Contracts

- `Task`: objective, domain, complexity, capabilities.
- `Plan`: phases, acceptance criteria, and risks.
- `Route`: role, provider, optional model, reason, and verification flag.
- `VerificationResult`: named check with pass/fail evidence.
