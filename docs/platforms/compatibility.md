# Platform compatibility

The registry is intentionally evidence-based. `documented-only` means the adapter boundary is recorded but no executable platform integration test has passed in this environment.

| Platform | Status | Evidence boundary |
|---|---|---|
| Claude Code | documented-only | manifest in `adapters/claude-code.json` |
| Cursor | documented-only | manifest in `adapters/cursor.json` |
| OpenAI Codex | documented-only | manifest in `adapters/openai-codex.json` |
| Gemini CLI | documented-only | manifest in `adapters/gemini-cli.json` |

No platform is marked supported until an adapter test demonstrates installation, invocation, output capture, and failure handling on that platform.
