# Decisions

## 2026-12-15 — dependency-free core

Use Python standard-library modules only for the first release slice. This keeps installation portable and makes the core testable without a package registry or provider credentials.

## 2026-12-15 — license-safe source integration

Record pstack and Superpowers as MIT research references, but do not copy third-party implementation files yet. Anthropic Skills are excluded from redistribution because their published skill license prohibits retaining, copying, or distributing the materials.

## 2026-12-15 — runtime model discovery

Model names must come from `WORKBENCH_MODELS` JSON configuration. The core reports `verified: false` when no runtime model is configured and never fabricates a provider/model combination.
