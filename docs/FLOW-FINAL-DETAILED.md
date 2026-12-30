# Zepa Web — Final Flow (Full Detailed)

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


> **Name: Zepa Web** (decided by Smith, 2026-12-29)
> Slogans: **"One declaration, explicit surfaces, per-field control."**
> **"Auto-generate the boring CRUD. Never auto-guess custom actions."**
> Deploy like Go, explicit like Rust, batteries like Django — but one declaration.
> Not a copy: flow, structure, names, and template syntax are Zepa's own.
> Only general ideas (MVT, ORM, admin, migrations) are referenced, the way
> every framework references them. No code, wording, or layout is copied
> from Django, Laravel, Rails, or any other framework.

## Status (honest, 2026-12-29)

| Item | State |
|---|---|
| Core `web` package | 0.1.0 live in registry (package #56 of 56, validate CI green); v2.1 + v2.2 + v2.3 freeze + React/Vue/Inertia/Vite core implemented and test-passed locally, to be re-packed as **0.2.0** (scaffold pin stays `web = "0.1.0"` until 0.2.0 is live) |
| Core size | `packages/web/src/main.zp` ~2,150 lines, pure Zepa, no permissions |
| Tests | `zepa test packages/web` passes on zepa 2.13.0 (routing, forms, ORM, migrations, auth, session, CSRF, login guard, admin, v2.1, v2.2, SPA) |
| HTTP server | **No `http_serve` builtin yet** — today this is a dispatch core (request map → response map), not a runnable server. Design is finished (see §10). Do not claim "runnable server" until the clean-machine curl test passes. |
| Password hashing | Iterated salted SHA-256 today; argon2id PHC format fixed, hash builtin pending. **Ship gate fails** until argon2id/bcrypt lands. |
| Databases | SQLite runs for real (guest `db_*`). Postgres/MySQL/Redis/MongoDB packages are builder/protocol-ready; network drivers need a tcp builtin. |
| Frontend | Inertia page protocol **protocol-compatible by design, adapter verification pending** (clean-machine npm install + first visit + POST redirect); Vite dev/HMR is a 0.2 feature, 0.1.0 quick start is the @ screen blog. No SSR yet. |
| Registry | 56 packages live; database 5 (orm/postgres/mysql/redis/mongodb) + 18 more = 79-package tree test-passed 79/79 locally, push in progress. Index signing pending (checksum-only). |

---

## 1. Core idea — Shape / Action / Screen

Zepa Web is MVT with its own names, because the names should teach the flow:

| Classic MVT | Zepa Web | Where it lives |
|---|---|---|
| Model | **Shape** | `features/<name>/<name>.zp` |
| View | **Action** | Same file as its shape |
| Template | **Screen** | `features/<name>/screens/*.html` |

**Vertical slices.** Everything about "blog" lives in `features/blog/`.
There is no `urls.py` / `views.py` / `models.py` split to jump between
(Django's horizontal layers), and no facade/config sprawl (Laravel's cost).
A small app is one feature, or even one `app.zp` file. Split only when it hurts
(the Go lesson: start in one file).

**Explicit wiring, no magic discovery** (the Rust lesson). If it is not
written in `app.zp`, it does not run. No `INSTALLED_APPS`, no settings split,
no auto-discovery. This also makes the framework AI-agent-friendly: an agent
never has to guess what is wired up — it reads `app.zp`.

**Safety defaults** (non-negotiable): escaped templates, parameterized
queries (`?` bind only, identifiers validated), additive-only migrations,
fail-closed capability-gated builtins, per-field exposure control.

### 1.1 Shape — one declaration, many surfaces, per-field control

One shape declaration generates the table, admin, API, form validation,
and SPA props — but only the surfaces you explicitly opt into, and only
the fields you allow:

```zepa
shape Post:
    title: text required max 120 index unique
    body: text required
    body_html: html sanitize
    published: bool default false
    author: ref User required index
    created_at: datetime auto
    expose: admin, api, form, spa
    readonly: [created_at]
    hide_from_api: [published]
    api_where: published: true
    api_write: [title, body]
    server_set: [author]
    admin_search: [title]
    guard: login
```

Field keywords: `required`, `max`, `index`, `unique`, `ref`, `auto`,
`default`, `html sanitize`. Validation, constraints, indexes, and
relations are all said in the one shape — Django spreads these across
`models.py` + `Meta` + forms + serializers + admin; Zepa Web does not.

Per-field control (this is the security core — see §8):

| Keyword | Meaning |
|---|---|
| `expose: admin, api, form, spa` | Explicit opt-in surfaces. Delete a word, surface gone. No magic. |
| `readonly: [created_at]` | Nobody edits it — not admin, not API, not form. |
| `hide_from_api: [published]` | Field hidden from API/SPA JSON (field-level). |
| `api_where: published: true` | **Row-level** filter: draft rows never reach the public API/SPA at all. Field hiding alone would still leak the draft body — row hiding is separate on purpose. Admin (login-guarded) still sees drafts. |
| `api_write: [title, body]` | Client may write only these fields via API/form (mass-assignment guard). |
| `server_set: [author]` | Value comes from session/token only. A client sending `author: 999` is ignored. Check-time error if it overlaps `api_write`/`readonly`. |
| `admin_search: [title]` | Admin list search fields. |
| `guard: login` | Form create/edit requires login. |
| `ref User` + `on_delete` | Relation. `on_delete` defaults to `restrict`; `cascade`/`set_null`/`set_default` must be explicit. DDL emits `FOREIGN KEY ... ON DELETE ...`. |

Cross-feature relation = explicit import (`import account from
"features/account"`); circular imports are rejected at check time.

`expose: form` in 0.1.0 means generated validation + field generation
only — no auto form routes. You write a manual action and call
`web_shape_validate(shape, data)`, re-rendering with errors + old input.
Auto form routes arrive with the 0.2 admin.

### 1.2 Action — explicit return, never auto-guessed

- `expose: api` generates **auto CRUD routes only**:
  `GET/POST /api/v1/posts`, `GET /api/v1/posts/:id:int`.
- A custom action says explicitly what it returns. There is **no content
  negotiation** — an action never has to guess HTML vs JSON, and tests
  never have to guess either.

```zepa
action home(req):
    posts = Post.where(published: true).order("-id").limit(20)
    return screen("home", {posts: posts})

action post_detail(req):
    post = Post.get(req.param_int("id")) or return not_found()
    return screen("post", {post: post})     # HTML
    # Want API? Write a separate action: return json(post)

route GET  "/"                  -> home
route GET  "/post/:id:int"      -> post_detail        # typed param
route POST "/post"              -> create_post  guard [login, csrf]
route POST "/api/v1/posts/:id:int/publish" -> publish_api guard [token]  # custom API action
# Plain POST /api/v1/posts is auto-generated by expose: api - do not write it manually.
```

Typed route params (`:id:int`): `/post/abc` is a 404/400 from the
framework at dispatch time; the handler receives a real int.
Converting strings is not user code's job.

### 1.3 Route precedence and guards

1. **Manual routes always match before auto routes** (documented, explicit).
2. A route conflict is a **check-time error**, not a runtime surprise.
3. Global guards = `security_headers` only. CSRF / login / token are
   **per-route / per-surface** — CSRF on browser form POSTs, never on
   Bearer-token API POSTs (that would break every API client).
4. Token guard = `Authorization: Bearer` header only; a token carried
   in a cookie is rejected (keeps the CSRF separation honest).

```zepa
app = web_app(
    features: [blog, account],
    db: sqlite(env("DATABASE_URL", "data/app.db")),
    guards: [security_headers],
    port: 8000,
)
web_serve(app)   # needs http_serve builtin — pending, see §10
```

### 1.4 Screen — Zepa's own template syntax

No `{% %}`. Directives start with `@`. Output is `@{...}`. The directive
set is small and fully checked; arbitrary code cannot run in a screen.
Function calls in expressions are rejected by `web_template_check`;
expressions are dotted paths only. `@media` in CSS and email addresses
are left untouched.

```
@layout main
@slot content
  <h1>@{title}</h1>
  @for p in posts
    <h2>@{p.title}</h2>
    @if p.published
      <p>@{p.body}</p>
    @else
      <p>Draft</p>
    @endif
  @endfor
@endslot
```

| Syntax | Meaning |
|---|---|
| `@{post.title}` | Escaped output (default — XSS-safe) |
| `@raw{post.body_html}` | Raw output — **only** for `html` fields, passed through the **allowlist** sanitizer (tags `p br b i em strong a ul ol li code pre blockquote`; attrs `a[href]` http/https/mailto/relative and `code[class]` only; everything else stripped, script/svg/math contents dropped). Raw on a text field = check-time error. |
| `@for p in posts ... @endfor` | Loop |
| `@if cond ... @else ... @endif` | Condition (`not`, `==`, `!=` supported) |
| `@layout main` + `@slot name ... @endslot` + `@yield name` / `@yield` | Layout inheritance (`@block/@endblock` work as slot aliases) |
| `@include "partials/nav"` | Partial |
| `@csrf` | CSRF hidden field inside a form |
| `@url "post_detail" id=post.id` | Reverse route by name |
| `{{key}}` | Legacy escaped output — deprecated (check warning in 0.2.0, removed in 0.3.0); write `@{key}` |

Distinct end tags only (`@endfor/@endif/@endblock/@endslot`); a bare
`@end` is a check error — humans and AI agents can always see which
block closes where. Missing screen variable: dev raises with file+line,
prod renders empty.

---

## 2. File structure

```
myapp/
  zepa.toml              # project + web version pin: web = "0.1.0" (pin only live versions)
  app.zp                 # THE entry — features, db, guards, port
  schema.lock            # project root, in version control (never under data/)
  migrations/            # migration plans, reviewed before apply
  features/
    blog/
      blog.zp            # shapes + actions + routes together
      screens/
        home.html
        post.html
    account/
      account.zp         # register / login / logout
      screens/login.html
  shared/
    layout.html
    guards.zp
  public/                # static css/js/img — embedded at ship time
  frontend/              # OPTIONAL React/Vue + Vite (see §7)
    package.json
    vite.config.js
    src/main.jsx
    src/Pages/Posts/Index.jsx
  data/
    app.db               # database file only (gitignore)
  tests/
    blog_test.zp
```

Rules:

- Scaffold is small: `app.zp` + one feature + one layout. Not ten files.
- `schema.lock` lives at the root in git. `data/` is gitignored and
  holds only the DB file — the lock must never be lost with it.
- Migration plans live in `migrations/` so they can be reviewed in a PR.
- One feature folder = one vertical slice. Cross-feature imports are explicit.

### Repository structure (framework itself)

Smith's decision: Zepa Web ships as its own repo, plus a docs repo,
plus the registry package, plus an entry in main Zepa docs.

```
Repo: ZepaLang-Dev/zepa-web        (org repo, public, MIT)
  README.md / README_MM.md         # Zepa Web, flow, quick start, honest limits
  DESIGN.md                        # this document
  src/main.zp                      # web core (synced with registry web package)
  starter/                         # blog starter = `zepa web new` template
  starter-frontend/{react,vue}/    # Inertia + Vite starters
  examples/blog/
  tests/
  docs/ EN + MM
  .github/workflows/               # test + validate
  LICENSE (MIT)
  Topics: zepa, web-framework, mvt

Repo: ZepaLang-Dev/zepa-web-docs   (docs web, EN + MM)
Registry: web package (zepa add web) — install route, version-synced with repo tag
Main Zepa: docs entry + README link + Discussion #28 update
```

Push route: Browser / GitHub web UI only, direct to main (Smith's rule).

---

## 3. Developer flow — start to ship

```
1. zepa web new myapp        scaffold app.zp + blog feature + layout
2. edit features/blog/blog.zp   shape + actions + routes
3. edit screens/*.html          @ syntax screens
4. zepa web dev              dev server + hot reload + migration preview + request log
5. zepa web check            route/screen/shape/guard errors, no server
6. zepa web routes           full resolved route table (auto + manual + admin)
7. zepa web test             test_client, no server needed
8. zepa web ship             check gate, then ONE binary
```

### Commands (6)

| Command | What it does |
|---|---|
| `zepa web new myapp` | Scaffold: `app.zp`, one feature, layout, tests, `zepa.toml` with web pin |
| `zepa web dev` | Dev server (127.0.0.1 default), hot reload, migration preview, request log (method/path/status/duration ms), Vite proxy when `frontend/` exists |
| `zepa web check` | Check-time errors without running: duplicate route/name, bad param type, unknown guard, shape field refs, screen directive balance, raw-on-non-html, server_set overlap, circular imports |
| `zepa web routes` | Print the resolved route table — auto CRUD + manual + admin — so precedence is never a guess |
| `zepa web test` | Run tests with `test_client(app)`; no socket, no server |
| `zepa web ship` | Run the ship gate; if it passes, build one binary (runtime + app + `public/` embedded) |

```zepa
# tests/blog_test.zp — plain functions, testable without a server
client = test_client(app)
res = client.get("/")
assert res.status == 200
assert "Hello" in res.body
```

Test helpers include login + CSRF helpers (`web_test_login_headers`,
`web_test_csrf_value`) so guarded routes are testable too.

### Ship gate — `zepa web ship` FAILS if any of these is true

- Weak password hashing (not argon2id/bcrypt)
- Debug mode on
- `schema.lock` missing
- Any `zepa web check` error
- Missing/weak secret

Dev mode warns instead of failing, so local work is never blocked —
but a weak build can never be shipped by accident.

### Migrations — three tiers

| Tier | Examples | Behaviour |
|---|---|---|
| Safe | Add column with default, add table, add index | Confirm → auto-apply |
| Review | Rename, tighten constraint (`max 120` → `max 80`), change type | Show data impact, separate explicit confirm. Rename is never silently drop+add. |
| Blocked | Drop column/table | Manual plan edit only, never auto |

Ship binary startup: apply **additive** migrations only, after backing
up the SQLite file first. Destructive changes never happen at startup.

### API standard

```json
{ "error": { "code": "not_found", "message": "Post not found / Post မရှိပါ" } }
{ "data": [...], "next_cursor": "..." }
```

- One error envelope for auto API and custom `json()` alike.
- Cursor pagination envelope from the start: limit **20 default,
  100 max** (`web_api_list`/`web_admin_page`/`web_api_select_page`);
  an unbounded list is never emitted (SQLite 10k-row cap).
- Versioning `/api/v1/` from day one — adding it later is a breaking change.

### Observability

- Dev error page: file + line detail, EN/MM. Prod error page: generic, no stack.
- Request log in `zepa web dev`: method, path, status, duration ms.
- Handler error → 500, no stack leak to the client, error to stderr, server stays up.

---

## 4. Request flow (runtime)

```
HTTP request
  -> http_serve builtin (pending, §10): parse, caps, permission gate
  -> route match
       manual routes first, then auto CRUD, then admin
       typed params (:id:int), 404 vs 405 + Allow header
  -> global guards (security_headers)
  -> per-route guards (login / csrf / token, as declared)
  -> action(req)  — plain function
       -> shape query (parameterized ? bind, identifiers validated)
       -> return screen(...)  -> @ syntax render, escaped
          OR json(...)        -> API envelope
          OR web_page(...)    -> Inertia page for React/Vue (§7)
          OR redirect(...)
  -> response (+ security headers always)
```

Request object: method, path, query, form, JSON body, headers
(lower-cased), typed params, session user. Response: status, body,
headers; host computes `content-length`.

Admin is a generated feature from `expose: admin` shapes at `/admin`,
login-guarded — list (with `admin_search`), form fields, drafts visible
to admins only. Nothing extra to install or wire.

---

## 5. Databases — all of them, honestly staged

Smith's requirement: every database, MongoDB included from the start.
Reality: only SQLite can run today, because the others need a tcp
builtin for network drivers. So the packages are built and tested as
builders/protocols now, and become drivers when tcp lands. The shape
API stays the same; dialect differences are not hidden where they
would leak (MongoDB has no SQL migration, Redis has no tables).

| Database | Package | State |
|---|---|---|
| SQLite | `sqlite` + `orm` | **Runs for real** via guest `db_open/db_exec/db_query`: one statement, positional bind-only, read-only query path, authorizer denies ATTACH/VACUUM INTO/vtab/readfile/writefile/load_extension/PRAGMA writes, caps 8 handles / 64 KiB / 10k rows / 10 s, workspace-confined path, fail-closed untrusted/WASM |
| ORM | `orm` | Model/field, `belongs_to`/`has_many`/`many_to_many` + join DDL, queryset filter/exclude/order/limit/offset/select_related, migration diff additive + warnings, `?` bind only. Test pass + real SQLite round-trip pass. |
| PostgreSQL | `postgres` | DSN parse/build/redact, `?` → `$1` placeholders, identifier quoting, DDL types, upsert `ON CONFLICT`, transactions. 77 asserts pass. Driver pending tcp. |
| MySQL | `mysql` | DSN, placeholders, quoting, InnoDB/utf8mb4 DDL, upsert `ON DUPLICATE KEY`, transactions. 79 asserts pass. Driver pending tcp. |
| MongoDB | `mongodb` | URI, filter/update operators, aggregation pipeline, indexes, BSON-ish JSON, command docs. 95 asserts pass; real zepa test pass in the 79-package tree. Driver pending tcp. |
| Redis | `redis` | RESP2 encode/decode (Myanmar UTF-8 byte-correct), command builders, pub/sub, cache-aside, lock plan. Test pass. Driver pending tcp. |

All five database packages are in the 79-package registry tree
(56 live + db 5 + 18 more), test-passed 79/79 locally.

Config is one line in `app.zp`, env-overridable for production:

```zepa
db: sqlite(env("DATABASE_URL", "data/app.db"))
```

---

## 6. Packages the framework stands on

Registry today: **56 live** (validate CI green), **79 test-passed**
locally (push in progress). The framework core uses the same
conventions as the registry: flat export prefixes, `?` bind,
checksum-verified index (signing pending, never claimed verified).

Most relevant to Zepa Web: `web`, `orm`, `sqlite`, `postgres`, `mysql`,
`mongodb`, `redis`, `router`, `template`, `validate`, `cookies`,
`headers`, `jwt`, `auth`, `oauth`, `rest`, `cors`, `openapi`, `rss`,
`seo`, `webhook`, `pagination`, `cache`, `queue`, `retry`, `i18n`,
`slug`, `password`, `cli`, `terminal`, `cron`, `json`, `http`, `env`,
`log`, `test`, `s3`, `faker`.

Honest package limits (examples): `rag` is keyword scoring (no
embeddings), `qr` is payload text (no matrix), `push`/`s3`/`modbus`/
`ble`/`nmea` are payload/frame builders (no network/radio driver),
`s3` has no SigV4 yet, `auth` hashing is iterated SHA-256 until the
argon2id builtin, `faker` is deterministic (never for secrets).

---

## 7. Frontend — React / Vue / Inertia / Vite

Smith's requirement: usable with React, Vue, Inertia, Vite tooling.
Design (Laravel + Inertia lesson, Zepa shape): **Zepa stays the
server** — routing, guards, session/CSRF, shapes/DB. React or Vue owns
the browser UI. There is no separate API + client router to keep in
sync: an action returns a **page** (component + props), exactly like a
Screen action returns HTML.

```zepa
frontend = web_frontend("react", "src/main.jsx", {
    "mode": "prod", "version": "v1",
    "shared": {"auth": {"user": user}, "csrf_token": csrf}})

fn home(request):
    return web_page("Posts/Index",
        {"posts": web_shape_props(post_shape, posts), "title": "Posts"},
        request, frontend, manifest)
```

How it works:

- **First visit** → HTML shell: Vite asset tags + mount div with the
  page object in `data-page` (attribute-escaped JSON).
- **Later visits** (`X-Inertia: true`, sent by the official
  `@inertiajs/react` / `@inertiajs/vue3` adapters) → JSON page object
  `{component, props, url, version}` + `X-Inertia`/`Vary` headers.
  Protocol-compatible by design; **adapter verification pending**
  (clean-machine `npm install` + first visit + POST redirect test).
  No custom client router is planned.
- **Stale asset version** on GET → `409` + `X-Inertia-Location`
  (adapter does a full reload).
- **Partial reloads** (`X-Inertia-Partial-Data`) send only requested
  props; `web_lazy(fn)` props evaluate only when sent; `errors`
  always survives the partial filter.
- **Redirects**: `web_page_redirect` → 303 after PUT/PATCH/DELETE, else 302.
- **Props safety**: `web_shape_props` = `api_where` row filter +
  `hide_from_api` field hiding, and shapes can `expose: [..., "spa"]`.
  A draft row/body can no more leak to React than to the API.

### Vite

- **Dev (0.2 feature):** Vite on `http://127.0.0.1:5173` (HMR). Zepa serves the
  shell; asset tags emit `@vite/client` + entry (+ React refresh
  preamble for `@vitejs/plugin-react`). The dev-proxy decision:
  `/@vite/ /@fs/ /@id/ /node_modules/ /src/`, entry and `.hot-update.`
  paths, and the HMR websocket go to Vite; page/API/auth routes
  always stay with Zepa.
- **Prod:** `vite build` → `public/build/.vite/manifest.json`. Asset
  tags emit hashed CSS, `modulepreload` for imported chunks, and the
  entry script under `base` (default `/build/`).
- `web_vite_config(...)` generates `vite.config.js` (react/vue/svelte
  plugin, manifest build, `/api` + auth proxy). `web_frontend_check`
  validates config + manifest entry before ship.

### Starters

`starter-frontend/react/` and `starter-frontend/vue/`: `package.json`
(Inertia adapter + Vite plugin), `vite.config.js`,
`src/main.jsx|ts` (`createInertiaApp`, glob page resolve),
`src/Pages/Posts/Index.jsx|vue` (props + shared auth).

### Honest frontend limits

1. No `http_serve` yet — the dev proxy is a tested decision function;
   socket/websocket execution lands with `http_serve` / `zepa web dev`.
2. No SSR yet: first paint is shell + client hydration. A Node SSR
   sidecar is a later phase, not claimed.
3. The app reads the Vite manifest (`from_json`); `zepa web ship`
   will embed it. File uploads/progress, deferred-props streaming,
   prefetch headers: later adapter features.

---

## 8. Security model (summary)

| Threat | Defence |
|---|---|
| XSS via template | Escaped `@{}` by default; `@raw{}` only on `html` fields + sanitize; check-time rejection otherwise |
| SQL injection | Parameterized `?` bind only; identifiers validated; SQLite authorizer denies dangerous statements |
| Mass assignment | `api_write` allowlist + `server_set` from session/token; client-sent server fields dropped |
| Draft/data leak | `api_where` row filter + `hide_from_api` field hiding, applied to API **and** SPA props; admin login-guarded |
| CSRF | Per-route `csrf` guard on browser POSTs, accepting the `@csrf` form field **or** the `X-CSRF-TOKEN` header (Inertia XHR); token guard header-only, cookie token rejected |
| CORS | Same-origin by default; cross-origin opt-in exact origins only (`web_cors`/`web_cors_guard`, preflight handled); `Access-Control-Allow-Origin: *` is **never** emitted on credentialed requests (check error) |
| Session fixation / theft | Server-side SQLite `sessions` row (cookie = opaque id only, row stores `sha256(id)`), **login rotates** the id, logout deletes the row, expiry 14 days; HttpOnly + SameSite=Lax always, Secure in prod/https only |
| Unbounded list | Auto API/admin lists paginate: limit 20 default, 100 max, `{data, next_cursor}` envelope |
| Brute force | Login throttle: 5 failures / 15 min locks the key 15 min; correct password during lockout still denied |
| Weak password storage | Ship gate fails until argon2id/bcrypt builtin; PHC format already fixed |
| Accidental destructive migration | Three tiers; drop is manual-only; startup applies additive only, after backup |
| Untrusted code | Capability-gated builtins (`network:listen`, db, crypto) fail closed in untrusted/WASM mode |
| Error/stack leak | Prod generic error page; handler 500 without stack; dev detail EN/MM only in dev |
| Oversized/malformed request | Header 64 KiB, body 1 MiB (413), header count 100, read timeout 10 s, handler timeout 30 s, max 128 connections, malformed → 400, chunked → 411/501 until implemented (never guess) |

Auth build order (never ship account features before the base exists):

1. `http_serve` minimal (GET/POST, headers, body limit, timeout)
2. Session (HttpOnly + SameSite + Secure) + CSRF
3. Password hashing argon2id/bcrypt — ship fails until done
4. Only then the account feature (register/login/logout)

---

## 9. What was borrowed, what was refused

| From | Borrowed (general idea) | Refused (the cost) |
|---|---|---|
| Django | MVT clarity, ORM + migrations, auto admin, auth/CSRF batteries | Magic discovery, settings sprawl, horizontal file split, `{% %}` syntax |
| Laravel | Friendly CLI, scaffolding, Inertia-style SPA pages | Facade magic, config sprawl, MVC controller ceremony |
| Go | One binary deploy, start in one file, explicit errors | Verbosity, weak templates |
| Rust | Check-time errors, explicit wiring | Steep learning curve |
| Node | API-first, hot reload, Vite ecosystem | Callback chaos, dependency bloat |

Zepa's own: one-declaration-many-surfaces with per-field control,
vertical slices, Shape/Action/Screen names, `@` screen syntax,
manual-beats-auto routing with a printed route table, EN/MM errors,
plain-function actions testable without a server, permission-gated
fail-closed builtins, AI-agent-friendly explicitness.

Single-binary honesty: the shipped binary is the Zepa runtime + app
bundle. It is not claimed to be as fast as Go.

---

## 10. `http_serve` — the one missing builtin (design finished)

Goal: turn the dispatch core into a runnable server without giving
guest code raw sockets.

```
http_serve(port, handler) -> never returns (until Ctrl-C / shutdown)
  handler(request_map) -> response_map
  request_map  = {method, path, query, headers, body, params:{}, user:""}
                 exactly the web_request shape, headers lower-cased
  response_map = {status, body, headers}   exactly the web_response shape
```

App side stays one line: `http_serve(8000, app)`.

Safety contract (fail-closed, mirrors guest SQLite rules):

- Permission `network:listen` required; denied in untrusted/WASM mode.
- Bind `127.0.0.1` by default; `0.0.0.0` only via explicit
  `http_serve_on(host, port, handler)` + permission prompt/`--yes`.
- Caps: header block 64 KiB, body 1 MiB (413), header count 100,
  read timeout 10 s, handler timeout 30 s (500 + log, server stays up),
  max concurrent connections 128, keep-alive off in v1.
- HTTP/1.1 only in v1; malformed request → 400; chunked bodies →
  411/501 until implemented. Never guess.
- Handler panic/error → 500 text, no stack leak; error to stderr.
- Host computes `content-length`; `connection: close`.
- No TLS in v1 (reverse-proxy story; dev-server warning on start,
  like Django's runserver warning).
- Graceful Ctrl-C; port-in-use = clear error, non-zero exit.

Implementation order:

1. Rust host: `TcpListener` loop + parser + caps + fuzz tests,
   guest builtin registration + permission gate.
2. Seed/VM parity decision: server is host-only in v1 (like `db_*`
   guest builtins); the B4 seed does not need it. Document honestly.
3. `zepa web dev` CLI + starter wiring; clean-machine curl test:
   `GET /` 200, POST form + CSRF, 404/405, oversized body 413.
3b. Static serving is **v1 scope**, not later: embedded `public/`
   read-only, path-traversal guard, content-type by extension,
   hashed-asset immutable cache + etag/304 (pure core:
   `web_static_serve`, test-passed). Without it the shipped
   binary embeds files the browser can never reach.
4. Later: keep-alive, TLS (rustls), websocket/upgrade (Vite HMR
   dev proxy execution is therefore a 0.2 feature), reload, workers.

Related server audit note: a dev-grade `web_serve` already exists in
the wider codebase (127.0.0.1 hardcoded, plain HTTP, sequential,
query handling incomplete) and migration + health endpoints exist;
the batches are S1 host+query → S2 signals → S3 TLS → S4 concurrency
→ S5 coverage. The framework's public contract is the design above.

---

## 11. Phases — scope cut (do not build everything in 0.1.0)

Principle: **prove one surface end-to-end on the blog, then add the
next surface.** "One declaration, many surfaces" can be proven with
the form surface alone; the rest then follows the same pattern.

| Phase | In | Not yet |
|---|---|---|
| **0.1.0 MVP** | `http_serve` minimal **+ static serving**, SQLite, Shape+Action+Screen blog end-to-end (@ screen quick start only), HTML form + CSRF, server-side session login, argon2id, migration safe-add only, `new/dev/check/test`, single binary (`public/` embedded) | Postgres/MySQL/Mongo/Redis drivers (builder-ready wording only), auto API, admin polish, Vite dev/HMR |
| **0.2** | Auto API (`expose: api`, `/api/v1/`, token guard), admin basic (list/search/form from shape), relations queryset, `expose: spa` + Inertia/Vite dev (core already implemented locally; adapter npm verification first), web package 0.2.0 re-pack | Bulk admin, audit log |
| **0.3** | Postgres driver (after tcp builtin), admin filter/order/pagination, migration rename/review flow | MySQL/Mongo/Redis drivers |
| **Later** | MySQL/MongoDB/Redis drivers, TLS, keep-alive, workers, SSR sidecar, uploads/progress, deferred props, registry index signing | — |

Current position against the plan: dispatch core + v2.1 + v2.2 + SPA
core are implemented and test-passed locally ahead of phase order;
the gating items are `http_serve` and the argon2id builtin. Registry
`web` 0.1.0 is live; 0.2.0 re-pack (v2.1+v2.2+SPA) is the next push,
then the separate framework repo + docs repo + main Zepa entry.

---

## 12. Decisions log

| Date | Decision | By |
|---|---|---|
| 2026-12-28 | Web framework pre-built: routing/ORM/migrations/admin/auth/session/CSRF/templates/forms dispatch core, test pass | Smith order |
| 2026-12-29 | Django-like batteries, but simpler; Laravel pros + Django pros, cons fixed | Smith |
| 2026-12-29 | MVT over MVC (clearer, admin fits, easier to teach); own names Shape/Action/Screen | Smith asked, recommendation accepted |
| 2026-12-29 | Flow must not look like a Django copy — vertical slices, one declaration | Smith |
| 2026-12-29 | Own template syntax, no `{% %}` — `@` directives, `@{}` output | Smith |
| 2026-12-29 | Name: **Zepa Web** | Smith |
| 2026-12-29 | Separate framework repo + separate docs repo + main Zepa entry | Smith |
| 2026-12-29 | Databases all, MongoDB from the start | Smith |
| 2026-12-29 | React/Vue/Inertia/Vite must be usable | Smith |
| 2026-12-29 | v2.1 patches: per-field expose, auto-CRUD-only, manual>auto, per-route guards, auth order, migration tiers, ship gate, scope phases | Review file, accepted |
| 2026-12-29 | v2.2 patches: `api_where` row filter, `server_set`, raw allowlist, distinct end tags, form=validation only, `on_delete` restrict, secure-cookie prod only, login throttle, token header-only | Review file, implemented |

## 13. v2.3 freeze patch (implemented locally, 2026-12-29)

Design is frozen. No new surfaces until, in order: `http_serve`
minimal + static serving + clean-machine curl test, argon2id
builtin, blog MVP end-to-end on a clean machine, Inertia adapter
npm verification (install + first visit + POST 303). Only then
repo public + registry 0.2.0 + docs announce.
**Implemented locally != verified != shipped.**

1. Example fixed: `POST /api/v1/posts` is auto-generated; the
   manual example is `POST /api/v1/posts/:id:int/publish`, and a
   manual route duplicating an auto CRUD route is now a
   `web_check` error (`web_auto_route_specs`).
2. Sanitize = allowlist (tags/attrs in §1.4). Blocklist removed;
   SVG/MathML/`java\tscript:` bypass payloads are test cases.
   Escaped `@{}` stays the default; a host builtin sanitizer is
   still preferred long-term.
3. `http_serve` v1 includes static serving (§10 step 3b).
   Keep-alive/TLS/websocket later; Vite dev/HMR is 0.2, the
   0.1.0 quick start shows the @ screen blog only.
4. Inertia: protocol-compatible by design, adapter verification
   pending (wording fixed everywhere it was claimed verified).
5. CSRF guard accepts form field + `X-CSRF-TOKEN` header. CORS
   same-origin default, opt-in exact origins, preflight in
   `web_cors`; never `Allow-Origin: *` with credentials.
6. Session = server-side SQLite `sessions` table, cookie holds
   only the opaque id (row stores its sha256), login rotates,
   logout deletes, expiry 14 days (`web_session_create/rotate/
   invalidate/lookup`). Signed-token helpers remain for tests/
   compat and are not the session design.
7. Template: `@{}` canonical, `{{key}}` legacy deprecated
   (check warning now, removal 0.3.0). Quote rule enforced by
   `web_template_check`: strings quoted, identifiers unquoted.
8. Pagination: limit 20 default / 100 max, cursor envelope on
   auto API + admin lists; unbounded lists never emitted.
9. One model: `web_shape_orm(shape, name)` compiles a Shape to
   the `orm` package model map (verified against the real orm
   package: DDL + queryset SQL). No second Model to learn.
10. Repo tag = source of truth; registry package published from
    it by script (`tools/publish-from-repo.sh` in the repo tree),
    never hand-copied. Scaffold pins live versions only
    (`web = "0.1.0"` until 0.2.0 is actually live).

Verify: `zepa test packages/web` on zepa 2.13.0 passes
(v0.1 + v2.1 + v2.2 + SPA + v2.3 freeze asserts), `zepa check`
valid, `zepa fmt --check` clean. Honest limits unchanged:
no `http_serve` builtin yet (dispatch + static-decision core),
iterated SHA-256 hashing with ship gate blocking, SQLite the
only runnable DB, Inertia adapter npm-unverified, registry
index signing pending.
