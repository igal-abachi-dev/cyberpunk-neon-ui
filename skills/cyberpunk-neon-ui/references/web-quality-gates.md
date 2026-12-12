# Web quality gates

Use this after building or changing a site or web app, and scale it to the project. A one-page portfolio needs the first two sections. A tool that handles private data, plays audio, or draws animation needs all of them. These practices come from a client-side encryption tool and a canvas and audio player that both shipped with scripted checks.

## Test the production build

Run the checks against the built site served by `preview`, not the dev server. Hot reload, relaxed headers, and unminified code hide the problems visitors meet. A pass in dev is not evidence for production.

| Layer | What it proves | Tool |
| --- | --- | --- |
| Unit | Parsing, validation, encoding, and formatting in `lib/` behave, including bad input | Vitest. Set `expect.requireAssertions` so an empty test fails. |
| Browser | A real page loads and the main flows work, in Chromium and Firefox, plus WebKit for anything that touches media or crypto | Playwright against the preview URL |
| Artifact | The `dist/` folder contains only what should ship | A short script that walks the folder |
| Accessibility | No serious axe violations in each state, and text over imagery has enough contrast | axe-core, plus a measured check on the composited pixels |
| Motion and speed | Animation is safe and the frame rate holds on a slow machine | The flash and performance checks below |
| Release | The list of things a person must still decide is printed as open | A script that reports technical items and human items separately |

## A browser smoke test that earns its keep

One short test that every project should have:

- It collects `pageerror` events and fails on any.
- It listens for `securitypolicyviolation` and fails on any, when a Content Security Policy is set.
- It checks `document.documentElement.scrollWidth <= innerWidth` at 375 px and at 320 px.
- It presses Tab and confirms the first focus lands on the skip link or the first control.
- It switches to print media and confirms the navigation is hidden.
- It opens the page with JavaScript disabled and confirms the fallback message or the static content is visible.

Add a test per flow that matters, using accessible role and name locators, which also checks the labels.

## Check the artifact

Write `scripts/check-artifact.mjs` and run it after the build. It fails on source maps, `.env` files, private keys, server or function folders in a static site, inline event handlers, `<iframe>` or `<object>`, remote fonts or scripts the project didn't approve, and preconnect or prefetch links. It also checks the files named in the plan, for example that audio ships only as the listed encodes and that nothing exceeds the host's size limit.

## Headers and hosting

Put hosting rules in the config file the host reads, such as `vercel.json`, and test them:

- Hashed build assets get `Cache-Control: public, max-age=31536000, immutable`. A manifest or data index that changes gets `max-age=0, must-revalidate`.
- Media served for seeking gets `Accept-Ranges: bytes`.
- Every response gets `X-Content-Type-Options: nosniff` and a `Referrer-Policy`.
- While the site is private or a draft, send `X-Robots-Tag: noindex, nofollow` and serve a `robots.txt` that disallows everything. Make "indexing enabled" one explicit switch, not a side effect.
- When the project needs a strict Content Security Policy, generate it from the hashes of the built files, serve fonts and scripts locally, and avoid `style` attributes, which a strict `style-src-attr` blocks. Use classes instead and test the production DOM.

## Animated and canvas visuals

- **Flashing.** Measure it. WCAG 2.3.1 allows at most three flashes in any second over a small area of the screen, and red flashes have their own threshold. A script that records frames of the loudest section and counts luminance changes catches what a glance won't. Also show a photosensitivity notice on the start screen and offer a start with less motion.
- **Performance.** Give a heavy scene a quality ladder: bloom, particles, and ambient layers go first, and the base view goes last. Measure the frame rate over short windows, step down after a couple of seconds below target, and step up only after a long run above it, with a hold after each change so the picture doesn't flicker between levels. Test it on a deliberately slowed machine.
- **Idle and hidden.** Stop the loop when the tab is hidden and release GPU resources when a view is torn down.
- **Reduced motion.** Respect `prefers-reduced-motion` in CSS and in the render loop.

## Pin, reproduce, and verify

For anything that handles private data or goes to production, pin exact versions, commit the lockfile, install with `--frozen-lockfile`, and set `engines` and `packageManager`. Add the dependency list from a reference project to a new one only after checking each version works with the current framework release. Run a `check` script in CI that chains the formatter's check, the type checkers, and the tests.

## Keep the claims honest

State only what was tested. Write "not yet verified" for a gate that hasn't run, and don't call a site accessible, secure, or fast without a result. Keep evidence in files, such as the JSON output of a check or a short review note, and list the decisions only a person can make as open until one is recorded. A release script that prints those open items is better than a README that says everything is done.
