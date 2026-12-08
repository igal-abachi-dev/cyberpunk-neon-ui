# Implementation patterns

## Start with roles

Map choices onto the project's tokens and prefer the existing naming scheme. Keep distinct roles for the page, working surface, elevated surface, divider, body and secondary text, action, focus, and semantic states. If a line separates content only, it can be quieter than the identifying boundary of an input or control. Derive muted text from the surfaces it appears on and test the actual pairs.

| Sample direction | Page / surface | Text / secondary text | Accent / intended use |
| --- | --- | --- | --- |
| Tokyo after rain | `#141617` / `#202425` | `#F1EEE7` / `#B6B8B4` | `#E8AF70` / a date selector or one navigation link |
| Industrial operations | `#111518` / `#1B2429` | `#EDF1EF` / `#B0BCC0` | `#83C9BE` / plot series or active control |
| Institutional retrofuture | `#DEDCD1` / `#F1EFE5` | `#212823` / `#505B53` | `#315D4F` / primary action or selected item |
| Daylight field station | `#E8E3D8` / `#F5F1E8` | `#262722` / `#555850` | `#98431F` / selected bay marker or wayfinding |

Use a dedicated focus token that is visible against the actual neighboring colors. If a light accent is a button fill, pair it with dark ink. When chart series, selection, and warning compete for the same hue, change the hue or add differentiating marks and labels.

Keep shared decisions in the project's existing tokens and components. Give a surface its own variant when it needs a different density or visual emphasis. For example, use a spacious exhibition entrance and a compact archive with the same typography, semantic colors, and control states. Put the spacing changes in the relevant layout or density variant so they apply consistently to its rows, controls, and panels. [UI/UX Pro Max design system guidance](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/SKILL.md)

### Light and dark themes

When both themes are in scope, treat them like the same place under different light. Share typography, spacing, component geometry, and state meanings. Map each semantic token per theme, including surface, ink, accent, focus, and any glow or glass tint. For example, a selected item can use painted oxide and a shallow edge shadow in light mode, then use an amber lamp and nearby spill in dark mode. Its text, marker shape, and focus behavior carry through. Follow the project's existing theme preference and persistence behavior. Use the darker or brighter reference alone when the task calls for a single theme.

On web, declare the active `color-scheme` so built-in fields and scrollbars suit the theme. With translucent surfaces, offer an opaque treatment for reduced-transparency preferences where supported and keep an opaque baseline where the content behind the surface is too variable. [MDN `color-scheme`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/color-scheme) · [MDN reduced transparency](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-transparency)

## Apply only the details the surface needs

- **A light spill.** Place a gradient falloff behind a bright status lens, sign, or image edge, then render the emitter as a sharp foreground element. A control needs a short spill. A hero image can support a larger pool of light with softer edges. Keep the bright band out of small text and set decorative, positioned layers to `pointer-events: none`. The status should remain recognizable with the layer off.
- **A glass surface.** Use a lightly tinted translucent card when it separates an overlay from an image or map the viewer still needs to see. Start with a tint that holds contrast over the actual background. Add a small blur if it improves the separation, and provide a solid surface for variable backgrounds or when blur is unavailable. Check that hover, focus, and text hold in each theme and crop.
- **A chassis.** Use one luminous edge where a real fixture would catch it, a shared divider between adjacent areas, and a small tonal step between base and inset surfaces. A corner cut is one possible signature. On the web, apply `clip-path` to a decorative pseudo-element, keeping the interactive box and focus indicator intact. Define that shape once and use it where the part is recognizable.
- **An instrument.** Align data by value and show units. Scale for comparison, use `font-variant-numeric: tabular-nums` with a supporting face, and put ranges or status next to what they describe. Provide a static value or equivalent readable data alongside an instrument that relies on a visual encoding.
- **A physical response.** A small change in edge light, an inset shadow, or a one-pixel press can make a real action feel tactile. Keep feedback crisp and short. Prefer a simple color or opacity change when motion is reduced. Avoid layers that animate filter blur, repaint a whole screen, or keep running under a task.
- **A crop that survives.** Keep the main image in its own region, or provide a stable opaque text area and check every text-over-image crop. Use real text for names, numbers, and signs that carry information. Size the asset for its role and specify intrinsic dimensions where the platform supports them.

## Structure and copy

