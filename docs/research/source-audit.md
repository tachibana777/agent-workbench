# Source audit

Audit date: 2026-12-15

## Cursor pstack

- Source: https://github.com/cursor/plugins/tree/main/pstack
- Classification: reference / potential ADOPT for workflow ideas; no files imported in 0.1.
- License: MIT, with attribution required.
- Findings: plugin metadata declares skills and agents; README documents Cursor-specific setup, generated harness trees, model configuration, and workflow playbooks. Cursor-only automations must not be presented as universal runtime features.

## Superpowers

- Source: https://github.com/obra/superpowers
- Classification: reference / potential ADOPT for TDD, debugging, planning, and review workflows; no files imported in 0.1.
- License: MIT, with attribution required.
- Findings: repository exposes skills, tests, scripts, and adapters for multiple agent hosts. Its workflow concepts informed the separation of planning, implementation, verification, and finish checks.

## Anthropic Skills

- Source: https://github.com/anthropics/skills
- Classification: EXCLUDED from redistribution.
- License: each skill's published license states that materials may not be retained, copied, or distributed outside the permitted agreement.
- Findings: use as a discovery reference only. No Anthropic skill files or assets are copied into this repository.

## Additional source policy

Future imports require a source URL, commit/version, license file, attribution record, dependency review, and a local verification test before classification as ADOPT, CUSTOMIZE, or EXTEND.
