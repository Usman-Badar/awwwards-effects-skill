# Awwwards Effects — an AI agent skill for award-level web animation

Give your AI coding agent (Claude, Codex, Antigravity/Gemini, Cursor…) a library of **285 Awwwards-style effects** so the websites it builds stop looking like templates.

**What's inside**
- 285 effects in 14 categories: scroll animations (60), hero intros & preloaders (26), 3D (22), sliders (22), navigation menus (21), hover effects (20), cursor/mouse effects (20), WebGL/Three.js (19), page transitions (17), text animations (17), SVG (11), grids (10), physics (10), backgrounds (10)
- 282 visual frame sheets so the agent can *see* each effect's motion before writing code (`assets/visuals/`)
- Deep technical notes per effect: how it works, key code, timings/easings, gotchas (`references/deep/`)
- A techniques cookbook: Lenis + GSAP ScrollTrigger setup, SplitText reveals, cursor lerp, Flip, shaders, page transitions, performance checklist
- A search script: `python3 scripts/find_effect.py magnetic button` → ranked matching effects
- A "whole site" playbook: preloader → hero → scroll moments → micro-interactions → page transitions

## Install

| Agent | Where to put this folder |
|---|---|
| **Claude.ai** | Download `awwwards-effects.zip` → Settings → Capabilities → Skills → Upload (code execution must be on) |
| **Claude Code** | `~/.claude/skills/awwwards-effects/` (all projects) or `<project>/.claude/skills/awwwards-effects/` |
| **Codex CLI** | `~/.codex/skills/awwwards-effects/` |
| **Antigravity** | `~/.gemini/antigravity/skills/awwwards-effects/` or `<project>/.agents/skills/awwwards-effects/` |
| **Anything else** (Cursor, Gemini CLI, Copilot) | Put the folder in your repo and add to the rules file: *"For creative web animation work, read awwwards-effects/SKILL.md first."* |

```bash
git clone https://github.com/Usman-Badar/awwwards-effects-skill ~/.claude/skills/awwwards-effects
```

Then just ask: *"Build me a portfolio landing page with a preloader, smooth scroll and a magnetic cursor."*

Cost when unused: only the skill's name and description (~170 tokens) sit in context; the rest loads on demand.

## Credits & license
The effects studied here are community works by many creative developers, a large share from [Codrops](https://tympanus.net/codrops/). This repo contains **notes, short excerpts and preview frames** for reference and learning — not the original demo source code. All credit for the original effects goes to their authors. If you're an author and want an entry changed or removed, open an issue.

Built with Claude Code. Comments, ideas and requests for new effects are welcome in Issues.
