# Skill Chaining Map

- `prompt-injection-defense` -> `agent-tool-access-policy`, `mcp-security-review`, `vibe-check`
- `ai-guardrails-design` -> `ai-workflow-safety-map`, `agent-tool-access-policy`, `ai-governance-policy`
- `shadow-ai-detection` -> `ai-governance-policy`, `ai-guardrails-design`, `vibe-check`
- `ai-workflow-safety-map` -> `ai-guardrails-design`, `prompt-injection-defense`, `agent-tool-access-policy`
- `agent-tool-access-policy` -> `mcp-security-review`, `ai-guardrails-design`, `prompt-injection-defense`
- `mcp-security-review` -> `agent-tool-access-policy`, `prompt-injection-defense`, `vibe-check`
- `ai-governance-policy` -> `shadow-ai-detection`, `ai-guardrails-design`, `ai-workflow-safety-map`
- `vibe-check` -> `ai-workflow-safety-map`, `prompt-injection-defense`, `ai-governance-policy`
