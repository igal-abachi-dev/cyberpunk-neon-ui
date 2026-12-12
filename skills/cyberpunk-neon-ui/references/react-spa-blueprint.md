# React SPA blueprint

Use this for a client-side React app, such as a dashboard, a chat or coach tool, or an admin screen, whose data comes from a separate API. It follows the skill's Vite and React default. If the app needs server rendering or its own server functions, use Next.js instead, and keep its Server and Client Component split. In an existing project, keep its structure and take only the parts it lacks.

## Layers from the page to the route

```text
index.html           shell: lang, viewport, title, description, Open Graph, theme-color
  src/main.tsx       providers (QueryClientProvider), then RouterProvider, global CSS once
    app/router.tsx   route tree: lazy pages, errorElement, hydrateFallbackElement, a 404
      app/root-layout.tsx   theme class on <html>, per-route title and meta, toasts, tooltips
        components/layout/app-shell.tsx   the frame: sidebar or header, one <main>
          routes/*.tsx      lazy page modules
```

- Use React Router in **data mode** (`createBrowserRouter`) as a library. Give each page `lazy: () => import('@/routes/…')` so it ships as its own chunk, and let the module export `Component`, and `loader`, `action`, or `ErrorBoundary` when it needs them.
- Put the 404 inside the shell so navigation stays visible, add a route-level `errorElement`, and give a first load a real `hydrateFallbackElement`.
- A SPA has one `index.html`, so keep titles and descriptions per route in a small hook that updates `document.title` and the meta tags after each navigation. Say in the README that this suits tabs and JavaScript-aware crawlers, and that a site that depends on search needs static or server rendering.
- Write down why you did not pick Next.js or the router's framework mode. A short "why not" in the README stops a later contributor from migrating by accident.

## Folders

```text
src/
  app/             router, root layout
  routes/          one lazy module per page
  features/<name>/ api/, queries.ts, types.ts, components/, index.ts (the barrel)
  components/ui/   your styled wrappers over Ark UI parts, laid out the way shadcn lays out its copied components
  components/layout/, components/shared/
  hooks/, lib/api/ (http.ts, query-keys.ts, generated types), lib/env.ts
  stores/          Zustand slices (redux toolkit only if its big app)
  test/            setup and MSW handlers
```

Import from a feature's barrel (`@/features/coach`), not its internals. Keep a feature's API calls, its query hooks, and its types together so deleting the feature deletes one folder.

## Data and state boundaries

| State | Home |
| --- | --- |
| Data from the API | **TanStack Query**: loading, error, retry, cache, and invalidation |
| Shareable filters, page, sort, tab | URL search params |
| Theme, sidebar, modals, drafts | **Zustand** slices. Persist with a `partialize` whitelist. |
| Complex forms | React Hook Form with a Zod schema |
| One component's toggle | `useState` |

Never copy query results into the store. The store holds query inputs, and Query holds the results. Route one network seam for the whole app: `component → query hook → feature api function → http<T>() → fetch`. That `http` function owns the base URL, JSON handling, a default timeout, `AbortSignal` support, and typed errors (an `ApiError` with status and body, a timeout error, an invalid-JSON error). Read environment values through one `env.ts`. Generate API types from the server's OpenAPI document with a `gen:api` script and keep query keys in one factory.

## Theme the app with the semantic tokens

Follow [Style with Tailwind CSS v4](implementation.md#style-with-tailwind-css-v4) for the variables and the neon role table. Name the variables the shadcn way and route every color through them, whether the components come from shadcn or are your own Ark UI wrappers, so changing them in `src/index.css` changes the whole app. A default shadcn install is neutral gray, which has no character, so the design work for this skill is in that file. Set the `--sidebar-*` and `--chart-*` values too, or the sidebar and charts keep the old gray.

| Variable | Neon role |
| --- | --- |
| `--background` | Use tinted near-black at night or a pale material in daylight. |
| `--card`, `--popover` | One raised step above the background |
| `--primary`, `--primary-foreground` | Pair the primary fill with a tested label color. Use dark ink on bright neon and light ink on deep pigments. |
| `--accent` | A tinted surface for hover and selected rows, not a second neon |
| `--ring` | Choose for contrast against adjacent surfaces. On a filled control, use an offset or a two-color ring if needed. |
| `--border`, `--input` | Visible at rest, at 3:1 or better against the surface for inputs |
| `--muted-foreground` | At least 4.5:1 on every surface it appears on |
| `--destructive` | A semantic red, also shown with text or an icon |
| `--radius` | The shape family: a large value for capsules, a small one for machined edges |
| `--sidebar-*`, `--chart-*` | Set them too, or the sidebar and charts keep the old gray |

Then keep component edits small. Change a component's variants in its own file with `cva` instead of wrapping it. Merge classes with `cn()` (`clsx` plus `tailwind-merge`). Avoid arbitrary values such as `bg-[#1ff]`. Use `motion-reduce:animate-none` on every spinner and loop, and `focus-visible:ring-2 focus-visible:ring-ring` on custom interactive elements.

## Chat and streaming surfaces

If the app has a chat, these details are what separate a demo from a product:

- Keep the transcript out of `aria-live`. Use a separate polite status region that announces new messages once, so a screen reader doesn't re-read old rows. Set `aria-busy` while streaming.
- Virtualize a long transcript with TanStack Virtual, measure rows because they grow token by token, and follow new text only while the reader is at the bottom.
- The composer needs auto-growing text, a submit lock against duplicates, Enter and Shift+Enter, IME protection, a character limit, a Stop button, and draft restore.
- Use logical CSS properties and `dir="auto"` so Hebrew, Arabic, and mixed-direction messages work.
- Treat model output as untrusted. Allow only `http`, `https`, `mailto`, and `tel` links, and an allowlist of media types for `data:` URLs. Render Markdown with a hardened streaming renderer.
- Don't keep health, finance, or identity data in `localStorage`, where any script can read it. Keep it on the server behind an HttpOnly cookie and treat a local copy as temporary.

## Test it

Use Vitest with Testing Library and MSW so tests exercise the real `http` function against mocked endpoints. Add accessibility assertions to component tests, for example that the transcript is not live and the composer has an accessible name. Run `typecheck`, `lint`, `test`, and `build` as separate scripts, and a `preview:prod` script that serves the production build for Lighthouse and the browser checks in [Web quality gates](web-quality-gates.md).
