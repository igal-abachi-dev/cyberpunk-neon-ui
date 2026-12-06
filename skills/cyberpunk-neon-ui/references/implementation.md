# Implementation patterns

## Start with roles

Map choices onto the project's tokens and prefer the existing naming scheme. Keep distinct roles for the page, working surface, elevated surface, divider, body and secondary text, action, focus, and semantic states. If a line separates content only, it can be quieter than the identifying boundary of an input or control. Derive muted text from the surfaces it appears on and test the actual pairs.

| Sample direction | Page / surface | Text / secondary text | Accent / intended use |
| --- | --- | --- | --- |
| Tokyo after rain | `#141617` / `#202425` | `#F1EEE7` / `#B6B8B4` | `#E8AF70` / a date selector or one navigation link |
| Industrial operations | `#111518` / `#1B2429` | `#EDF1EF` / `#B0BCC0` | `#83C9BE` / plot series or active control |
| Institutional retrofuture | `#DEDCD1` / `#F1EFE5` | `#212823` / `#505B53` | `#315D4F` / primary action or selected item |

Use a dedicated focus token that is visible against the actual neighboring colors. If a light accent is a button fill, pair it with dark ink. When chart series, selection, and warning compete for the same hue, change the hue or add differentiating marks and labels.

## Apply only the details the surface needs

- **A light spill.** Place a small soft radial falloff behind a bright status lens or image edge, then render the actual indicator as a sharp foreground element. Keep overlays outside text and controls and set decorative, positioned layers to `pointer-events: none`. The status should remain recognizable with the layer off.
- **A chassis.** Use one luminous edge where a real fixture would catch it, a shared divider between adjacent areas, and a small tonal step between base and inset surfaces. A corner cut is one possible signature. On the web, apply `clip-path` to a decorative pseudo-element, keeping the interactive box and focus indicator intact. Define that shape once and use it where the part is recognizable.
- **An instrument.** Align data by value and show units. Scale for comparison, use `font-variant-numeric: tabular-nums` with a supporting face, and put ranges or status next to what they describe. Provide a static value or equivalent readable data alongside an instrument that relies on a visual encoding.
- **A physical response.** A small change in edge light, an inset shadow, or a one-pixel press can make a real action feel tactile. Keep feedback crisp and short. Prefer a simple color or opacity change when motion is reduced. Avoid layers that animate filter blur, repaint a whole screen, or keep running under a task.
- **A crop that survives.** Keep the main image in its own region, or provide a stable opaque text area and check every text-over-image crop. Use real text for names, numbers, and signs that carry information. Size the asset for its role and specify intrinsic dimensions where the platform supports them.

## Fit the stack

Check the existing components, dependency manifest, and styling conventions first. Reuse the installed UI system when it serves the workflow. For a new UI without an established component stack, use these defaults when native elements need help with richer interactions such as dialogs, comboboxes, and menus.

