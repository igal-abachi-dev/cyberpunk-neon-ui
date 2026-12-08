# Cyberpunk Neon UI

A reusable frontend design skill for **Codex CLI** and **Claude Code**. It brings cinematic framing, expressive neon, daylight palettes, and tactile surfaces to working interfaces. Draw on Tokyo after dark or combine ideas from the film and television references for an industrial console, a neon editorial page, or a retrofuturist archive.

The [skill](skills/cyberpunk-neon-ui/SKILL.md) works with an existing stack, including React, Svelte, Astro, and Avalonia. It has no runtime dependencies. It includes [cinematography research](skills/cyberpunk-neon-ui/references/cinematography.md), [implementation patterns](skills/cyberpunk-neon-ui/references/implementation.md), a [graphics guide](skills/cyberpunk-neon-ui/references/graphics.md), and a [rendered review workflow](skills/cyberpunk-neon-ui/references/review.md). The graphics guide helps agents decide when a still or CSS is enough and when Canvas 2D, p5.js, Three.js, or WebGL can earn a place in the UI.

## Install

Run this from the project where you want to use the skill. Add `--global` to install it for all your projects. [Vercel skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)

```sh
npx skills add igal-abachi-dev/cyberpunk-neon-ui --skill cyberpunk-neon-ui --agent codex claude-code --copy
```

If you've already cloned the repository, you can use the clone's absolute path as the source instead. For manual installation, copy the complete `skills/cyberpunk-neon-ui/` folder to the location below that matches your agent and scope. Open or restart the agent from your project after installing.

| Agent | Project install | Personal install | Invoke |
| --- | --- | --- | --- |
| Codex CLI | `.agents/skills/cyberpunk-neon-ui/` | `~/.agents/skills/cyberpunk-neon-ui/` | `$cyberpunk-neon-ui` |
| Claude Code | `.claude/skills/cyberpunk-neon-ui/` | `~/.claude/skills/cyberpunk-neon-ui/` | `/cyberpunk-neon-ui` |

Both agents can also select the skill from the brief. [Agent Skills specification](https://agentskills.io/specification) · [Codex skills](https://developers.openai.com/codex/skills) · [Claude Code skills](https://code.claude.com/docs/en/skills)

## Try it

```text
$cyberpunk-neon-ui Redesign the programme page as a Tokyo cinema after rain.
Use our actual schedule, keep booking easy to find, and check the narrow layout.
```

```text
/cyberpunk-neon-ui Give our operations dashboard a tactile, industrial look.
Make the active incident easy to spot, keep the dense table readable, and preserve keyboard navigation.
```

## ImageGen prompt

This prompt is an example of how to specify framing, materials, and practical light for a Tokyo night image.

> Create one original cinematic photographic still for the right-hand image column of a refined film-programme website. Landscape 4:3 composition. A small Tokyo neighborhood cinema side entrance off a narrow service alley after rain, eye-level shot on a 35mm lens. A single human silhouette in charcoal coat seen from behind near a narrow doorway, slightly right of center. Strong architectural framing: oversized, dark, board-formed concrete pier on left, ribbed metal shutter and conduit on right, wet black pavement at bottom. A narrow pale amber practical light strip and warm light spilling from the doorway, restrained cool-white fluorescent spill deeper in the lane, wet pavement reflects only those plausible light sources. Colors almost monochrome graphite, washed steel and muted sodium amber. Rich but readable shadows, subtle analog grain, photoreal unposed texture, natural optics, realistic scale and asymmetry. No readable text, no logos, no emblems, no graphics, no dominant violet, no futuristic skyline, no fog wall. Framing must read well with a centered 4:3-to-square crop. Museum-programme quality contemporary location photograph with atmospheric noir restraint.
