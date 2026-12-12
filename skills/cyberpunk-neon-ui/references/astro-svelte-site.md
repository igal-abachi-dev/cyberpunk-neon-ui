# Astro and Svelte site blueprint

Use this when the brief is a content-first site, such as a portfolio, a recipe archive, a shop catalog, or documentation..., and the project has no stack yet or already uses Astro with Svelte. It records what worked in finished Astro and Svelte sites and what a first draft tends to skip. In an existing project, follow its structure and take only the parts it lacks.

**One-page sites.** When the brief asks for a single-page launch or campaign site, keep one route: `index.astro` renders one layout and one view, and the sections are Svelte components. Skip the archive, detail routes, `rss.xml.ts`, and `llms.txt.ts`, and keep the metadata props, a 404, and the production-build check.

## Keep routes thin and put the page in a view

A file in `src/pages/` is a route, not a page layout. It loads data, builds the SEO and structured-data props, and renders one layout around one view. A route file that holds sections, cards, and loops has grown into the view and should be moved out.

```astro
---
import Site from '../layouts/Site.astro';
import Home from '../views/Home.svelte';
import { profile } from '../data/profile';
import { personSchema } from '../lib/structured-data';
const schema = { '@context': 'https://schema.org', '@type': 'ProfilePage', mainEntity: personSchema(Astro.site) };
---
<Site title="…" description={profile.intro} {schema}>
  <Home />
</Site>
```

A homepage route of about 15 lines, a detail route of about 25, and a 404 of about 7 is the right size. A homepage route of 90 lines that holds the hero, the gallery, the about section, and the contact panel is not. The view is then a plain Svelte component that renders to static HTML and takes typed props. It needs no hydration directive unless it has its own browser state.

## Folder layout

```text
src/
  pages/        routes only: index, [slug], [...page], 404, robots.txt.ts, rss.xml.ts
  layouts/      Site.astro: head, metadata, skip link, header, footer
  views/        one Svelte view per route (or components/pages/)
  components/
    layout/     Header, Footer
    ui/         reusable pieces: Card, Tag list, Icon, Visual
    islands/    the few hydrated, browser-only controls
  data/         typed content, split by kind: profile.ts, projects.ts
  lib/          plain TypeScript by domain/helpers and builders: lib/crypto, lib/export, lib/validation, structured-data.ts , queries, formatting
  types/        shared types
  styles/       global.css: Tailwind import, @theme tokens, :root and .dark variables
```

Name the folders for what a reader of the repo needs to find. Split `data/` by kind of content, so editing a project never touches the profile. Keep one source of truth for each fact: a name, a link, or a price appears in data once and is read everywhere. Put the header and footer in their own components instead of inside the layout file. When they have no state, write them as `.astro` components, so the chrome ships no framework code. Keep logic that doesn't touch the DOM, such as parsing, validation, encoding, and formatting, in `lib/` as plain TypeScript with a unit test beside it or under `tests/unit`. A component then imports it and stays thin.

## The layout contract

One layout owns everything shared across pages and takes it as props: `title`, `description`, `image`, `type`, `noindex`, `jsonLd`, and `active` for the current nav item. It renders:

- `<title>`, description, a canonical URL built from `Astro.site`, Open Graph and Twitter tags with an absolute image URL, `theme-color`, and the favicon.
- A skip link, then the header, the single `<main id="main">`, and the footer. Decide in one place whether the layout or the view owns `<main>`, and don't do both.
- A JSON-LD script when `jsonLd` is passed, serialized with every `<` replaced by its JSON unicode escape (U+003C), so content can't close the script tag.
- `noindex` for the 404 page and for any placeholder or demo content. Placeholder content stays out of structured data too.

Set `site` from an environment variable, such as `SITE_URL`, so canonical and social URLs are absolute at build time, and show the variable in `.env.example`.

## Give every kind of content a route

A first draft usually makes a homepage with a filtered list and stops. A finished site gives each kind of content a page of its own:

| Content | Route | Notes |
| --- | --- | --- |
| Home | `index.astro` | Introduction, the few best items, and a path into the archive. The first three or six items come from the same data as the archive. |
| Archive | `work/[...page].astro` using `paginate(items, { pageSize: 6 })` | Previous and next links, "Page 2 of 4", and a page-specific title. Use it as soon as the list is longer than one screen of cards. |
| Detail | `projects/[slug].astro` with `getStaticPaths` | A back link to the archive, a heading, the facts in a side panel, a primary link such as source or buy, related items, and its own social image. |
| Taxonomy | `categories/[slug].astro` | One real URL for each category. A filter is a link to a page, so it works without JavaScript and can be shared. |
| About or CV | `about.astro`, `cv.astro` | A print stylesheet and a print button for a CV. |
| Not found | `404.astro` | `noindex`, a helpful sentence, and a link home. |
| Machine files | `robots.txt.ts`, sitemap through `@astrojs/sitemap`, `rss.xml.ts` for a feed, `llms.txt.ts` if the content is worth citing | Disallow everything while the site is a draft. |

