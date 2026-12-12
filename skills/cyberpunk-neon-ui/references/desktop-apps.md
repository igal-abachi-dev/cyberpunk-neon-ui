# Desktop apps

Use this when the brief is a Windows desktop app, in any toolkit. 

An existing project keeps its toolkit. Everything here applies to a new project, or to the choice of how to carry the neon design into the toolkit the project already uses.

## Choose the toolkit

| Situation | Use | Why |
| --- | --- | --- |
| Small or medium Windows tool, fast iteration, web design to reuse | Tauri v2 with Svelte 5(or react if react lib needed) | Least glue, best text and accessibility foundation, and a 4.5 MiB executable plus the shared WebView2 runtime. Rust owns only the narrow native layer. |
| Native C# app, full control of a custom design, or cross-platform | Avalonia with MVVM | One language and one process, no browser or IPC bridge. 105 MiB self-contained before trimming or AOT. |
| Passwords, keys, decryption | Avalonia first, then Tauri with a Rust-owned secret path | No browser at all, or a browser that never sees the secret. |
| Block editors, complex grids, charts, drag and drop | Tauri with a web UI (svelte/react by libs needed)| The ecosystem exists. Avalonia would mean building the editor. |

Avalonia draws its own controls on the GPU, so it is not using Windows' own controls.

Ask which of two things decides the choice: does the product depend on web-only components, and is the secret path security-sensitive. Then pick one row. Treat the table as a starting expectation, and measure startup and memory on the real app before promising numbers.

## Carry the neon tokens into the toolkit

Keep one set of semantic roles (surface, text, muted, border, inset, accent, on-accent, focus, danger) and map it through each toolkit's own mechanism. Never hard-code a hex value in a view.

| Toolkit | Where the roles live | Notes |
| --- | --- | --- |
| Tauri and web | Tailwind v4 `@theme` plus CSS variables on `:root`, with a `:root.dark` override | See [Style with Tailwind CSS v4](implementation.md). Add a `forced-colors: active` block. |
| Avalonia | A `ResourceDictionary` of role brushes, merged into `Application.Resources`, plus `Classes` selectors such as `Button.primary`, `Border.card`, `TextBlock.muted` | Map the roles onto the Fluent keys, so every stock control picks them up. See below. |

Restyle the standard controls through the supported theming APIs. Do not replace a control with a custom-painted one, because that loses focus, keyboard, and automation behaviour you then have to rebuild.

## Avalonia

- **Theme.** Use `FluentTheme`, then your own `Styles.axaml` after it. Swap a role dictionary at runtime for themes. A dependable approach is to set `RequestedThemeVariant`, replace one `ThemeResources` dictionary in `MergedDictionaries`, and write each role brush onto the Fluent keys it controls (for example `SystemControlHighlightAccentBrush` and `TextControlBorderBrushFocused` for the accent, and `TextControlBackground` plus `TextControlBackgroundFocused` for the canvas). One role maps to several keys, so write a small helper.
- **Bindings.** Set `AvaloniaUseCompiledBindingsByDefault` and give each view an `x:DataType`. Use CommunityToolkit.Mvvm for state and commands, and never put secrets in observable properties.
- **Startup and size.** ReadyToRun usually starts faster than plain JIT, and Native AOT can go further, but each has costs. Treat them as options and measure your own app before and after. If you publish AOT, assert it in a release smoke test (for example `!RuntimeFeature.IsDynamicCodeSupported`) so a regression is caught. Keep `Avalonia.Diagnostics` out of Release builds.
- **Lists.** Do not replace `ItemsSource` for every change. Raise sparse changes on an `ObservableCollection`, and virtualize long lists.
- **Icons.** Convert Lucide SVG paths to XAML `Path` data once, at development time, and draw them inside a `Viewbox` (a small reusable icon control). A runtime SVG parser is not needed. An external SVG does not inherit the text colour, so pass the stroke brush in explicitly.
- **Responsive layout.** There is no `@media`. Rewrite the grid's rows and columns on `SizeChanged`, or use container queries where the pinned version supports them, and check the narrowest window.
- **Dialogs.** An in-window overlay needs its own focus trap, Escape handling, and focus restore. Say so in the acceptance notes.
- **Big controls.** Split a large control or view-model into partial files by concern (`Editor.Links.cs`, `Editor.Layout.cs`), and put platform code in `.Windows.cs` and `.Linux.cs` partials. Put `Models/`, `Services/`, `Converters/`, `ViewModels/` and `Views/` in separate folders, with xUnit tests named `Method_Scenario_ExpectedResult`.

## What CSS gave for free, and now you must build

A browser supplies media queries, `@font-face`, SVG images, an accessibility tree, DPI scaling, bidirectional text, and a dialog focus trap. In a native toolkit each of these is your work.

- **Responsive layout** was the largest hidden cost. Expect to write breakpoint code yourself.
- **Accessibility** is per-toolkit work. Give every control an accessible name, mark the status text as a polite live region, and test with UI Automation. Know the gaps in your toolkit. For example, controls scrolled out of view may report no bounds.
- **Fonts and icons** are a pipeline: convert web fonts to TTF with a provenance file and a licence notice (Inter and Noto Sans Hebrew are OFL, Lucide is ISC), and ship the notices with the app.
- **High contrast.** A neon glow and a gradient do not survive it. Read the system palette and drop decoration. In Avalonia, find out how the pinned version exposes the system's high-contrast setting, test it, and say in the acceptance notes if you could not. In the web build, add a `forced-colors: active` block that outlines the cards and the progress track.
- **DPI.** Test at 100%, 150% and 200%. Win32-close stacks need a per-monitor DPI manifest and an explicit conversion for sizes. Check that no narrow-layout button is wider than the client area.
- **"Ready."** Define what it means (fonts loaded, two frames drawn, a verified GPU adapter) before anyone measures startup. Framework animation, which can run for around 400 ms, changes when a screen has settled.

## Tauri with Svelte

- Start with a strict content security policy: `default-src 'none'`, `script-src 'self'`, `style-src 'self'`, `style-src-attr 'none'`. This is why Tailwind's generated static CSS is the right fit. Do not rely on inline `style` attributes for glow or position. Use classes and variables.
- Add no plugins, capabilities, or global JS API until the app needs one. Expose narrow commands, not a generic shell or file bridge. Review custom Rust commands as well as plugins, because "uses capabilities" does not prove the inputs are validated.
- Create the window in Rust so that navigation, permission, popup, and download policies are attached at creation. Allow navigation only to the app's own origin, and answer unknown asset paths with explicit 403 or 404 responses instead of the single-page fallback.
- Keep development and production policies separate. A loosened dev CSP is not evidence about the release.
- A native dialog can take the secret so that it never enters the DOM.

## Sources

- [Avalonia themes](https://docs.avaloniaui.net/docs/styling/themes) · [Avalonia Native AOT](https://docs.avaloniaui.net/docs/deployment/native-aot)
- [Tauri capabilities](https://v2.tauri.app/security/capabilities/)
