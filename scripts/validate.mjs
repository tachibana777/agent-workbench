import assert from 'node:assert/strict';
import { existsSync, readFileSync, readdirSync } from 'node:fs';
import { join, resolve } from 'node:path';

const root = resolve(import.meta.dirname, '..');
const required = ['README.md', 'LICENSE', 'PROJECT.md', 'SCOPE.md', 'ROADMAP.md', 'STATUS.md', 'DECISIONS.md', 'pyproject.toml', 'workbench', 'docs', 'tests'];
for (const item of required) assert.ok(existsSync(join(root, item)), `missing ${item}`);
const modules = readdirSync(join(root, 'workbench')).filter(name => name.endsWith('.py'));
assert.ok(modules.length >= 8, 'core package is incomplete');
const sourceAudit = readFileSync(join(root, 'docs/research/source-audit.md'), 'utf8');
assert.match(sourceAudit, /Anthropic Skills/);
assert.match(sourceAudit, /No Anthropic skill files or assets are copied/);
assert.match(readFileSync(join(root, 'workbench/router.py'), 'utf8'), /WORKBENCH_MODELS/);
assert.ok(existsSync(join(root, 'tests/test_core.py')), 'core tests are missing');
const adapters = ['claude-code.json', 'cursor.json', 'openai-codex.json', 'gemini-cli.json'];
for (const adapter of adapters) {
  const data = JSON.parse(readFileSync(join(root, 'adapters', adapter), 'utf8'));
  assert.equal(data.status, 'documented-only');
  assert.ok(data.evidence);
}
for (const skill of [
  'skills/engineering/repository-audit/SKILL.md',
  'skills/cybersecurity/security-scope/SKILL.md',
  'skills/documentation/technical-review/SKILL.md',
  'skills/presentation/slide-review/SKILL.md'
]) assert.ok(existsSync(join(root, skill)), `missing domain skill ${skill}`);
console.log(`validated ${required.length} required paths and ${modules.length} Python modules`);
