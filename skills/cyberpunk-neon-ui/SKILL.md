---
name: cyberpunk-neon-ui
description: Design, build, or critique cinematic futuristic interfaces with cyberpunk neon, Tokyo night photography, daylight science fiction, industrial brutalism, or tactile retrofuturism. Use when a frontend or desktop brief calls for these aesthetics, or to refine an existing interface in this style.
---

# Cyberpunk Neon UI

Focus on frontend art direction, layout, interaction, accessibility, and the rendered experience. Give the product the visual logic of a real place or instrument. Build the composition around what someone needs to notice, understand, or do. Use structure, contrast, and material to give the interface character, even with all decorative effects disabled.

## Set the direction

1. Read the brief and inspect the target surface, current design tokens, components, representative data, and available assets. Consult relevant existing notes such as `PRODUCT.md` and `DESIGN.md`, then check the rendered UI for how those decisions appear in practice. Carry forward the product's visual identity and interaction conventions where the brief calls for continuity.
2. Pick a lead reference from [Cinematography and art direction](references/cinematography.md) that fits the product. Mix references freely where each contributes something specific, such as Andor for material, Tokyo for color, and Blade Runner for instrument behavior. For a small edit, carry the direction through the existing design system without expanding the scope.
3. Before building a new surface, name the visitor's first job and settle on the layout, type, materials, and lighting that support it. A launch or gallery can stage a bold first impression. A tool or reading surface uses the same visual vocabulary at a density and intensity suited to repeated use. Choose daylight, twilight, or night, and give each theme its own lighting when more than one is in scope. If the concept would fit an unrelated product after swapping the name, give its focal point something specific to this product. Keep the direction in working context unless the user asks for documentation.

## Build the interface

- Stage the first view like a frame. Give the product's most distinctive subject room, whether that's a place, a real interaction, or the artifact itself. Use alignment, crop, or a single offset to create tension, then vary density where the content calls for it. Lay out navigation, controls, and data in familiar reading order. Use dividers and shared edges where they clarify relationships.
- Treat light like a practical fixture. Let neon be vivid when the scene calls for it. A bright hero, data trace, or instrument can give the page energy. Leave breathing room around it and let supporting lights sit at lower intensity. Keep text and controls crisp, and give status colors distinct meanings with text or a clear symbol.
- Make the material legible at a glance. Use a seam, a hard edge, a recessed field, or one carefully placed texture to suggest how a surface is made. Let transparent, beveled, or chamfered treatments earn their place on a specific component. Keep clipped geometry on a decorative layer so focus rings and content remain intact.
- Carry the voice through typography and copy. Choose a readable text face, a deliberate display treatment where the content calls for it, and tabular figures for comparison. Use monospaced type for measurements or identifiers. Keep words grounded in the product. A number should count something, a status should report something, and an action should name what it does.
- Use a local glow gradient or a lightly tinted glass surface when the reference gives it a reason. A sign can spill light across a facade, or a translucent player can sit over its artwork. Keep repeated work areas calm and readable. Edit out faux telemetry, decorative kanji, persistent scanlines, and idle glitches that add noise. Use motion to explain a change or acknowledge input. Keep sound opt-in when the brief calls for it.
- Use Canvas, p5.js, Three.js, or WebGL when depth, plotted data, or a deliberate atmospheric detail serves the surface. Start with the lightest viable technique. Keep the workflow independent of decorative rendering and test its cost. See [Optional graphics and motion](references/graphics.md) before adding a rendering loop or graphics dependency.
- Preserve the app's real behavior. Reuse native or established accessible controls. Design the states the workflow can enter, including failure and recovery where relevant. Keep semantic content and focus clear even without imagery, motion, or color.

Consult [Implementation patterns](references/implementation.md) for tokens, fonts, and component implementation. Follow the established stack in existing projects. Use the architecture notes only when a new project lacks a stack and the brief needs that decision.

## Verify and refine

Use [Visual and interaction review](references/review.md) to inspect an actual render at representative wide and narrow sizes, then exercise the changed path with keyboard and pointer where available. Look for a clear first read, consistent material and lighting, legible states, and a natural mobile reading order. Fix the issues you find within scope. In the handoff, name the design direction, what changed, and what you verified. Call out checks that the available environment prevented.
