# Cyberpunk Neon UI

A reusable frontend design skill for **Codex CLI** and **Claude Code**. It brings cinematic framing, expressive neon, daylight palettes, and tactile surfaces to working interfaces. Draw on Tokyo after dark or combine ideas from the film and television references for an industrial console, a neon editorial page, or a retrofuturist archive.

The [skill](skills/cyberpunk-neon-ui/SKILL.md) works with an existing stack, including React, Svelte, Astro, and Avalonia. It has no runtime dependencies. It includes [cinematography research](skills/cyberpunk-neon-ui/references/cinematography.md), [implementation patterns](skills/cyberpunk-neon-ui/references/implementation.md), an [Astro and Svelte site blueprint](skills/cyberpunk-neon-ui/references/astro-svelte-site.md), a [React SPA blueprint](skills/cyberpunk-neon-ui/references/react-spa-blueprint.md), [web quality gates](skills/cyberpunk-neon-ui/references/web-quality-gates.md), a [desktop apps guide](skills/cyberpunk-neon-ui/references/desktop-apps.md), a [graphics guide](skills/cyberpunk-neon-ui/references/graphics.md), and a [rendered review workflow](skills/cyberpunk-neon-ui/references/review.md). The graphics guide helps agents decide when a still or CSS is enough and when Canvas 2D, p5.js, Three.js, or WebGL can earn a place in the UI.

Start with [cinematography and art direction](skills/cyberpunk-neon-ui/references/cinematography.md) for the look and atmosphere of original designs. Once that direction is clear, the optional [rendered gallery](skills/cyberpunk-neon-ui/references/gallery.md) can help resolve layout questions and [eight presets](skills/cyberpunk-neon-ui/references/presets.md) can fill gaps in color, type, or spacing. Short guides cover [website content order](skills/cyberpunk-neon-ui/references/sites.md) and [application workflows](skills/cyberpunk-neon-ui/references/apps.md).

## Install

Run this from the project where you want to use the skill. remove `--global` to install it for 1 project , keep it to install on all your projects. [Vercel skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)

```sh
npx skills add igal-abachi-dev/cyberpunk-neon-ui --skill cyberpunk-neon-ui --agent codex claude-code --copy --global
```

If you've already cloned the repository, you can use the clone's absolute path as the source instead. For manual installation, copy the complete `skills/cyberpunk-neon-ui/` folder to the location below that matches your agent and scope. Open or restart the agent from your project after installing.

| Agent | Project install | Personal install | Invoke |
| --- | --- | --- | --- |
| Codex CLI | `.agents/skills/cyberpunk-neon-ui/` | `~/.agents/skills/cyberpunk-neon-ui/` | `$cyberpunk-neon-ui` |
| Claude Code | `.claude/skills/cyberpunk-neon-ui/` | `~/.claude/skills/cyberpunk-neon-ui/` | `/cyberpunk-neon-ui` |

