# VibeSec Advisory Skills

A small, public, Superpowers-style Agent Skills repo for AI workflow governance, guardrails, and safer automation.

Public repo:

```text
https://github.com/vibesec-advisory/skills
```

This month-one pack intentionally contains **8 skills only**. Quality beats quantity.

## Skills

| Skill | Use when |
|---|---|
| `prompt-injection-defense` | Use when reviewing an AI workflow, agent, RAG system, document pipeline, email workflow, browser task, or tool-using assistant that may consume untrusted content before it acts, summarizes, sends, retrieves, or exposes data. |
| `ai-guardrails-design` | Use when designing practical guardrails for an AI workflow, assistant, automation, or agent before rollout, especially where data boundaries, approval gates, tool permissions, logging, escalation, and failure handling are unclear. |
| `shadow-ai-detection` | Use when an organization needs to discover unsanctioned, unmanaged, or poorly governed AI tool usage without turning the effort into employee surveillance, blame, or compliance theater. |
| `ai-workflow-safety-map` | Use when turning an AI workflow idea or current AI usage into a reviewable map of steps, inputs, outputs, data boundaries, prompt injection exposure, tool actions, approval gates, failure modes, owners, and metrics. |
| `agent-tool-access-policy` | Use when deciding what an AI agent, assistant, automation, connector, MCP server, browser session, or workflow tool may read, write, send, delete, execute, approve, or trigger before granting access. |
| `mcp-security-review` | Use when reviewing an MCP server, MCP tool, connector, local bridge, hosted integration, or agent tool catalog before connecting it to an assistant, granting credentials, or allowing read/write actions. |
| `ai-governance-policy` | Use when drafting or revising a practical organization AI usage policy, team playbook, or governance standard that needs clear allowed uses, blocked uses, data rules, approval gates, tool rules, and escalation paths. |
| `vibe-check` | Use when a user needs a fast preflight review of an AI output, workflow, prompt, automation idea, agent action, policy draft, or tool proposal for safety, quality, bias, business risk, and obvious governance gaps before wider use. |

## Install

The repo is public and installable. Treat it as a draft skill pack until external audit providers return Pass or Low Risk:

```bash
DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx --yes skills add vibesec-advisory/skills --list
DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx --yes skills add vibesec-advisory/skills --skill prompt-injection-defense
```

## Local validation

```bash
python3 scripts/build_downloads.py
python3 evals/run_static_quality_checks.py
```

## Publish gate

Do not publish or promote until:

1. Static checks pass locally.
2. Download ZIPs build cleanly.
3. Clean-session activation evals pass for natural, explicit, pressure, and near-miss prompts.
4. Self-audit finds no hidden tool injection, exfiltration, credential, unsafe automation, or untrusted-URL-as-instruction pattern.
5. Gen Agent Trust Hub, Socket, and Snyk return Pass or Low Risk.

If any scanner returns Warn or Fail, fix and re-audit before publishing.
