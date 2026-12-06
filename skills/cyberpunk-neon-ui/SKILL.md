---
name: cyberpunk-neon-ui
description: Design, build, or critique cinematic futuristic interfaces with restrained neon, Tokyo night photography, industrial brutalism, or tactile retrofuturism. Use when a frontend or desktop brief explicitly calls for these aesthetics, or to refine an existing interface in this style.
---

# Cyberpunk Neon UI

Give the product the visual logic of a real place or instrument. Build the composition around what someone needs to notice, understand, or do. Use structure, contrast, and material to give the interface character, even with all decorative effects disabled.

## Set the direction

1. Read the brief and inspect the target surface, current design tokens, components, representative data, and available assets. Decide which content or action owns the first view. Carry forward the product's visual identity and interaction conventions where the brief calls for continuity.
2. Choose one visual direction from [Cinematography and art direction](references/cinematography.md). For an open-ended brief, settle on a reference for composition, a material or lighting cue, and a device the product actually needs. For a small edit, carry this through the existing design system without expanding the scope.
3. Before building a new surface, settle on its layout hierarchy, spacing rhythm, type roles, surface values, and a light source. For example, an event programme could pair one wide still with a compact date rail and an amber highlight on the selected date. A dispatch tool could use graphite surfaces, concise rows, and a white focus ring with amber reserved for time-sensitive work. Keep the direction in working context unless the user asks for a design document.

## Build the interface

- Stage the first view like a frame. Give the primary subject room. Use alignment, crop, or a single offset to create tension, then vary density where the content calls for it. Lay out navigation, controls, and data in familiar reading order. Use dividers and shared edges where they clarify relationships.
- Treat light like a practical fixture. Most of the UI lives in readable tonal steps. Give saturated color a job such as identifying the current selection, illuminating a single piece of art, or signaling a real state. Put any bloom behind the emitter, away from type and icons. Reserve warning and error treatments for their actual meaning and pair them with text or a clear symbol.
- Make the material legible at a glance. Use a seam, a hard edge, a recessed field, or one carefully placed texture to suggest how a surface is made. Let transparent, beveled, or chamfered treatments earn their place on a specific component. Keep clipped geometry on a decorative layer so focus rings and content remain intact.
- Carry the voice through typography and copy. Choose a readable text face, a deliberate display treatment where the content calls for it, and tabular figures for comparison. Use monospaced type for measurements or identifiers. Keep words grounded in the product. A number should count something, a status should report something, and an action should name what it does.
- Keep effects accountable. Prefer a specific image with believable lighting or a quiet functional surface. Remove generic glow gradients, nested glass cards, faux telemetry, decorative kanji, persistent scanlines, and idle glitches when they add visual noise. Use motion to explain a change or acknowledge input. Keep sound opt-in when the brief calls for it.
- Use Canvas, p5.js, Three.js, or WebGL when depth, plotted data, or a deliberate atmospheric detail serves the surface. Start with the lightest viable technique. Keep the workflow independent of decorative rendering and test its cost. See [Optional graphics and motion](references/graphics.md) before adding a rendering loop or graphics dependency.
- Preserve the app's real behavior. Reuse native or established accessible controls. Design the states the workflow can enter, including failure and recovery where relevant. Keep semantic content and focus clear even without imagery, motion, or color.

Consult [Implementation patterns](references/implementation.md) for tokens, fonts, web and Avalonia integration, and how to choose headless primitives when a new React or Svelte project needs them. Reuse established project components where they fit.

## Verify and refine

Use [Visual and interaction review](references/review.md) to inspect an actual render at representative wide and narrow sizes, then exercise the changed path with keyboard and pointer where available. Look for a clear first read, consistent material and lighting, legible states, and a natural mobile reading order. Fix the issues you find within scope. In the handoff, name the design direction, what changed, and what you verified. Call out checks that the available environment prevented.
