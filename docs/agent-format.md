# Agent Skill Format

This repo follows the Agent Skills pattern used by skills.sh:

```text
skills/<skill-name>/SKILL.md
skills/<skill-name>/references/
skills/<skill-name>/templates/
```

Required frontmatter:

```yaml
---
name: skill-name
description: Use when concrete trigger conditions apply.
---
```

The description is discovery metadata. It must not summarize the whole workflow, because agents may act from the description instead of loading the full skill.
