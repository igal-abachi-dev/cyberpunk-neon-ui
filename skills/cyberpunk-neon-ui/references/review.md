# Visual and interaction review

Use this on the changed surface. Scale the review to the work. For a new screen, use the project's preview runner and inspect a representative wide view, a narrow view, and the real content beyond the first viewport. For a component edit, see it in context and exercise the states it can enter.

## Optional source check

Before launching a browser, use [audit_ui.py](../scripts/audit_ui.py) on changed web files when a quick check would help. It uses only Python 3.9+ and its standard library. Run from the project and replace `<skill-dir>` with the folder containing `SKILL.md`.

```sh
python "<skill-dir>/scripts/audit_ui.py" src
```

Pass files or folders containing HTML, CSS, JSX, TSX, Astro, Svelte, or Vue. Review the reported file and line for each finding.

- **HEX** flags literal colors in styles and common utility classes. Keep intentional artwork colors. CSS custom property definitions, `tokens.css`, and `theme.css` are exempt. Add `--tokens src/brand.css` for another color definition file.
- **CONTRAST** compares solid hex text and background colors declared together. Check computed type size, weight, and the [rendered contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html), especially over imagery.
- **TARGET** flags explicit control dimensions below 24 CSS pixels. Verify the actual hit area, spacing, and [applicable exceptions](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html).
- **NAME** flags controls with no apparent [accessible name](https://www.w3.org/WAI/ARIA/apg/practices/names-and-descriptions/). Prefer descriptive visible text or an associated label. For an icon-only button, name its action.
- **FOCUS** flags a removed outline (`outline: none` or `0`, or Tailwind's `outline-none`) on a control or a `:focus` rule with no replacement in the same rule or class list, such as a `box-shadow`, a border color, or a `focus-visible:ring`. Skipped: `:not(:focus-visible)`, `tabindex="-1"`, pseudo-elements, plain landmarks such as `main:focus`, and fields whose wrapper shows the ring with `:focus-within` in the same stylesheet or a `focus-within:` class. A focus style defined in another rule or file is not seen, so a base `button { outline: none }` is flagged until you confirm one exists. Confirm in the browser that Tab shows a visible indicator on every control, including over a lit fill.
- **MOTION** flags an `infinite` animation, or Tailwind's `animate-spin`, `ping`, `pulse`, or `bounce`, when no `prefers-reduced-motion` rule appears anywhere in the scanned files. Tailwind's `motion-reduce:animate-none` and `motion-safe:` clear a class. A loading spinner is a policy finding here, not a WCAG failure, so weigh it against how long the user waits. Scan the whole source folder, not one file, so a global reduced-motion rule is seen. JavaScript-driven loops are not checked.
- **GLOW** flags `box-shadow`, `text-shadow`, or `drop-shadow` stacks with no offset in which two or more layers blur 32px or more, or four or more blurred layers in total. A thin core, a tight shadow, and one faint wide spill pass. Hard rings (no blur), inset layers, and black ambient shadows are ignored. The 32px and four-layer limits are this skill's judgment, not a standard, so judge the result in the render.

Exit codes are 0 for no findings, 1 for findings to review, and 2 for usage or file errors. The scan cannot resolve the CSS cascade, dynamic markup, or the accessibility tree. Continue with the rendered checks below.

## Look at the render

For a redesign or reference match, compare both renders at the same viewport, scale, content, and state. Start with the first viewport, then scan the whole page. Compare the space each region occupies, shared edges, line breaks, and image crops before fine-tuning color or shadow. Use the engineering rows only when the task involves that stack or release work.

| Issue visible in the render | Try this correction |
| --- | --- |
| Every region asks for attention | Locate the one subject viewers need first. Lower saturation and simplify framing elsewhere. Give the subject room or clarify it with scale. |
| The page looks like a recolored starter template | Look at the relationships in the actual content. Change the composition around them. Pull related details into a single schedule, list, or narrative sequence. Let type, edges, and alignment mark groups. |
| Neon reads like outlines on boxes | Name the fixtures or states that emit light. Keep the strongest light where it helps the composition, give supporting sources a lower intensity, and use quieter seams on repeated containers. |
| The scene looks synthetic or belongs to nowhere | Inspect light direction, reflections, building scale, crop, hands or faces if present, and any signage. Replace a generic skyline with a specific human-scale view or use a quiet material surface. |
| The copy sounds like a trailer or there are fake controls | Use actions and labels from the product. Remove invented status lamps, decorative counts, and claims the workflow cannot support. |
| The header or sign takes all the light and the next action is hard to find | Lower the sign's spread and intensity. Give the primary action a tinted fill, lit edge, or short halo so light leads from the subject to the action. |
| An accent fill shouts across the page, such as hot pink buttons on every card | Keep the strongest saturated fill for one action or small marks. Use tinted surfaces, thin lit edges, or a deeper version of the accent for repeated controls. |
| Every button, input, and card is the same plain rectangle | Take a shape family from the reference, such as capsules from an instrument panel or tube radii from signage, and apply it consistently. |
| Cards, rows, or cart lines blur together on touch or hover | Clarify grouping at rest with spacing, alignment, tone, or rules. Distinguish hover, focus, and selection. Check the narrow view without hover. |
| Labels and values in a stat strip or spec table look the same | Mute the label or unit and brighten or enlarge the value, or make the key bolder than its value. |
| Product cards share one generic shape, or the art is a recolored placeholder | Use distinctive product photos, renders, or drawings from consistent viewpoints. Check identity across the card, detail, and cart. |
| A focused field looks the same as an idle one, or cart quantity is a bare number | Give focus a contrasting outline and add light where it suits the surface. Give the line − and + buttons with a disabled minimum. |
| A section's heading and content run together | Separate them with a band, rule, or gap so the heading reads as its own part. |
| A `.astro` route file holds sections, cards, and loops, or a multi-page site is built as one long page | Move the markup into a Svelte view and leave the route with data, metadata, and one view. Give each kind of content its own route: archive, detail, and 404. A one-page launch site that the brief asked for is the exception: keep one route and one view. |
| A filter or gallery is hydrated just to show or hide items, or its controls appear only after JavaScript | Make each filter a link to a real page, and hydrate only what needs browser state, with `client:idle` or `client:visible`. |
| Every page has the same title, no canonical URL, no social image, or a 404 that can be indexed | Pass `title`, `description`, `image`, and `noindex` into one layout from each route, and add structured data that matches the page type. |
| The page passes in dev but nobody has tested the built site, its headers, or its print and no-JavaScript views | Run the build and the smoke test in [Web quality gates](web-quality-gates.md) against the preview server. |
| Animation or a canvas loop has not been checked for flashing, slow machines, or hidden tabs | Measure flashes, add a quality ladder, and pause when hidden, as in [Web quality gates](web-quality-gates.md). |
| A desktop app was checked only through unit tests or one window size | Run the real window at the minimum size and at 200% scaling, tab through it, check the high-contrast and status announcements, and record what you did not check, as in [Desktop apps](desktop-apps.md). |
| A desktop toolkit's glow, gradient, or custom-drawn control replaces a stock control | Restyle the stock control through the toolkit's theme resources, keep its focus and automation behavior, and drop the decoration when the system asks for high contrast. |
| Side-by-side panels start at different heights | Check whether the offset establishes hierarchy. Align accidental mismatches at the top edge or first baseline. |
| Two saturated neons fight across buttons and art | Pick the lead hue for actions and the main emitter, and reduce the other to small notes or reflections. |
| The headline crowds the frame | Reduce its size or measure until it sits inside the composition with room around it. |
| The page loses its character when effects turn off | Return to the frame, type roles, and surface values. Make those decisions visible before restoring any embellishment. |

At thumbnail size, find the subject, the next action, and the major groups. If a small bright badge outweighs the subject, adjust its contrast or position. At actual size, check that each label sits closer to its own field or value than to the neighboring one. Try removing a border and see if spacing alone still explains the grouping. [Nielsen Norman Group on visual hierarchy and proximity](https://www.nngroup.com/articles/principles-visual-design/)

Then run a lights-off check: turn off all glow, blur, and gradients, and confirm that the subject, the main action, and the major groups are still easy to find. If they are not, fix size, spacing, alignment, or tone before adding light back.

### Check the first view across breakpoints

For a new web layout, sample 320 and 390px phones, a 768 × 720 tablet, a short 1024 × 600 laptop, and a 1440px desktop. Resize through the first collision and check both sides of the layout change. Confirm that reading and keyboard order still follow the task. For a small edit, concentrate on affected sizes.

At each size, locate the subject, the information needed to decide, and the next action before scrolling. When immediate action matters, keep it in view where practical. If a stacked image pushes the price and purchase control away, try a smaller crop, shorter gaps, or two columns at tablet width. Preserve reading order, readable type, and touch targets. If the stacking choice is still open, [compare the tablet renders](gallery.md#tablet-comparison).

## Run the changed flow

Fix blocked tasks, misleading states, and inaccessible controls first. Then close any gaps in loading or recovery, resolve hierarchy and reflow issues, and finish with color, edges, and motion. Where a component drifts from the design system, fix it at the closest shared level that owns the behavior. Finish with a visual pass. Check whether the product is recognizable without the logo, the type and gaps group related content, and the mobile layout feels intentional. Remove redundant decoration and inspect the revised render.

- Read the page at normal scale and with long or zoomed text. On web, check reflow at a narrow width such as 320 CSS pixels where relevant. For data that genuinely needs two dimensions, keep its overflow local and provide a usable way to inspect it.
- For image-led pages, check a slow first load and a missing image. Reserve space for the crop and avoid lazy-loading the image likely to determine Largest Contentful Paint. Describe meaningful images in context, name an image-only action by its purpose, and give decorative or redundant images empty alt text. [Image alternatives](https://www.w3.org/WAI/tutorials/images/decision-tree/) · [Image loading](https://web.dev/articles/optimize-lcp)
- Tab through navigation and controls, checking that focus stays visible, including around clipped geometry and sticky regions. Exercise the primary task with keyboard and pointer. Check disabled, empty, loading, and recovery behavior when those states are in scope. Test reduced motion and any high-contrast modes the product supports.
- Check contrast on the real composite, especially on dim labels, over a crop, and on selected or focused controls. For WCAG 2.2 AA on web, check 4.5:1 for normal text, 3:1 for large text, and 3:1 against adjacent colors where non-text contrast applies. Check the 24-by-24 CSS pixel minimum target size or its applicable exceptions. Use a second cue wherever color communicates meaning. [WCAG 2.2](https://www.w3.org/TR/WCAG22/)
- When the project supports light and dark themes, inspect the same layout in both. Check focus, selection, and severity colors in each theme, and test translucent surfaces against their brightest and darkest backgrounds.
- For a modal, verify its accessible name, initial focus, Tab and Shift+Tab containment, inactive background, Escape, and a visible close control. Return focus to the opener or a logical successor if it disappeared. Check sticky UI and the on-screen keyboard leave the active control reachable. [WAI modal dialog pattern](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) · [WCAG focus not obscured](https://www.w3.org/TR/WCAG22/#focus-not-obscured-minimum)
- In forms, test invalid input and a failed save separately. Associate corrections with the field, keep valid entries, and offer retry for service failures without submitting twice. In a multi-step flow, reuse prior entries or let people select them where applicable. [GOV.UK error messages](https://design-system.service.gov.uk/components/error-message/) · [WCAG redundant entry](https://www.w3.org/TR/WCAG22/#redundant-entry)
- For repeated tasks, switch records mid-edit, return, then repeat after cancel or retry. Respect the product's draft policy. In the mastering example, check that a draft and timestamp belong to the correct track and an earlier error never appears on the next one. When returning to a list, check filters, scroll position, and focus.
- For custom dragging, test a click or tap alternative as well as keyboard access. For example, let a user move a track up or down with buttons. Check the [WCAG dragging exceptions](https://www.w3.org/TR/WCAG22/#dragging-movements) for essential gestures and unmodified browser behavior.
- At narrow widths, confirm the site navigation is still reachable and that `document.documentElement.scrollWidth` equals the viewport width. A glow or decorative layer that bleeds past the edge is a common cause. Fix it at the source with clipping on its section, not with `overflow-x: hidden` on the body.
- Check that the changed states work, the layout has no accidental horizontal scroll, and the preview has no new rendering errors. Use Playwright or the project's browser runner when available to capture wide and narrow screenshots and exercise the primary action. Inspect the screenshots and re-render after visual corrections. [Playwright screenshots](https://playwright.dev/docs/screenshots)
- If the surface adds optional graphics, test the static fallback, the effect's impact on scrolling and input, and whether it stops doing work when its region is inactive. Use the scenarios in [Optional graphics and motion](graphics.md).

This workflow draws on Anthropic's emphasis on subject and information hierarchy, Impeccable's rendered critique of generic design, and Vercel's interaction and accessibility guidance. [Anthropic Frontend Design](https://github.com/anthropics/skills/tree/main/skills/frontend-design) · [Impeccable](https://github.com/pbakaus/impeccable) · [Vercel Web Interface Guidelines](https://github.com/vercel-labs/web-interface-guidelines)

## Optional local capture

For a trusted local web preview, run [capture.cjs](../scripts/capture.cjs) from the app directory with Node.js 20+ and the app's existing `playwright` or `@playwright/test`. Replace `<skill-dir>` with the folder containing `SKILL.md`. Use Playwright's Chromium or add `--channel chrome` or `--channel msedge` for an installed browser.

```sh
node "<skill-dir>/scripts/capture.cjs" http://localhost:3000/
node "<skill-dir>/scripts/capture.cjs" http://localhost:3000/shop --viewport 768x720 --theme both --motion both --ready main --action "#add"
```

The first command saves first-screen and full-page PNGs at six sizes from 320×700 to 1920×1080. The second waits for a visible `main` and captures the tablet layout with light and dark preferences and both motion preferences. Check that the app responds to those settings. Screenshots freeze animations, so test motion and interactions separately.

Open `report.json` in the printed temporary folder. Exit code 1 flags page or capture errors, broken images, or horizontal overflow. Code 2 indicates a usage or setup problem. Even with code 0, inspect the images. The optional `--action` reports where the first matching element sits in the initial viewport. Judge its placement in context and try the action yourself.

## Research incorporated

- [OpenAI frontend design guidance](https://developers.openai.com/blog/designing-delightful-frontends-with-gpt-5-4/) — strong visual anchors, purposeful imagery, and distinct approaches to websites and applications.
- [Nielsen Norman Group](https://www.nngroup.com/articles/principles-visual-design/) — visual balance, hierarchy, scale, and proximity.
- [IBM Carbon](https://carbondesignsystem.com/components/data-table/usage/) — table organization, selection, and batch actions.
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/) — unobscured focus, alternatives to dragging, and avoiding redundant data entry.
- [GOV.UK Design System](https://design-system.service.gov.uk/components/error-message/) — actionable validation messages and error recovery.

## More references
- [Anthropic Frontend Design](https://github.com/anthropics/skills/tree/main/skills/frontend-design) 
- [Impeccable](https://github.com/pbakaus/impeccable) 
- [Vercel Web Interface Guidelines](https://github.com/vercel-labs/web-interface-guidelines)
- [UI/UX Pro Max skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/main/.claude/skills)
- [Taste Skill](https://github.com/Leonxlnx/taste-skill/tree/main/skills/taste-skill)
- [Emil Kowalski, Apple design skill](https://github.com/emilkowalski/skills/tree/main/skills/apple-design)
