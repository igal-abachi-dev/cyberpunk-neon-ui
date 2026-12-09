# Visual and interaction review

Use this on the changed surface. Scale the review to the work. For a new screen, use the project's preview runner and inspect a representative wide view, a narrow view, and the real content beyond the first viewport. For a component edit, see it in context and exercise the states it can enter.

## Look at the render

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
| Cards, rows, or cart lines blur together on touch or hover | Add a boundary at rest and a distinct hover, focus, and selected state. Check the narrow view without hover. |
| Labels and values in a stat strip or spec table look the same | Mute the label or unit and brighten or enlarge the value, or make the key bolder than its value. |
| Product cards share one generic shape, or the art is a recolored placeholder | Draw each product from its own parts and proportions, with consistent stroke and viewpoint, then check that the card, detail, and cart show the same drawing. |
| A focused field looks the same as an idle one, or cart quantity is a bare number | Add a lit edge in the lead neon on focus. Give the line − and + buttons with a disabled minimum. |
| A section's heading and content run together | Separate them with a band, rule, or gap so the heading reads as its own part. |
| Side-by-side panels start at different heights | Align their top edges or first baselines, then check the render again. |
| Two saturated neons fight across buttons and art | Pick the lead hue for actions and the main emitter, and reduce the other to small notes or reflections. |
| The headline crowds the frame | Reduce its size or measure until it sits inside the composition with room around it. |
| The page loses its character when effects turn off | Return to the frame, type roles, and surface values. Make those decisions visible before restoring any embellishment. |

Step back from the render and see whether you can pick out the first thing to read, the next thing to do, and the major groups before reading individual labels. Use the browser or a source check to confirm the cause of any overflow, focus, or spacing issue you found.

## Run the changed flow

Fix blocked tasks, misleading states, and inaccessible controls first. Then close any gaps in loading or recovery, resolve hierarchy and reflow issues, and finish with color, edges, and motion. Where a component drifts from the design system, fix it at the closest shared level that owns the behavior.

- Read the page at normal scale and with long or zoomed text. On web, check reflow at a narrow width such as 320 CSS pixels where relevant. For data that genuinely needs two dimensions, keep its overflow local and provide a usable way to inspect it.
- Tab through navigation and controls, checking that focus stays visible, including around clipped geometry and sticky regions. Exercise the primary task with keyboard and pointer. Check disabled, empty, loading, and recovery behavior when those states are in scope. Test reduced motion and any high-contrast modes the product supports.
- Check contrast on the real composite, especially on dim labels, over a crop, and on selected or focused controls. For WCAG 2.2 AA on web, check 4.5:1 for normal text, 3:1 for large text, and 3:1 against adjacent colors where non-text contrast applies. Check the 24-by-24 CSS pixel minimum target size or its applicable exceptions. Use a second cue wherever color communicates meaning. [WCAG 2.2](https://www.w3.org/TR/WCAG22/)
- When the project supports light and dark themes, inspect the same layout in both. Check focus, selection, and severity colors in each theme, and test translucent surfaces against their brightest and darkest backgrounds.
- On web, check where focus goes when an overlay opens and closes. In forms, exercise validation, the pending state, and retry, including whether input survives a failed request. Confirm that layout order still matches keyboard navigation at the breakpoint between wide and narrow views. [Vercel Web Interface Guidelines](https://github.com/vercel-labs/web-interface-guidelines)
- At narrow widths, confirm the site navigation is still reachable and that `document.documentElement.scrollWidth` equals the viewport width. A glow or decorative layer that bleeds past the edge is a common cause. Fix it at the source with clipping on its section, not with `overflow-x: hidden` on the body.
- Check that the changed states work, the layout has no accidental horizontal scroll, and the preview has no new rendering errors. Use Playwright or the project's browser runner when available to capture wide and narrow screenshots and exercise the primary action. Inspect the screenshots and re-render after visual corrections. [Playwright screenshots](https://playwright.dev/docs/screenshots)
- If the surface adds optional graphics, test the static fallback, the effect's impact on scrolling and input, and whether it stops doing work when its region is inactive. Use the scenarios in [Optional graphics and motion](graphics.md).

This workflow draws on Anthropic's emphasis on subject and information hierarchy, Impeccable's rendered critique of generic design, and Vercel's interaction and accessibility guidance. [Anthropic Frontend Design](https://github.com/anthropics/skills/tree/main/skills/frontend-design) · [Impeccable](https://github.com/pbakaus/impeccable) · [Vercel Web Interface Guidelines](https://github.com/vercel-labs/web-interface-guidelines)


## More references
- [Anthropic Frontend Design](https://github.com/anthropics/skills/tree/main/skills/frontend-design) 
- [Impeccable](https://github.com/pbakaus/impeccable) 
- [Vercel Web Interface Guidelines](https://github.com/vercel-labs/web-interface-guidelines)
- [UI/UX Pro Max skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/main/.claude/skills)
- [Taste Skill](https://github.com/Leonxlnx/taste-skill/tree/main/skills/taste-skill)
- [Emil Kowalski, Apple design skill](https://github.com/emilkowalski/skills/tree/main/skills/apple-design)