Both agents can also select the skill from the brief. [Agent Skills specification](https://agentskills.io/specification) · [Codex skills](https://developers.openai.com/codex/skills) · [Claude Code skills](https://code.claude.com/docs/en/skills)

### Update from an older version

Use the same scope you installed with: add `--global` (or `-g`) for a personal install, and leave it out for a project install. Run project commands from the project folder.

1. **Check what you have.** `npx skills list` shows project installs, and `npx skills list -g` shows personal ones. If you edited the installed copy, back it up first, because updating replaces it.
2. **Update in place.** This is the quickest route:

   ```sh
   npx skills update cyberpunk-neon-ui        # project install
   npx skills update cyberpunk-neon-ui -g     # personal install
   ```

   `npx skills check` shows whether a newer version exists without changing anything.
3. **If the update doesn't pick it up, reinstall cleanly.** This also applies if you copied the folder by hand, or installed with a different tool, so the CLI has no record of it. Remove the old copy, then run the install command from above again with the same flags:

   ```sh
   npx skills remove cyberpunk-neon-ui --agent codex claude-code           # project install
   npx skills remove cyberpunk-neon-ui --agent codex claude-code --global  # personal install
   npx skills add igal-abachi-dev/cyberpunk-neon-ui --skill cyberpunk-neon-ui --agent codex claude-code --copy [--global]
   ```
4. **Manual copies.** Delete the whole old `cyberpunk-neon-ui/` folder at the path in the table, then copy the new `skills/cyberpunk-neon-ui/` folder in. Don't paste it over the old one, because a file that was renamed or removed in the new version would stay behind and the agent could still read it.
5. **Restart the agent** from your project. Skills are loaded at startup, so a running session keeps the old version. Then check that the new version is active by invoking the skill (`$cyberpunk-neon-ui` or `/cyberpunk-neon-ui`).

If you have both a project install and a personal install, update both, or remove the one you don't want. Which copy an agent prefers when both exist can differ, and you don't want to keep running the old version by mistake.

## Try it

```text
$cyberpunk-neon-ui Redesign the programme page as a Tokyo cinema after rain.
Use our actual schedule, keep booking easy to find, and check the narrow layout.
```

```text
/cyberpunk-neon-ui Give our operations dashboard a tactile, industrial look.
Make the active incident easy to spot, keep the dense table readable, and preserve keyboard navigation.
```

```text
I'm Ren Okafor-Sato, a night street photographer (Tokyo, Osaka and Lagos, mostly after rain, neon and wet pavement). I need a personal portfolio site. Cyberpunk and cinematic, but it should still feel like a working photographer's site, not a game UI. It needs a strong first screen, six selected series (each with a title, city, year, number of frames and a one-line note), a short about section, how I work with clients, a way to book a commission (a simple enquiry form with date, project type and message that validates and shows a clear confirmation), and a link to my print shop. I don't have final photos yet, so draw stand-in artwork with CSS or SVG. 
```

```text
I need a landing page for ColdLine, a SaaS that monitors temperature for pharmacy and vaccine cold chains (sensors in fridges and trucks, alerts when a shipment goes out of range, audit-ready reports). The buyers are logistics and pharmacy operations managers, so it has to feel serious and trustworthy and a bit cinematic and futuristic, not like a startup template. It needs a hero with a clear demo-request action, a live-looking product preview (a monitoring view of a few shipments, one of them out of range) that actually responds when I click a shipment, a how-it-works section, pricing with three tiers and a monthly/annual switch, a few FAQs, and a demo-request form with validation and a confirmation state.
```


```text
Build an online store for Verdant Lab, which sells compact hydroponic planters and sensor kits for apartments. Eight products, for example a 6-pod countertop planter, a window-mounted tower, a pH/EC probe kit, a grow-light panel, a nutrient set and a seed-pod subscription. I want a bright daylight sci-fi lab look, not a dark hacker site: cinematic and futuristic but fresh and trustworthy. It needs a product grid with filters (category and price) and sorting, a product detail view with options that change the price, a working cart (add, change quantity, remove, subtotal and a free-shipping threshold message) and a checkout form with validation. No real payment.
```

if you want to test design only without website build , add at the end:
```text
No external images, fonts or CDNs. One self-contained index.html, no build step, and it must work well on a phone.
```

## Optional checks

From the repository root, run the Python 3 standard-library tests for palette contrast, starter tables, local links, gallery assets, and [Codex metadata](skills/cyberpunk-neon-ui/agents/openai.yaml).

```sh
python -B -m unittest discover -s tests -v
```

The tests check solid color pairs. For web projects, [scan source files](skills/cyberpunk-neon-ui/references/review.md#optional-source-check) for hardcoded colors, possible contrast or target size issues, and unnamed controls with Python 3.9+. Inspect the actual render for contrast over imagery, gradients, or transparency. Projects with Playwright can also [capture a local preview](skills/cyberpunk-neon-ui/references/review.md#optional-local-capture).

## ImageGen prompt

This prompt is an example of how to specify framing, materials, and practical light for a Tokyo night image.

> Create one original cinematic photographic still for the right-hand image column of a refined film-programme website. Landscape 4:3 composition. A small Tokyo neighborhood cinema side entrance off a narrow service alley after rain, eye-level shot on a 35mm lens. A single human silhouette in charcoal coat seen from behind near a narrow doorway, slightly right of center. Strong architectural framing: oversized, dark, board-formed concrete pier on left, ribbed metal shutter and conduit on right, wet black pavement at bottom. A narrow pale amber practical light strip and warm light spilling from the doorway, restrained cool-white fluorescent spill deeper in the lane, wet pavement reflects only those plausible light sources. Colors almost monochrome graphite, washed steel and muted sodium amber. Rich but readable shadows, subtle analog grain, photoreal unposed texture, natural optics, realistic scale and asymmetry. No readable text, no logos, no emblems, no graphics, no dominant violet, no futuristic skyline, no fog wall. Framing must read well with a centered 4:3-to-square crop. Museum-programme quality contemporary location photograph with atmospheric noir restraint.