- **Show the work.** On a public-facing product page, let the real screen, object, or place establish what the product does. For a tool, show a legible example of the work inside it, such as an editable waveform and its cue point. If the brief needs a stand-in, use representative sample content and make its role clear. Keep the part that demonstrates the product visible at every crop. [Taste Skill](https://github.com/Leonxlnx/taste-skill)
- **Use spacing before another container.** Group a label, value, and its control closely, then give the next group more space. Let a repeated row signal equivalent items. Add a frame for a real boundary such as a viewport, selection, or independent region. Use one offset, crop, or change of scale where the content earns emphasis. On narrow screens, let the order follow the task and keep the visual order aligned with reading and focus order. [Impeccable](https://github.com/pbakaus/impeccable)
- **Use the product's vocabulary.** Keep names consistent from control to outcome, such as “Publish schedule” and “Schedule published.” An empty list can say what belongs there and offer the next action. An error should explain the concrete problem and a recovery step where one exists. Give numbered labels to actual sequences and sparse metadata to real values. Let short headings carry character through scale, weight, and line breaks. [Anthropic Frontend Design](https://github.com/anthropics/skills/tree/main/skills/frontend-design)

### Data displays and instruments

Start with the user's question. Use a line to show change over time, aligned bars to compare quantities, or a table when exact values matter. Give units, time range, and labels a stable place. Keep grids and glow quieter than the data. An active waveform or series can be luminous while its labels remain sharp. Provide an accessible summary or data table as appropriate, and make exact values available to keyboard and touch users. On small screens, simplify the labels or give dense data its own scrollable region while preserving what people need to compare. [UI/UX Pro Max chart guidance](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/references/quick-reference.md#10-charts--data-low)

## Fit the stack

In an existing project, use its established stack, components, and API contracts. Let the requested frontend work guide what you inspect. For a new project with no established stack, make only the framework and library decisions needed to deliver the requested interface.

### Choose the application architecture

Use this section only when the brief requires a stack decision for a new project. The frontend determines what integration is needed. Consider server architecture only when the brief requires server functionality.

| Project | Preferred architecture |
| --- | --- |
| Static or content-first site, or a small site with a few interactive areas | **Astro + Svelte 5.** Astro owns the app shell, file-based routing, page definitions, and route metadata. Keep `.astro` route files thin and render the page views and UI components in Svelte. [Astro's Svelte integration](https://docs.astro.build/en/guides/integrations-guide/svelte/) |
| SPA or larger app-like site, including enterprise frontends | **Vite + React** is the simple default when the app is client-side. Use it for a frontend that needs no backend, or a separate frontend that consumes an independent API serving multiple clients. [Vite](https://vite.dev/guide/) |
| React app whose server functionality serves this site, or a frontend that needs a server-side gateway | **Next.js**. For site-only data and actions, a modular monolith can keep related UI and server logic together. Use React Server Components for reads where they fit, with Client Components for interactive regions. When a separate browser-facing endpoint is needed, define it with a Route Handler. Next.js also fits a backend-for-frontend that handles sessions and upstream credentials or aggregates data from several services. Keep upstream keys and private tokens server-side. [Next.js Server and Client Components](https://nextjs.org/docs/app/getting-started/server-and-client-components) · [Next.js backend-for-frontend guide](https://nextjs.org/docs/app/guides/backend-for-frontend) |

An independent JSON API is useful when clients outside the website need a shared contract. If that need is absent from the foreseeable scope, a Next.js app can call its server-side modules directly and expose endpoints only where the website needs them. When a React frontend needs neither site-owned server logic nor a backend-for-frontend, prefer Vite for the simpler deployment.

**Rendering and state in Astro and Svelte.** Svelte views can render to HTML without hydrating. Use Astro's `client:*` directives on Svelte components imported directly into `.astro` files when they need browser interactivity. Hydrate a whole view when its interactions need shared state across the page. Use Svelte 5 runes for component or island state, Nano Stores for state shared across independently hydrated islands, or Zustand's vanilla store with a Svelte binding or subscription for a framework-neutral store. [Astro framework components](https://docs.astro.build/en/guides/framework-components/) · [Svelte runes](https://svelte.dev/docs/svelte/what-are-runes) · [Astro island state](https://docs.astro.build/en/recipes/sharing-state-islands/) · [Zustand vanilla store](https://zustand.docs.pmnd.rs/reference/apis/create-store)

**Independent server API.** Use this preference only if the new project requires a standalone API and no server stack has been chosen. Prefer **ASP.NET Core on Kestrel (C#)** or **Go with chi** according to the team's ecosystem and operational needs. Reserve **Rust with Axum** for workloads with strict throughput, memory, or tail-latency requirements. Measure against those targets with representative traffic and payloads. [Kestrel](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/servers/kestrel) · [chi](https://github.com/go-chi/chi) · [Axum](https://docs.rs/axum/latest/axum/)

### Choose UI primitives

Use the framework's native elements for basic interactions. Bring in headless primitives when the interface needs behaviors such as dialog focus management, searchable selection, or keyboard navigation in menus.

| Stack | Implementation path |
| --- | --- |
| React | For a new custom component system, default to **Ark UI + Tailwind CSS**. Use Ark's headless primitives for interaction and focus behavior. They are built on **Zag.js** state machines. Own the visual components and tokens in the project. [Ark UI](https://ark-ui.com/docs/overview/getting-started) · [Zag.js](https://zagjs.com/overview/introduction) |
| Svelte / SvelteKit | Default to **Bits UI** for new Svelte headless components. Use Tailwind CSS or scoped Svelte styles and share visual roles through CSS custom properties. If the project already has a suitable component system, keep it and follow its Svelte version and conventions. [Bits UI](https://bits-ui.com/docs/introduction) |
| Avalonia | Put brushes, type, and spacing in existing resource dictionaries. Style controls with selectors and use `ControlTheme` when their template needs to change. Put decorative `Path` geometry behind the control, preserve the states and named parts its template requires, and keep the full hit and focus area. Verify at the minimum usable window size, with keyboard and display scaling. [Avalonia control themes](https://docs.avaloniaui.net/docs/styling/control-themes) |

### Existing React UI systems

- **shadcn/ui.** Use the project's copied components and token conventions. Base UI is the default for new shadcn/ui projects, and Radix remains supported. Check the component imports or project configuration to see which primitives an existing app uses. [shadcn/ui defaults](https://ui.shadcn.com/docs/changelog/2026-07-base-ui-default)
- **Material UI (MUI).** Reuse the installed themed components and style through its theme, variants, or documented slots. Material UI is a styled suite and its Base UI adoption varies by component and version. **Base UI** is also a headless option on its own when the project already uses it or explicitly chooses it. [Material UI](https://mui.com/material-ui/getting-started/) · [MUI's Base UI adoption](https://mui.com/blog/introducing-material-ui-v9/) · [Base UI](https://base-ui.com/react/overview/about)
- **React Aria.** Keep React Aria Components or hooks in an existing React Aria project. They're also a good fit when the brief calls for their internationalized date and selection controls. Build the visual treatment on their styling and state APIs. [React Aria](https://react-aria.adobe.com/getting-started)

### Own the styled components

For a custom Ark UI and Tailwind stack, follow the shadcn/ui copy-and-own model. Put the styled composition in the project's UI directory, such as `components/ui`, and add components as features need them. Let Ark supply behavior and accessible semantics. Apply the project's Tailwind utilities and tokens to the component parts and documented state attributes. For example, a project-local dialog can give Ark's backdrop, content, and close control a shared visual treatment while retaining keyboard dismissal, focus management, and an accessible title. Reuse that local composition from feature views when they need the same treatment. [Ark UI styling](https://ark-ui.com/docs/guides/styling) · [shadcn/ui source ownership](https://ui.shadcn.com/docs)

For React work that changes component architecture or rendering behavior, use the project's established guidance. If Vercel's companion skills are available, use Composition Patterns for component APIs and React Best Practices for rendering and performance. [Vercel Composition Patterns](https://github.com/vercel-labs/agent-skills/tree/main/skills/composition-patterns) · [Vercel React Best Practices](https://github.com/vercel-labs/agent-skills/tree/main/skills/react-best-practices)

### Preferred libraries for new web projects

Use these when the feature calls for them. In an existing app, extend its current notification, icon, virtualization, and state systems. Any migration belongs to a brief that explicitly calls for it.

| Need | Preference and when to use it |
| --- | --- |
| Toasts and notifications | **Sonner** in React or **svelte-sonner** in Svelte. Use toasts for brief action outcomes. Keep errors that require correction or retry close to the relevant control. Theme the toast with the same surface and semantic colors as the rest of the UI. [Sonner](https://sonner.emilkowal.ski/) · [Svelte Sonner](https://svelte-sonner.vercel.app/) |
| Interface icons | **Lucide** with the framework adapter. Keep stroke weight and apparent size consistent. Give icon-only controls an accessible name. [Lucide](https://lucide.dev/guide/) |
| Long lists and large tables | **TanStack Virtual** when rendering the whole collection makes scrolling or updates expensive. Use stable item keys and check scrolling, focus, and keyboard navigation with representative data. [TanStack Virtual](https://tanstack.com/virtual/latest/docs/introduction) |
| Shared client state in React | Use **Zustand** with typed slices when several features share a store. Add **Immer** when nested updates benefit from it and apply the middleware to the combined store. **Redux Toolkit with TypeScript** is the alternative when the app benefits from its structured action and reducer model. Keep component-local state local. [Zustand slices](https://zustand.docs.pmnd.rs/learn/guides/slices-pattern) · [Zustand Immer middleware](https://zustand.docs.pmnd.rs/reference/integrations/immer-middleware) · [Redux Toolkit with TypeScript](https://redux.js.org/toolkit/usage/usage-with-typescript) |
| API-backed server state | **TanStack Query** when the app needs client-side fetching, caching, or mutation coordination for a real API. Let the query cache own fetched data and keep view state and drafts in their natural local or shared state. [React Query](https://tanstack.com/query/latest/docs/framework/react/overview) · [Svelte Query](https://tanstack.com/query/latest/docs/framework/svelte/overview) |

## Typography and writing systems

Keep an established project face if it can do the job. For a new design, start with a single family or pair two distinct roles. Test their spacing and weights with actual titles, control labels, and values.

| Visual direction | Font choices and roles |
| --- | --- |
| **Tokyo night editorial** | Use **Instrument Sans** for a large, close-set title and comfortable body text. Use a sturdier weight for navigation and retain normal spacing at reading sizes. If time and place metadata needs a distinct voice, a small amount of **IBM Plex Mono** can give it one. [Instrument Sans](https://fonts.google.com/specimen/Instrument+Sans) · [IBM Plex](https://github.com/IBM/plex) |
| **Andor industrial** | Use **Archivo Narrow** for occasional oversized section titles or wayfinding. Pair it with **IBM Plex Sans** for normal-width control labels and dense working text. Set the condensed treatment aside on long labels and at narrow sizes. [Archivo Narrow](https://fonts.google.com/specimen/Archivo+Narrow) · [IBM Plex](https://github.com/IBM/plex) |
| **Blade Runner or Altered Carbon instrument** | Use **Barlow Semi Condensed** for titles and short, plain-language labels. Use **IBM Plex Mono** for actual time codes, coordinates, or measured values. If the screen is mostly prose and controls, **IBM Plex Sans** and **Plex Mono** are enough. [Barlow Semi Condensed](https://fonts.google.com/specimen/Barlow+Semi+Condensed) · [IBM Plex](https://github.com/IBM/plex) |
| **Loki TVA institutional** | Use **Public Sans** for civic paperwork, form text, and service signage. A strong weight and orderly column alignment set the tone. Use **IBM Plex Mono** for record IDs, stamped dates, and a bounded terminal display. [Public Sans](https://fonts.google.com/specimen/Public+Sans) · [IBM Plex](https://github.com/IBM/plex) |

- Use sentence case for running text and control labels. Use condensed faces for short display text. Use tabular figures for columns that need stable widths and a true mono for the small set of strings that benefit from character alignment. Check `0/O`, `1/I/l`, mixed-script baselines, and text at zoom before assigning fixed widths. Keep luminous text effects off small labels and essential readouts.
- Tune size, weight, tracking, and line-height together. A large title can carry tighter tracking and leading. Labels and prose need room for their glyphs, especially when localized. Use optical sizing when the face supports it and check the result at the actual rendering size. [Apple, The details of UI typography](https://developer.apple.com/videos/play/wwdc2020/10175/)
- Use the project's font loading and licensing conventions. On web, use a system fallback with similar proportions and load only the faces, weights, and language coverage the screen needs. If adding web fonts, prefer local WOFF2 files when appropriate and check reflow before and after the swap. On desktop, test the packaged family and its fallback on supported platforms.
- **Hebrew.** Consider **Heebo**, **Noto Sans Hebrew**, or **Assistant** for actual interface copy. Test RTL layout with long labels and use bidi isolation for embedded LTR identifiers and timestamps where needed. **Japanese.** Use **Noto Sans JP** or the project's established Japanese face for accurate glyphs and native line breaks. Apply the proper `lang` and `dir` where needed, and keep one consistent fallback per script. [Heebo](https://fonts.google.com/specimen/Heebo) · [Noto Sans Hebrew](https://fonts.google.com/noto/specimen/Noto+Sans+Hebrew) · [Assistant](https://fonts.google.com/specimen/Assistant) · [Noto Sans JP](https://fonts.google.com/noto/specimen/Noto+Sans+JP)
- **Direction in technical UI.** Use logical alignment for the interface. Mirror back and forward controls and panel entrances when their meaning follows the reading direction. Keep intrinsic directions, such as camera pan and physical axes, tied to their referent. Choose timeline and chart direction from the domain and locale, then test that labels, gestures, focus, and motion agree in RTL. [UI/UX Pro Max RTL guidance](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/SKILL.md)