Match structured data to the page: `ProfilePage` with a `Person` for a profile, `SoftwareSourceCode` for a repository, `Recipe` with `HowToStep` for a recipe, and `BreadcrumbList` on detail pages. Build them in `lib/structured-data.ts` so every route calls one function.

## Budget the JavaScript

- Render every page to static HTML. Hydrate only a control that needs browser state: search, a quantity stepper, a timer, a print button.
- Choose the lightest directive that works: `client:visible` or `client:idle` before `client:load`. Don't hydrate a whole gallery to power a filter that could be a set of links.
- Pass an island the slim data it needs, such as titles, slugs, and the fields it searches. Don't pass whole content documents.
- A control that appears only after JavaScript runs must have a working fallback. If JS is off, the list and links still work.
- For a tool that can only run in the browser, such as one using WebCrypto, canvas, or audio, use `client:only="svelte"` and give it a `slot="fallback"` that says what the tool needs, for example "This tool requires JavaScript and HTTPS". Server rendering then still outputs a useful page. Test that fallback with JavaScript turned off.
- Keep important text, such as steps, ingredients, prices, and project write-ups, in the static HTML for readers and crawlers.

## Tokens, themes, and print

Style with Tailwind CSS v4 as [Style with Tailwind CSS v4](implementation.md#style-with-tailwind-css-v4) describes: add `@tailwindcss/vite` under `vite.plugins` in `astro.config.mjs`, and import Tailwind once in `src/styles/global.css`. Keep the design tokens there, as semantic color, radius, and spacing variables on `:root`, a `.dark` block that remaps the same names, and `@theme inline` entries that expose them as classes. Components read only the token names, so dark mode and print come free. For print, use `print:hidden` on navigation, buttons, and the skip link, set black on white with a small `@media print` block that remaps the tokens, and add `break-inside-avoid` to panels. Any page a person might print, such as a CV, a recipe, a receipt, or a key sheet, needs this. Keep a decorative layer in a scoped `<style>` block or `@utility`, not in a long class list. In an existing project that already has its own CSS system, keep it. Set `trailingSlash: 'always'` (or `'never'`) in the Astro config once and write every link to match.

## When the site is really an app

A player, editor, visualizer, or calculator is a different shape from a content site. Take the content-site routes above only for its marketing or help pages.

- **Pick the stack by the shape.** If the whole experience is one interactive screen, use **SvelteKit with `adapter-static`**, `export const ssr = false` and `export const prerender = true` in the root `+layout.ts`, and a handful of routes. If the site has a content half and a tool half, use Astro with one `client:only` island for the tool.
- **Organize by feature.** Use `src/lib/<feature>/` for each area, such as `playback`, `visual`, `notation`, or `player`, with pure logic in plain `.ts` files and a `.spec.ts` beside each one. Put shared reactive state in `*.svelte.ts` rune modules, and keep `.svelte` files for markup and wiring. Add an import alias, such as `#lib/*` in `package.json` `imports`, so paths stay short. Force runes mode for the project's own files.
- **Show something on first paint.** Render the real welcome or title content in the first HTML, then load the heavy engine behind it. Use `role="status"` for loading and `role="alert"` with a "Try again" button for failure. A blank screen with a spinner reads as broken.
- **Make state linkable.** Put the position in the URL, such as `/?p=viii&bar=25`, so a view can be shared or reopened.
- **Ship installable basics.** A `site.webmanifest`, 192 and 512 icons plus a maskable one, an Apple touch icon, and `theme-color` in the head.
- **Name your debug tools.** Dev-only routes such as `/bench` or `/stage` are fine. Say in the README that they are not the product and keep them out of the sitemap.

## Links and the base path

Use root-absolute links (`/work/`, `/projects/slug/`) unless the site is deployed under a sub-path. Threading a `base` prop through every component adds code and bugs for a deployment the project doesn't have. If a sub-path deployment is required, resolve `import.meta.env.BASE_URL` once in one helper.

## Write down the rules for the next agent

For anything bigger than a one-page site, add an `AGENTS.md` (or `CLAUDE.md`) at the project root. Keep it short and specific to the project:

- What is static and what hydrates, and where each kind of file goes.
- The data source and where content is edited.
- Which content is placeholder and must stay `noindex`.
- The commands to run: format, check, build, and how to start the dev server.

A short `plan.md` of confirmed decisions, the site map, and the visual direction stops later edits from undoing them. For a larger project add `backlog.md` with a status for each item and a definition of done, and `docs/decisions/` with one short note per choice that someone might reverse. In `AGENTS.md`, state the rule that planned work is never described as done: write "not yet implemented" until the code, the tests, and the evidence exist. Write one README table of path, then what it holds, and one list of commands with a line on what each proves. Add a `check` script that chains the formatter's check, `astro check`, and `svelte-check`, and small scripts that validate the content, such as required fields and unique slugs.

## Verify the build

Run the project's check and build, then look at `dist/`. Confirm that each route in the table above exists, that a detail page has its own title, canonical URL, and social image, that the 404 is `noindex`, and that pages without an island ship no framework JavaScript. See [Visual and interaction review](review.md) for the rendered checks.
