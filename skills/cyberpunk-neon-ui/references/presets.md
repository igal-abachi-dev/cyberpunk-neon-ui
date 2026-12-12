# Design presets

Use these optional examples only for roles left open after the brief, existing design system, and [cinematography](cinematography.md) have set the direction. Choose by the scene's light and materials. A dashboard lit like a daylight field station can borrow its ink and paper colors even if the task is enterprise reporting. Keep existing roles and skip any preset that changes the intended mood.

| Preset | Example use | Render |
| --- | --- | --- |
| [Tokyo After Rain](#tokyo-after-rain) | Night commerce and venues | [Electronics storefront](gallery.md#electronics-storefront) |
| [Industrial Operations](#industrial-operations) | Queues and live tools | [Inbox](gallery.md#support-inbox) · [Dashboard](gallery.md#industrial-operations) |
| [Institutional Retrofuture](#institutional-retrofuture) | Intake and multi-step forms | [Multi-step registration](gallery.md#multi-step-registration) |
| [Daylight Field Station](#daylight-field-station) | Manuals and outdoor tools | [Technical documentation](gallery.md#technical-documentation) |
| [Cinematic Editorial](#cinematic-editorial) | Stories and product launches | [Software launch](gallery.md#software-launch) |
| [Precision Neutral](#precision-neutral) | Preferences and productivity | [Settings](gallery.md#account-preferences) · [Dashboard](gallery.md#precision-neutral) |
| [Enterprise Console](#enterprise-console) | Analytics and reporting | [Enterprise dashboard](gallery.md#enterprise-dashboard) |
| [Tactile Instruments](#tactile-instruments) | Hardware and creative controls | [Product configurator](gallery.md#product-configurator) |

## Applying a preset

Each block uses the [existing roles](implementation.md#start-with-roles). Copy only the relevant declarations into the appropriate theme scope, or map the values into native resources. The selectors illustrate scope. No preset switcher or additional dependency is required.

- **Hierarchy.** Start with the title and body roles. Fit a section heading between them. Use the body face with tabular figures for comparisons, and a supported monospace face for codes. Check the [type and spacing guidance](implementation.md#type-and-spacing-together) with the actual language and installed fonts.
- **Spacing.** Use `--gap` inside a group, `--panel-pad` around it and a larger interval between groups. Treat `--control-height` as a minimum. Let labels wrap. Increase density by tightening outer space before shrinking targets.
- **Surfaces.** Pair foreground or muted text with the background, card or accent surface. Use `--border` for quiet dividers and `--input` for required control edges. A flat list can share one surface. Give popovers an opaque card surface when the backdrop varies.
- **Interaction.** Keep the primary label color on both default and hover fills. A brief inset can acknowledge a press. Pair the accent surface with a persistent check, label or primary edge for selection. Offset the focus ring onto a contrasting surface. Use status colors with text or a symbol. Keep unavailable actions recognizable and explain the constraint when useful.
- **Combinations.** For example, keep Enterprise Console's tested color pairs and borrow the physical switches from Tactile Instruments for a studio monitor. Recheck the rendered contrast after changing surfaces, mixing themes or adding transparency.

## Tokyo After Rain

Let one warm source pick out the object against wet graphite. Echo its reflection in the active filter or the purchase action. Use a small lift in tone on hover and keep the product silhouettes clear of the glow.

```css
[data-preset="tokyo-after-rain"] {
  color-scheme: dark;
  --background: #141617; --card: #202425;
  --foreground: #F1EEE7; --muted-foreground: #B6B8B4;
  --primary: #E8AF70; --primary-foreground: #141617;
  --ring: #FBC959; --primary-hover: #F7C58C;
  --accent: #47342A; --border: #434749;
  --input: #979692; --success: #95DAB2;
  --warning: #F8C77B; --destructive: #FF9F94;
  --font-body: 'Instrument Sans', Arial, sans-serif;
  --font-display: 'Instrument Sans', Arial, sans-serif;
  --body-size: 1.0625rem; --title-size: clamp(2.5rem, 1.8125rem + 2.75vw, 4rem);
  --radius: 0.25rem; --gap: 0.75rem; --panel-pad: 1.5rem; --control-height: 3rem;
}
```

## Industrial Operations

Give the queue and inspector a common steel edge. Recess the editing area, align readouts on one axis, and mark selection with a narrow mint strip. Keep amber for exceptions with a written reason.

```css
[data-preset="industrial-operations"] {
  color-scheme: dark;
  --background: #111518; --card: #1B2429;
  --foreground: #EDF1EF; --muted-foreground: #B0BCC0;
  --primary: #83C9BE; --primary-foreground: #111518;
  --ring: #FBC959; --primary-hover: #A1DFD4;
  --accent: #213C3C; --border: #38464D;
  --input: #879DA7; --success: #8DDBAD;
  --warning: #F5C078; --destructive: #FFA69F;
  --font-body: 'IBM Plex Sans', 'Segoe UI', sans-serif;
  --font-display: 'Archivo Narrow', Bahnschrift, sans-serif;
  --body-size: 0.9375rem; --title-size: clamp(1.625rem, 1rem + 1.55vw, 2.25rem);
  --radius: 0.1875rem; --gap: 0.5rem; --panel-pad: 1rem; --control-height: 2.5rem;
}
```

## Institutional Retrofuture

Use bone laminate, an inked step index and an inset form on warm paper. Carry a square registration mark from the current step to the confirmation. Keep corrections next to the field while the rest of the form stays still.

```css
[data-preset="institutional-retrofuture"] {
  color-scheme: light;
  --background: #DEDCD1; --card: #F1EFE5;
  --foreground: #212823; --muted-foreground: #505B53;
  --primary: #315D4F; --primary-foreground: #FFFFFF;
  --ring: #315D4F; --primary-hover: #214A3D;
  --accent: #D4E0D3; --border: #B9B9A9;
  --input: #6B796B; --success: #25573B;
  --warning: #754700; --destructive: #9B2C23;
  --font-body: 'Public Sans', Arial, sans-serif;
  --font-display: 'Public Sans', Arial, sans-serif;
  --body-size: 1rem; --title-size: clamp(1.625rem, 1.1875rem + 1.80vw, 2.625rem);
  --radius: 0.125rem; --gap: 0.75rem; --panel-pad: 1.5rem; --control-height: 3rem;
}
```

## Daylight Field Station

Frame a legible reading column with a mineral navigation rail. Treat the active section like a painted oxide tab. Give diagrams and code a separate material and repeat the tab shape at the corresponding heading.

```css
[data-preset="daylight-field-station"] {
  color-scheme: light;
  --background: #E8E3D8; --card: #F5F1E8;
  --foreground: #262722; --muted-foreground: #555850;
  --primary: #98431F; --primary-foreground: #FFFFFF;
  --ring: #98431F; --primary-hover: #783315;
  --accent: #EBDCCB; --border: #C9C1B2;
  --input: #776D5E; --success: #285537;
  --warning: #764200; --destructive: #952329;
  --font-body: 'Segoe UI', Arial, sans-serif;
  --font-display: Bahnschrift, 'Arial Narrow', sans-serif;
  --body-size: 1.0625rem; --title-size: clamp(1.6875rem, 1.25rem + 1.89vw, 2.75rem);
  --radius: 0.1875rem; --gap: 0.75rem; --panel-pad: 1.5rem; --control-height: 2.75rem;
}
```

## Cinematic Editorial

Let the image determine the measure of a serif headline. Light the surrounding space like a print viewed in a screening room. Keep controls on paper or an opaque film strip. Use a single time mark to connect a comment with its frame.

```css
[data-preset="cinematic-editorial"] {
  color-scheme: light;
  --background: #F4F0EA; --card: #FFFBF6;
  --foreground: #271E21; --muted-foreground: #645755;
  --primary: #893C32; --primary-foreground: #FFFFFF;
  --ring: #584055; --primary-hover: #6F3027;
  --accent: #EFDAD0; --border: #D3C6BD;
  --input: #78665F; --success: #27563D;
  --warning: #734606; --destructive: #96252E;
  --font-body: Arial, sans-serif;
  --font-display: Georgia, 'Times New Roman', serif;
  --body-size: 1.125rem; --title-size: clamp(3.125rem, 2.25rem + 3.44vw, 5rem);
  --radius: 0.375rem; --gap: 1rem; --panel-pad: 2rem; --control-height: 3.25rem;
}
```

## Precision Neutral

Separate porcelain surfaces with a fine seam and a shallow shadow at the contact edge. Use a dark teal fill on the action and a quiet selection tint on the rail. Distinguish a changed preference by its value and save state.

```css
[data-preset="precision-neutral"] {
  color-scheme: light;
  --background: #F2F5F6; --card: #FFFFFF;
  --foreground: #172329; --muted-foreground: #495B63;
  --primary: #155861; --primary-foreground: #FFFFFF;
  --ring: #275E95; --primary-hover: #103F47;
  --accent: #DCEDEE; --border: #CAD5D8;
  --input: #627780; --success: #236042;
  --warning: #7B4606; --destructive: #9D2937;
  --font-body: 'Inter', 'Segoe UI', sans-serif;
  --font-display: 'Inter', 'Segoe UI', sans-serif;
  --body-size: 1rem; --title-size: clamp(1.625rem, 1rem + 1.55vw, 2.25rem);
  --radius: 0.625rem; --gap: 0.75rem; --panel-pad: 1.5rem; --control-height: 2.75rem;
}
```

## Enterprise Console

Build depth with slate planes and fixed column edges. Give the current series the brightest blue and the comparison a dashed trace. Keep time range, units and exceptions on the same visual path as the chart.

```css
[data-preset="enterprise-console"] {
  color-scheme: dark;
  --background: #101622; --card: #182233;
  --foreground: #EFF4FC; --muted-foreground: #B2C2D9;
  --primary: #91BCFF; --primary-foreground: #0D1D34;
  --ring: #FFD593; --primary-hover: #B3D2FF;
  --accent: #233650; --border: #33445F;
  --input: #899EBE; --success: #8FDBBC;
  --warning: #F7C883; --destructive: #FFA4AB;
  --font-body: 'Inter', 'Segoe UI', sans-serif;
  --font-display: 'Inter', 'Segoe UI', sans-serif;
  --body-size: 0.9375rem; --title-size: clamp(1.625rem, 0.9375rem + 1.46vw, 2.125rem);
  --radius: 0.375rem; --gap: 0.5rem; --panel-pad: 1.25rem; --control-height: 2.5rem;
}
```

## Tactile Instruments

Set the hardware into a dark faceplate. Use a rounded cap for the value control, an inset for its readout, and a short amber reflection where an active switch meets the metal. Show the chosen part and price in plain text.

```css
[data-preset="tactile-instruments"] {
  color-scheme: dark;
  --background: #19181C; --card: #27262B;
  --foreground: #FAF5EA; --muted-foreground: #C5C0B8;
  --primary: #FF9268; --primary-foreground: #25140E;
  --ring: #FFE1A0; --primary-hover: #FFB08D;
  --accent: #47322B; --border: #4C4A50;
  --input: #A59E96; --success: #A3E0B4;
  --warning: #FFD084; --destructive: #FFA1AE;
  --font-body: 'IBM Plex Sans', 'Segoe UI', sans-serif;
  --font-display: 'Barlow Semi Condensed', Bahnschrift, sans-serif;
  --body-size: 1rem; --title-size: clamp(1.875rem, 1.375rem + 2.06vw, 3rem);
  --radius: 0.875rem; --gap: 0.75rem; --panel-pad: 1.5rem; --control-height: 3rem;
}
```
