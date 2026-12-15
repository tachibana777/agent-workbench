# Tachibana Agent Workbench

An open-source, provider-neutral collection of AI agent skills, workflows, and tools for software engineering, security testing, technical documentation, and presentation development.

## Initial core

The `workbench` Python package provides deterministic task classification, bounded planning, runtime-configured model routing, Python-tree syntax verification, and resumable checkpoints. It makes no provider calls and never invents model identifiers.

```powershell
$env:PYTHONPATH = (Get-Location).Path
python -m workbench.cli "build and test a secure API"
node scripts/validate.mjs
```

Configure discoverable models with JSON only when the runtime provides them:

```powershell
$env:WORKBENCH_MODELS = '{"local":["configured-model"]}'
```

See [PROJECT.md](PROJECT.md), [docs/architecture.md](docs/architecture.md), and [docs/research/source-audit.md](docs/research/source-audit.md) for scope, design, and licensing evidence.
