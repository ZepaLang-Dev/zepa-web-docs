# Zepa Web + React / Vue / Inertia / Vite (prep, local)

> **Status update (2026-12-31):** the status claims below are
> historical (written 2026-12-29) and are superseded by this
> note; the design history is kept intact. Current: Zepa
> v2.14.0 Latest (Linux + Windows binaries, macOS pending,
> `self_hosted=false`, B4 partial Linux + Windows only);
> `http_serve` is on master for v2.15, not in v2.14; registry
> live 79 packages, `web` 0.2.0 (others 0.1.0), signing
> pending; Zepa Web dispatch core in v2.14; argon2id pending
> (iterated SHA-256 now); SQLite runs, postgres/mysql/redis/
> mongodb builder/protocol-ready, need a TCP driver; Inertia
> adapter verification pending.


Smith: "React, Vue, Inertia, Vite တို့လို tool/framework တွေနဲ့လဲ
သုံးလို့ရချင်တယ်" — implemented as a pure, tested core in
`packages/web/src/main.zp` (starter copy synced), starter templates
in `starter-frontend/{react,vue}/`, Zepa-side demo
`starter/src/spa.zp`. Not pushed/published; registry `web` 0.1.0
live does not have this yet — it joins the planned 0.2.0 re-pack
with v2.1+v2.2+v2.3 freeze.

## Idea (Laravel + Inertia lesson, Zepa shape)

Zepa stays the server — routing, guards, session/CSRF, shapes/DB.
React or Vue owns the browser UI. No separate API + client router
to keep in sync: an action returns a **page** (component + props),
exactly like a Screen action returns HTML.

```zepa
frontend = web_frontend("react", "src/main.jsx", {
    "mode": "prod", "version": "v1",
    "shared": {"auth": {"user": user}, "csrf_token": csrf}})

fn home(request):
    return web_page("Posts/Index",
        {"posts": web_shape_props(post_shape, posts), "title": "Posts"},
        request, frontend, manifest)
```

- First visit → HTML shell: Vite asset tags + mount div with the
  page object in `data-page` (attribute-escaped JSON).
- Later visits (`X-Inertia: true`, sent by the official
  `@inertiajs/react` / `@inertiajs/vue3` adapters) → JSON page
  object `{component, props, url, version}` + `X-Inertia`/`Vary`.
- Stale asset version on GET → `409` + `X-Inertia-Location`
  (adapter does a full reload). Partial reloads
  (`X-Inertia-Partial-Data`) send only requested props;
  `web_lazy(fn)` props are evaluated only when sent; `errors`
  always survives the partial filter.
- `web_page_redirect`: 303 after PUT/PATCH/DELETE, else 302.
- Props safety: `web_shape_props` = `web_api_rows` (api_where row
  filter + hide_from_api), and shapes may now `expose: [..., "spa"]`.
  A draft row/body can no more leak to React than to the API.

## Vite

- **Dev (0.2 feature; 0.1.0 quick start is the @ screen blog):** `vite` on `http://127.0.0.1:5173` (HMR). Zepa serves the
  shell; `web_asset_tags` emits `@vite/client` + entry (+ React
  refresh preamble for `@vitejs/plugin-react`). `web_dev_proxy`
  decides per request: `/@vite/ /@fs/ /@id/ /node_modules/ /src/`,
  entry and `.hot-update.` paths and the HMR websocket go to Vite;
  page/API/auth routes always stay with Zepa.
- **Prod:** `vite build` → `public/build/.vite/manifest.json`.
  Pass `from_json(...)` of it as `manifest`; `web_asset_tags`
  emits hashed CSS, `modulepreload` for imported chunks, and the
  entry script under `base` (default `/build/`).
- `web_vite_config(config, backend_url)` generates `vite.config.js`
  (react/vue/svelte plugin, manifest build, `/api`+auth proxy for
  the Vite-serves-SPA flow). `web_frontend_check` validates config
  + manifest entry before ship.

## Starter templates

`starter-frontend/react/` and `starter-frontend/vue/`:
`package.json` (Inertia adapter + Vite plugin), `vite.config.js`,
`src/main.jsx|ts` (`createInertiaApp`, glob page resolve),
`src/Pages/Posts/Index.jsx|vue` (props + shared auth). These are
templates — `npm install` was not run here (offline prep), so the
JS side is unexecuted; the Zepa protocol side is test-covered.

## Verify

- `zepa test packages/web` → pass, incl. new SPA section: shell +
  manifest tags, data-page escaping, draft/hidden-field exclusion,
  Inertia JSON + shared props, stale-version 409, partial/lazy
  props, errors survival, dev tags (Vue + React preamble), dev
  proxy decisions, vite config text, frontend check, 303 redirect,
  `expose: spa`.
- `zepa run starter/src/spa.zp` → shell 200 + Inertia JSON +
  generated vite config; draft post absent from both.

## Honest limits / next

1. **No `http_serve` builtin yet** — dispatch core only. The dev
   proxy is a tested decision function; executing it (socket +
   websocket upgrade) lands with `http_serve`/`zepa web dev`.
2. No SSR yet: first paint is the shell + client hydration. A Node
   SSR sidecar (`@inertiajs/server`) is a later phase, not claimed.
3. Manifest must be read by the app (no filesystem builtin in the
   pure core); `zepa web ship` will embed it with the build.
4. File uploads / progress, deferred props streaming, and
   prefetch headers: adapter features beyond this core, later.
5. Inertia adapter verification pending: clean-machine
   `npm install` + `vite build`, first visit hydrate, form POST
   -> 303 with X-CSRF-TOKEN header (guard accepts it since v2.3).
   Wording until then: protocol-compatible by design.
6. Next (parent/Browser): web 0.2.0 re-pack (v2.1+v2.2+v2.3+SPA) →
   registry push → docs EN/MM + Discussion #28 → separate
   framework repo + docs repo per Smith, main Zepa docs entry.