| Stack | Implementation path |
| --- | --- |
| React | For a new custom component system, default to **Ark UI + Tailwind CSS**. Use Ark's headless primitives for interaction and focus behavior. They are built on **Zag.js** state machines. Own the visual components and tokens in the project. [Ark UI](https://ark-ui.com/docs/overview/getting-started) · [Zag.js](https://zagjs.com/overview/introduction) |
| Svelte / SvelteKit | Default to **Bits UI** for new Svelte headless components. Use Tailwind CSS or scoped Svelte styles and share visual roles through CSS custom properties. If the project already has a suitable component system, keep it and follow its Svelte version and conventions. [Bits UI](https://bits-ui.com/docs/introduction) |
| Astro / static web | Use HTML and CSS for the composition. Prefer native links, buttons, and disclosures for simple behavior. Hydrate interactive islands only where state or behavior warrants it. [Astro islands](https://docs.astro.build/en/concepts/islands/) |
| Avalonia | Put brushes, type, and spacing in existing resource dictionaries. Style controls with selectors and use `ControlTheme` when their template needs to change. Put decorative `Path` geometry behind the control, preserve the states and named parts its template requires, and keep the full hit and focus area. Verify at the minimum usable window size, with keyboard and display scaling. [Avalonia control themes](https://docs.avaloniaui.net/docs/styling/control-themes) |

### Existing React UI systems

- **shadcn/ui.** Use the project's copied components and token conventions. Base UI is the default for new shadcn/ui projects, and Radix remains supported. Check the component imports or project configuration to see which primitives an existing app uses. [shadcn/ui defaults](https://ui.shadcn.com/docs/changelog/2026-07-base-ui-default)
- **Material UI (MUI).** Reuse the installed themed components and style through its theme, variants, or documented slots. Material UI is a styled suite and its Base UI adoption varies by component and version. **Base UI** is also a headless option on its own when the project already uses it or explicitly chooses it. [Material UI](https://mui.com/material-ui/getting-started/) · [MUI's Base UI adoption](https://mui.com/blog/introducing-material-ui-v9/) · [Base UI](https://base-ui.com/react/overview/about)
- **React Aria.** Keep React Aria Components or hooks in an existing React Aria project. They're also a good fit when the brief calls for their internationalized date and selection controls. Build the visual treatment on their styling and state APIs. [React Aria](https://react-aria.adobe.com/getting-started)

### Own the styled components

For a custom Ark UI and Tailwind stack, follow the shadcn/ui copy-and-own model. Put the styled composition in the project's UI directory, such as `components/ui`, and add components as features need them. Let Ark supply behavior and accessible semantics. Apply the project's Tailwind utilities and tokens to the component parts and documented state attributes. For example, a project-local dialog can give Ark's backdrop, content, and close control a shared visual treatment while retaining keyboard dismissal, focus management, and an accessible title. Reuse that local composition from feature views when they need the same treatment. [Ark UI styling](https://ark-ui.com/docs/guides/styling) · [shadcn/ui source ownership](https://ui.shadcn.com/docs)

For React work that changes component architecture or rendering behavior, use the project's established guidance. If Vercel's companion skills are available, use Composition Patterns for component APIs and React Best Practices for rendering and performance. [Vercel Composition Patterns](https://github.com/vercel-labs/agent-skills/tree/main/skills/composition-patterns) · [Vercel React Best Practices](https://github.com/vercel-labs/agent-skills/tree/main/skills/react-best-practices)

## Typography and writing systems

Keep an established project face if it can do the job. For a new design, start with a single family or pair two distinct roles. Test their spacing and weights with actual titles, control labels, and values.

| Visual direction | Font choices and roles |
| --- | --- |
| **Tokyo night editorial** | Use **Instrument Sans** for a large, close-set title and comfortable body text. Use a sturdier weight for navigation and retain normal spacing at reading sizes. If time and place metadata needs a distinct voice, a small amount of **IBM Plex Mono** can give it one. [Instrument Sans](https://fonts.google.com/specimen/Instrument+Sans) · [IBM Plex](https://github.com/IBM/plex) |
| **Andor industrial** | Use **Archivo Narrow** for occasional oversized section titles or wayfinding. Pair it with **IBM Plex Sans** for normal-width control labels and dense working text. Set the condensed treatment aside on long labels and at narrow sizes. [Archivo Narrow](https://fonts.google.com/specimen/Archivo+Narrow) · [IBM Plex](https://github.com/IBM/plex) |
| **Blade Runner or Altered Carbon instrument** | Use **Barlow Semi Condensed** for titles and short, plain-language labels. Use **IBM Plex Mono** for actual time codes, coordinates, or measured values. If the screen is mostly prose and controls, **IBM Plex Sans** and **Plex Mono** are enough. [Barlow Semi Condensed](https://fonts.google.com/specimen/Barlow+Semi+Condensed) · [IBM Plex](https://github.com/IBM/plex) |
| **Loki TVA institutional** | Use **Public Sans** for civic paperwork, form text, and service signage. A strong weight and orderly column alignment set the tone. Use **IBM Plex Mono** for record IDs, stamped dates, and a bounded terminal display. [Public Sans](https://fonts.google.com/specimen/Public+Sans) · [IBM Plex](https://github.com/IBM/plex) |

- Use sentence case for running text and control labels. Use condensed faces for short display text. Use tabular figures for columns that need stable widths and a true mono for the small set of strings that benefit from character alignment. Check `0/O`, `1/I/l`, mixed-script baselines, and text at zoom before assigning fixed widths. Keep luminous text effects off small labels and essential readouts.
- Use the project's font loading and licensing conventions. On web, use a system fallback with similar proportions and load only the faces, weights, and language coverage the screen needs. If adding web fonts, prefer local WOFF2 files when appropriate and check reflow before and after the swap. On desktop, test the packaged family and its fallback on supported platforms.
- **Hebrew.** Consider **Heebo** or **Noto Sans Hebrew** for actual interface copy. Test RTL layout with long labels and use bidi isolation for embedded LTR identifiers and timestamps where needed. **Japanese.** Use **Noto Sans JP** or the project's established Japanese face for accurate glyphs and native line breaks. Apply the proper `lang` and `dir` where needed, and keep one consistent fallback per script. [Heebo](https://fonts.google.com/specimen/Heebo) · [Noto Sans Hebrew](https://fonts.google.com/noto/specimen/Noto+Sans+Hebrew) · [Noto Sans JP](https://fonts.google.com/noto/specimen/Noto+Sans+JP)
