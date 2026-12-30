# Zepa Web — Final Flow (အသေးစိတ် အပြည့်အစုံ)

> **အခြေအနေ update (2026-12-31):** အောက်က status claim
> တွေက historical ပါ (2026-12-29 ရေး)၊ ဒီ note က
> အစားထိုးတယ်; design history ကို ဒီအတိုင်း ထားတယ်။
> အခု: Zepa v2.14.0 Latest (Linux + Windows binary, macOS
> ကျန်သေး, `self_hosted=false`, B4 Linux + Windows partial);
> `http_serve` က master မှာ v2.15 အတွက်၊ v2.14 ထဲ မပါ;
> registry live 79 packages, `web` 0.2.0 (ကျန်တာ 0.1.0),
> signing ကျန်သေး; Zepa Web dispatch core က v2.14 ထဲ;
> argon2id ကျန်သေး (အခု iterated SHA-256); SQLite run ရ,
> postgres/mysql/redis/mongodb builder/protocol-ready,
> TCP driver လို; Inertia adapter verification ကျန်သေး။


> **နာမည်: Zepa Web** (Smith ဆုံးဖြတ်၊ 2026-12-29)
> Slogan: **"One declaration, explicit surfaces, per-field control."**
> (ကြေညာချက် တစ်ခုတည်း၊ surface ကို အတိအလင်း ရွေး၊ field အလိုက် ထိန်း)
> **"Auto-generate the boring CRUD. Never auto-guess custom actions."**
> (ပျင်းစရာ CRUD ကို auto ထုတ်၊ custom action ကို ဘယ်တော့မှ auto မခန့်မှန်းနဲ့)
> Go လို deploy, Rust လို explicit, Django လို batteries — ဒါပေမယ့် declaration တစ်ခုတည်း။
> Copy မဟုတ်: flow, structure, နာမည်, template syntax အကုန် Zepa ကိုယ်ပိုင်။
> General idea (MVT, ORM, admin, migration) ပဲ ref ယူတာ — framework တိုင်း ယူသလိုပဲ။
> Django/Laravel/Rails က code, စာသား, layout ဘာမှ မကူးပါ။

## အခြေအနေ (honest, 2026-12-29)

| အချက် | အခြေအနေ |
|---|---|
| Core `web` package | Registry မှာ 0.1.0 live (package #56/56, validate CI green)။ v2.1 + v2.2 + React/Vue/Inertia/Vite core က local မှာ implement + test pass ပြီးပြီ၊ **0.2.0** အဖြစ် re-pack လုပ်ရမယ် |
| Core အရွယ် | `packages/web/src/main.zp` ~1,591 lines, pure Zepa, permission မလို |
| Test | zepa 2.13.0 မှာ `zepa test packages/web` pass (routing, forms, ORM, migration, auth, session, CSRF, login guard, admin, v2.1, v2.2, SPA) |
| HTTP server | **`http_serve` builtin မရှိသေး** — အခုက dispatch core ပဲ (request map → response map), runnable server မဟုတ်သေး။ Design ပြီးပြီ (§10)။ Clean-machine curl test pass မချင်း "runnable server" လို့ မပြောရ |
| Password hashing | အခု iterated salted SHA-256။ Argon2id PHC format သတ်မှတ်ပြီး၊ hash builtin ကျန်။ Argon2id/bcrypt မရမချင်း **ship gate fail** |
| Database | SQLite တကယ် run ရ (guest `db_*`)။ Postgres/MySQL/Redis/MongoDB package တွေက builder/protocol ready, network driver က tcp builtin လိုသေး |
| Frontend | Inertia-compatible page protocol + Vite dev/prod asset handling implement + Zepa ဘက် test pass။ JS starter တွေက template (offline prep မို့ `npm install` မလုပ်ရသေး)။ SSR မပါသေး |
| Registry | 56 package live။ Database ၅ ခု + ၁၈ ခု = 79-package tree local test 79/79 pass, push လုပ်နေဆဲ။ Index signing pending (checksum-only) |

---

## 1. Core idea — Shape / Action / Screen

Zepa Web က MVT ကို ကိုယ်ပိုင်နာမည်နဲ့ သုံးတယ် — နာမည်က flow ကို သင်ပေးရမယ်:

| Classic MVT | Zepa Web | နေရာ |
|---|---|---|
| Model | **Shape** | `features/<name>/<name>.zp` |
| View | **Action** | Shape နဲ့ file တစ်ခုတည်း |
| Template | **Screen** | `features/<name>/screens/*.html` |

**Vertical slice.** "blog" နဲ့ ပတ်သက်သမျှ `features/blog/` ထဲမှာ အကုန်စု။
Django လို `urls.py`/`views.py`/`models.py` ခွဲပြီး ခုန်စရာ မလို၊
Laravel လို facade/config ရှုပ်တာလည်း မရှိ။
App သေးရင် feature တစ်ခု၊ ဒါမှမဟုတ် `app.zp` တစ်ခုတည်းက စ။
နာလာမှ ခွဲ (Go lesson: file တစ်ခုက စ)။

**Explicit wiring, magic discovery မရှိ** (Rust lesson). `app.zp` မှာ
မရေးရင် မ� run ဘူး။ `INSTALLED_APPS` မရှိ၊ settings ခွဲတာ မရှိ၊
auto-discovery မရှိ။ AI agent အတွက်လည်း ကောင်းတယ် — ဘာတွေ
wire လုပ်ထားလဲ ခန့်မှန်းစရာ မလို၊ `app.zp` ကို ဖတ်ရုံပဲ။

**Safety defaults** (မဖျက်ရ): escaped template, parameterized query
(`?` bind ပဲ, identifier validate လုပ်ပြီး), additive-only migration,
fail-closed capability-gated builtin, per-field exposure control။

### 1.1 Shape — declaration တစ်ခုတည်း, surface အများ, field အလိုက် ထိန်း

Shape တစ်ခုကြေညာရင် table, admin, API, form validation, SPA props
ရတယ် — ဒါပေမယ့် ကိုယ် explicit opt-in လုပ်တဲ့ surface ပဲ၊
ကိုယ် ခွင့်ပြုတဲ့ field ပဲ:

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

Field keyword: `required`, `max`, `index`, `unique`, `ref`, `auto`,
`default`, `html sanitize`။ Validation, constraint, index, relation
အကုန် shape တစ်ခုတည်းမှာ ပြောတယ်။ Django မှာ ဒါတွေက `models.py`
+ `Meta` + forms + serializers + admin ခွဲနေရတယ် — Zepa Web မှာ မခွဲဘူး။

Per-field control (security core — §8 ကြည့်):

| Keyword | အဓိပ္ပာယ် |
|---|---|
| `expose: admin, api, form, spa` | Explicit opt-in surface။ စကားလုံး ဖျက်ရင် surface ပျောက်။ Magic မရှိ |
| `readonly: [created_at]` | ဘယ်သူမှ edit မရ — admin/api/form အကုန် |
| `hide_from_api: [published]` | API/SPA JSON မှာ field ဖျောက် (field-level) |
| `api_where: published: true` | **Row-level** filter: draft row က public API/SPA ဆီ လုံးဝ မရောက်။ Field ဖျောက်ရုံနဲ့ draft body ပေါက်နိုင်လို့ row ဖျောက်တာ သီးသန့် ခွဲထားတာ။ Admin (login-guarded) က draft မြင်ရတယ် |
| `api_write: [title, body]` | Client က API/form ကနေ ဒီ field တွေပဲ ရေးလို့ရ (mass-assignment guard) |
| `server_set: [author]` | တန်ဖိုးက session/token ကနေပဲ ယူ။ Client က `author: 999` ပို့လည်း ပယ်တယ်။ `api_write`/`readonly` နဲ့ ထပ်ရင် check-time error |
| `admin_search: [title]` | Admin list search field |
| `guard: login` | Form create/edit က login လိုတယ် |
| `ref User` + `on_delete` | Relation။ `on_delete` default က `restrict`, `cascade`/`set_null`/`set_default` က explicit ရေးရမယ်။ DDL မှာ `FOREIGN KEY ... ON DELETE ...` ထွက်တယ် |

Cross-feature relation ဆို explicit import လိုတယ်
(`import account from "features/account"`), circular import ကို
check-time မှာ ပယ်တယ်။

0.1.0 မှာ `expose: form` ဆိုတာ generated validation + field
generation ပဲ — auto form route မဟုတ်။ Manual action ရေးပြီး
`web_shape_validate(shape, data)` ခေါ်, error + old input နဲ့
ပြန် render လုပ်တယ်။ Auto form route က 0.2 admin နဲ့ လာမယ်။

### 1.2 Action — explicit return, auto-guess လုံးဝ မလုပ်

- `expose: api` က **auto CRUD route ပဲ** generate လုပ်တယ်:
  `GET/POST /api/v1/posts`, `GET /api/v1/posts/:id:int`။
- Custom action က ဘာပြန်မလဲ explicit ရေးတယ်။ **Content
  negotiation မရှိ** — action က HTML လား JSON လား ခန့်မှန်းစရာ
  မလို၊ test ကလည်း ခန့်မှန်းစရာ မလို။

```zepa
action home(req):
    posts = Post.where(published: true).order("-id").limit(20)
    return screen("home", {posts: posts})

action post_detail(req):
    post = Post.get(req.param_int("id")) or return not_found()
    return screen("post", {post: post})     # HTML
    # API လိုချင်ရင် သီးသန့် action ရေးပါ: return json(post)

route GET  "/"                  -> home
route GET  "/post/:id:int"      -> post_detail        # typed param
route POST "/post"              -> create_post  guard [login, csrf]
route POST "/api/v1/posts/:id:int/publish" -> publish_api guard [token]  # custom API action
# Plain POST /api/v1/posts က expose: api က auto-generate လုပ်တယ် — manual မရေးပါနဲ့
```

Typed route param (`:id:int`): `/post/abc` ဆို framework က
dispatch-time မှာ 404/400 ပြန်တယ်၊ handler က int အစစ် ရတယ်။
String ကို int ပြောင်းတာက user code တာဝန် မဟုတ်ဘူး။

### 1.3 Route precedence နဲ့ guards

1. **Manual route က auto route ထက် အမြဲ အရင်စစ်** (document မှာ အတိအလင်း)
2. Route conflict ဆို runtime surprise မဟုတ်, **check-time error**
3. Global guard = `security_headers` ပဲ။ CSRF/login/token က
   **per-route/per-surface** — CSRF က browser form POST အတွက်,
   Bearer-token API POST အတွက် မဟုတ် (ရှိရင် API client အကုန် ကျိုးမယ်)
4. Token guard = `Authorization: Bearer` header ပဲ။ Cookie နဲ့
   သယ်လာတဲ့ token ကို reject လုပ်တယ် (CSRF separation ကို ထိန်းဖို့)

```zepa
app = web_app(
    features: [blog, account],
    db: sqlite(env("DATABASE_URL", "data/app.db")),
    guards: [security_headers],
    port: 8000,
)
web_serve(app)   # http_serve builtin လို — pending, §10 ကြည့်
```

### 1.4 Screen — Zepa ကိုယ်ပိုင် template syntax

`{% %}` မသုံးဘူး။ Directive က `@` နဲ့ စတယ်။ Output က `@{...}`။
Directive set သေးသေးပဲ အကုန် check လုပ်တယ်၊ arbitrary code
screen ထဲ မ� run နိုင်ဘူး။ Expression မှာ function call ကို
`web_template_check` က reject လုပ်တယ်၊ dotted path ပဲ ရတယ်။
CSS ထဲက `@media` နဲ့ email address ကို ထိမထားဘူး။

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

| Syntax | အဓိပ္ပာယ် |
|---|---|
| `@{post.title}` | Escaped output (default — XSS ကာ) |
| `@raw{post.body_html}` | Raw output — `html` field အတွက်ပဲ, **allowlist** sanitizer ဖြတ်ပြီး (tag `p br b i em strong a ul ol li code pre blockquote`, attr `a[href]` http/https/mailto/relative နဲ့ `code[class]` ပဲ, ကျန်တာ strip, script/svg/math content ပယ်)။ Text field မှာ raw ဆို check-time error |
| `@for p in posts ... @endfor` | Loop |
| `@if cond ... @else ... @endif` | Condition (`not`, `==`, `!=` ပါ) |
| `@layout main` + `@slot name ... @endslot` + `@yield name` / `@yield` | Layout inheritance (`@block/@endblock` က slot alias) |
| `@include "partials/nav"` | Partial |
| `@csrf` | Form ထဲ CSRF hidden field |
| `@url "post_detail" id=post.id` | နာမည်နဲ့ reverse route |
| `{{key}}` | Legacy escaped output — deprecated (0.2.0 check warning, 0.3.0 ဖျက်), `@{key}` ရေးပါ |

Distinct end tag ပဲ (`@endfor/@endif/@endblock/@endslot`), bare
`@end` ဆို check error — လူ ရော AI agent ရော ဘယ် block ပိတ်လဲ
အမြဲ မြင်ရတယ်။ Screen variable ပျောက်နေရင် dev မှာ file+line
နဲ့ raise, prod မှာ empty render။

---

## 2. File structure

```
myapp/
  zepa.toml              # project + web version pin: web = "0.1.0" (live version ပဲ pin)
  app.zp                 # THE entry — features, db, guards, port
  schema.lock            # root မှာ, version control ထဲ (data/ အောက် မဟုတ်)
  migrations/            # migration plan များ, review လုပ်ဖို့
  features/
    blog/
      blog.zp            # shapes + actions + routes အတူတူ
      screens/
        home.html
        post.html
    account/
      account.zp         # register / login / logout
      screens/login.html
  shared/
    layout.html
    guards.zp
  public/                # static css/js/img — ship မှာ embed
  frontend/              # OPTIONAL React/Vue + Vite (§7 ကြည့်)
    package.json
    vite.config.js
    src/main.jsx
    src/Pages/Posts/Index.jsx
  data/
    app.db               # DB file သီးသန့် (gitignore)
  tests/
    blog_test.zp
```

စည်းကမ်း:

- Scaffold သေးတယ်: `app.zp` + feature တစ်ခု + layout တစ်ခု။ File ၁၀ ခု မချ။
- `schema.lock` က root မှာ git ထဲ။ `data/` က gitignore, DB file ပဲ
  ရှိတယ် — lock က DB နဲ့အတူ ပျောက်လို့ မဖြစ်ဘူး။
- Migration plan က `migrations/` မှာ, PR မှာ review လုပ်လို့ရအောင်။
- Feature folder တစ်ခု = vertical slice တစ်ခု။ Cross-feature import က explicit။

### Repo structure (framework ကိုယ်တိုင်)

Smith ဆုံးဖြတ်ချက်: Zepa Web က သီးသန့် repo, docs repo သီးသန့်,
registry package, main Zepa docs entry — လေးနေရာလုံး။

```
Repo: ZepaLang-Dev/zepa-web        (org repo, public, MIT)
  README.md / README_MM.md         # Zepa Web, flow, quick start, honest limits
  DESIGN.md                        # ဒီ doc
  src/main.zp                      # web core (registry web package နဲ့ sync)
  starter/                         # blog starter = `zepa web new` template
  starter-frontend/{react,vue}/    # Inertia + Vite starter
  examples/blog/
  tests/
  docs/ EN + MM
  .github/workflows/               # test + validate
  LICENSE (MIT)
  Topics: zepa, web-framework, mvt

Repo: ZepaLang-Dev/zepa-web-docs   (docs web, EN + MM)
Registry: web package (zepa add web) — install route, repo tag နဲ့ version sync
Main Zepa: docs entry + README link + Discussion #28 update
```

Push route: Browser / GitHub web UI ပဲ, main ကို တိုက်ရိုက် (Smith rule)။

---

## 3. Developer flow — အစကနေ ship အထိ

```
1. zepa web new myapp        scaffold app.zp + blog feature + layout
2. features/blog/blog.zp ပြင်   shape + actions + routes
3. screens/*.html ပြင်          @ syntax screen
4. zepa web dev              dev server + hot reload + migration preview + request log
5. zepa web check            route/screen/shape/guard error, server မဖွင့်ဘဲ
6. zepa web routes           resolved route table အကုန် (auto + manual + admin)
7. zepa web test             test_client, server မလို
8. zepa web ship             check gate, ပြီးမှ ONE binary
```

### Command ၆ ခု

| Command | လုပ်ဆောင်ချက် |
|---|---|
| `zepa web new myapp` | Scaffold: `app.zp`, feature တစ်ခု, layout, tests, web pin ပါတဲ့ `zepa.toml` |
| `zepa web dev` | Dev server (127.0.0.1 default), hot reload, migration preview, request log (method/path/status/duration ms), `frontend/` ရှိရင် Vite proxy |
| `zepa web check` | မ� run ဘဲ check-time error: duplicate route/name, param type မှား, unknown guard, shape field ref, screen directive balance, raw-on-non-html, server_set overlap, circular import |
| `zepa web routes` | Resolved route table ပြရန် — auto CRUD + manual + admin — precedence ကို ခန့်မှန်းစရာ မလိုအောင် |
| `zepa web test` | `test_client(app)` နဲ့ test run, socket/server မလို |
| `zepa web ship` | Ship gate run, pass ရင် binary တစ်ခု build (runtime + app + `public/` embed) |

```zepa
# tests/blog_test.zp — plain function, server မဖွင့်ဘဲ test လို့ရ
client = test_client(app)
res = client.get("/")
assert res.status == 200
assert "Hello" in res.body
```

Login + CSRF helper (`web_test_login_headers`, `web_test_csrf_value`)
ပါလို့ guarded route တွေလည်း test လို့ရတယ်။

### Ship gate — ဒါတွေရှိရင် `zepa web ship` FAIL

- Weak password hashing (argon2id/bcrypt မဟုတ်)
- Debug mode on
- `schema.lock` မရှိ
- `zepa web check` error ရှိ
- Secret ပျောက်/အားနည်း

Dev mode မှာ fail မဟုတ် warning ပဲ ပြတယ်, local အလုပ် မပိတ်အောင် —
ဒါပေမယ့် weak build ကို မတော်တဆ ship လုပ်လို့ မရဘူး။

### Migration — ၃ အဆင့်

| အဆင့် | ဥပမာ | လုပ်ဆောင်ချက် |
|---|---|---|
| Safe | Default ပါတဲ့ column add, table/index add | Confirm → auto-apply |
| Review | Rename, constraint တင်းကျပ် (`max 120` → `max 80`), type ပြောင်း | Data ထိခိုက်မှု ပြပါ, သီးသန့် explicit confirm။ Rename ကို drop+add လို့ တိတ်တိတ် မလုပ်ဘူး |
| Blocked | Column/table drop | Manual plan edit မှရ, auto လုံးဝ မလုပ် |

Ship binary startup: **additive** migration ပဲ apply, အရင် SQLite
file ကို backup လုပ်ပြီးမှ။ Destructive change က startup မှာ
ဘယ်တော့မှ မဖြစ်ဘူး။

### API စံ

```json
{ "error": { "code": "not_found", "message": "Post not found / Post မရှိပါ" } }
{ "data": [...], "next_cursor": "..." }
```

- Auto API ရော custom `json()` ရော error envelope တစ်မျိုးတည်း။
- Cursor pagination envelope အစတည်းက။
- Versioning `/api/v1/` အစတည်းက — နောက်မှ ထည့်ရင် breaking change။

### Observability

- Dev error page: file + line အသေးစိတ် EN/MM။ Prod error page: generic, stack မပြ။
- `zepa web dev` မှာ request log: method, path, status, duration ms။
- Handler error → 500, client ကို stack မပေါက်, error က stderr, server ဆက်ပြေး။

---

## 4. Request flow (runtime)

```
HTTP request
  -> http_serve builtin (pending, §10): parse, caps, permission gate
  -> route match
       manual route အရင်, ပြီးမှ auto CRUD, ပြီးမှ admin
       typed param (:id:int), 404 vs 405 + Allow header
  -> global guards (security_headers)
  -> per-route guards (login / csrf / token, ကြေညာထားသလို)
  -> action(req)  — plain function
       -> shape query (parameterized ? bind, identifier validated)
       -> screen(...) ပြန်  -> @ syntax render, escaped
          OR json(...)        -> API envelope
          OR web_page(...)    -> React/Vue အတွက် Inertia page (§7)
          OR redirect(...)
  -> response (+ security headers အမြဲ)
```

Request object: method, path, query, form, JSON body, headers
(lower-case), typed params, session user။ Response: status, body,
headers, `content-length` ကို host က တွက်တယ်။

Admin က `expose: admin` shape ကနေ generate လုပ်တဲ့ feature,
`/admin` မှာ login-guarded — list (`admin_search` ပါ), form field,
draft ကို admin ပဲ မြင်ရတယ်။ သီးသန့် install/wire လုပ်စရာ မလို။

---

## 5. Database — အကုန်လုံး, honest အဆင့်ခွဲပြီး

Smith လိုအပ်ချက်: database အကုန်, MongoDB အစတည်းက ပါ။
အမှန်: အခု SQLite ပဲ run လို့ရတယ်, ကျန်တာက network driver အတွက်
tcp builtin လိုသေးလို့။ ဒါကြောင့် package တွေကို builder/protocol
အဖြစ် အခု ဆောက်ပြီး test လုပ်ထားတယ်, tcp ရရင် driver ဖြစ်မယ်။
Shape API က အတူတူပဲ, dialect ကွာခြားချက်ကို leak ဖြစ်မယ့်နေရာမှာ
ဖုံးမထားဘူး (MongoDB မှာ SQL migration မရှိ, Redis မှာ table မရှိ)။

| Database | Package | အခြေအနေ |
|---|---|---|
| SQLite | `sqlite` + `orm` | Guest `db_open/db_exec/db_query` နဲ့ **တကယ် run ရ**: statement တစ်ခု, positional bind-only, read-only query path, authorizer က ATTACH/VACUUM INTO/vtab/readfile/writefile/load_extension/PRAGMA write ကို ငြင်း, cap 8 handle / 64 KiB / 10k row / 10 s, workspace-confined path, untrusted/WASM fail-closed |
| ORM | `orm` | Model/field, `belongs_to`/`has_many`/`many_to_many` + join DDL, queryset filter/exclude/order/limit/offset/select_related, migration diff additive + warning, `?` bind ပဲ။ Test pass + real SQLite round-trip pass |
| PostgreSQL | `postgres` | DSN parse/build/redact, `?` → `$1` placeholder, identifier quoting, DDL type, upsert `ON CONFLICT`, transaction။ 77 assert pass။ Driver က tcp စောင့် |
| MySQL | `mysql` | DSN, placeholder, quoting, InnoDB/utf8mb4 DDL, upsert `ON DUPLICATE KEY`, transaction။ 79 assert pass။ Driver က tcp စောင့် |
| MongoDB | `mongodb` | URI, filter/update operator, aggregation pipeline, index, BSON-ish JSON, command doc။ 95 assert pass, 79-package tree မှာ real zepa test pass။ Driver က tcp စောင့် |
| Redis | `redis` | RESP2 encode/decode (Myanmar UTF-8 byte-correct), command builder, pub/sub, cache-aside, lock plan။ Test pass။ Driver က tcp စောင့် |

Database package ၅ ခုလုံး 79-package registry tree ထဲမှာ ရှိတယ်
(56 live + db ၅ ခု + ၁၈ ခု), local test 79/79 pass။

Config က `app.zp` မှာ တစ်ကြောင်းတည်း, prod အတွက် env override ရ:

```zepa
db: sqlite(env("DATABASE_URL", "data/app.db"))
```

---

## 6. Framework ရပ်တည်တဲ့ package တွေ

Registry အခု: **56 live** (validate CI green), local မှာ **79
test-pass** (push လုပ်နေဆဲ)။ Framework core က registry convention
အတိုင်းပဲ: flat export prefix, `?` bind, checksum-verified index
(signing pending, verified လို့ ဘယ်တော့မှ မပြော)။

Zepa Web နဲ့ အသက်ဆိုင်ဆုံး: `web`, `orm`, `sqlite`, `postgres`,
`mysql`, `mongodb`, `redis`, `router`, `template`, `validate`,
`cookies`, `headers`, `jwt`, `auth`, `oauth`, `rest`, `cors`,
`openapi`, `rss`, `seo`, `webhook`, `pagination`, `cache`, `queue`,
`retry`, `i18n`, `slug`, `password`, `cli`, `terminal`, `cron`,
`json`, `http`, `env`, `log`, `test`, `s3`, `faker`။

Honest package limit (ဥပမာ): `rag` က keyword scoring ပဲ
(embedding မပါ), `qr` က payload text ပဲ (matrix မဆွဲ),
`push`/`s3`/`modbus`/`ble`/`nmea` က payload/frame builder ပဲ
(network/radio driver မရှိ), `s3` မှာ SigV4 မပါသေး, `auth`
hashing က argon2id builtin မရမချင်း iterated SHA-256, `faker`
က deterministic (secret အတွက် ဘယ်တော့မှ မသုံးရ)။

---

## 7. Frontend — React / Vue / Inertia / Vite

Smith လိုအပ်ချက်: React, Vue, Inertia, Vite tool တွေနဲ့ သုံးလို့ရရမယ်။
Design (Laravel + Inertia lesson, Zepa shape): **Zepa က server
အဖြစ် ကျန်တယ်** — routing, guards, session/CSRF, shapes/DB။
React/Vue က browser UI ကို ပိုင်တယ်။ သီးသန့် API + client router
sync လုပ်စရာ မလို: action က **page** (component + props) ပြန်တယ်,
Screen action က HTML ပြန်သလိုပဲ။

```zepa
frontend = web_frontend("react", "src/main.jsx", {
    "mode": "prod", "version": "v1",
    "shared": {"auth": {"user": user}, "csrf_token": csrf}})

fn home(request):
    return web_page("Posts/Index",
        {"posts": web_shape_props(post_shape, posts), "title": "Posts"},
        request, frontend, manifest)
```

ဘယ်လို အလုပ်လုပ်လဲ:

- **ပထမ visit** → HTML shell: Vite asset tag + mount div,
  page object က `data-page` ထဲမှာ (attribute-escaped JSON)။
- **နောက် visit တွေ** (`X-Inertia: true`, official
  `@inertiajs/react` / `@inertiajs/vue3` adapter က ပို့တာ) → JSON
  page object `{component, props, url, version}` + `X-Inertia`/`Vary`
  header။ Protocol-compatible by design, **adapter verification
  pending** (clean-machine npm install + first visit + POST redirect
  test)။ Custom client router မစီစဉ်ထား။
- **Stale asset version** GET မှာ → `409` + `X-Inertia-Location`
  (adapter က full reload လုပ်တယ်)။
- **Partial reload** (`X-Inertia-Partial-Data`) က တောင်းတဲ့ prop ပဲ
  ပို့တယ်, `web_lazy(fn)` prop က ပို့မှသာ evaluate, `errors` က
  partial filter မှာ အမြဲ ကျန်တယ်။
- **Redirect**: `web_page_redirect` → PUT/PATCH/DELETE နောက် 303, ကျန်တာ 302။
- **Props safety**: `web_shape_props` = `api_where` row filter +
  `hide_from_api` field hiding, shape က `expose: [..., "spa"]` လည်း
  ရတယ်။ Draft row/body က API ဆီ မပေါက်သလို React ဆီလည်း မပေါက်ဘူး။

### Vite

- **Dev (0.2 feature):** Vite က `http://127.0.0.1:5173` (HMR)။ Zepa က shell
  serve လုပ်တယ်, asset tag က `@vite/client` + entry ထုတ်တယ်
  (`@vitejs/plugin-react` အတွက် React refresh preamble ပါ)။
  Dev-proxy decision: `/@vite/ /@fs/ /@id/ /node_modules/ /src/`,
  entry နဲ့ `.hot-update.` path, HMR websocket က Vite ဆီ သွားတယ်,
  page/API/auth route က အမြဲ Zepa မှာပဲ ကျန်တယ်။
- **Prod:** `vite build` → `public/build/.vite/manifest.json`။
  Asset tag က hashed CSS, imported chunk အတွက် `modulepreload`,
  entry script ကို `base` (default `/build/`) အောက်မှာ ထုတ်တယ်။
- `web_vite_config(...)` က `vite.config.js` generate လုပ်တယ်
  (react/vue/svelte plugin, manifest build, `/api` + auth proxy)။
  `web_frontend_check` က ship မတိုင်ခင် config + manifest entry validate လုပ်တယ်။

### Starter

`starter-frontend/react/` နဲ့ `starter-frontend/vue/`:
`package.json` (Inertia adapter + Vite plugin), `vite.config.js`,
`src/main.jsx|ts` (`createInertiaApp`, glob page resolve),
`src/Pages/Posts/Index.jsx|vue` (props + shared auth)။

### Honest frontend limit

1. `http_serve` မရှိသေး — dev proxy က tested decision function ပဲ,
   socket/websocket execution က `http_serve` / `zepa web dev` နဲ့ လာမယ်။
2. SSR မပါသေး: first paint က shell + client hydration။ Node SSR
   sidecar က နောက် phase, claim မလုပ်ထားဘူး။
3. Vite manifest ကို app က `from_json` နဲ့ ဖတ်ပေးရတယ်,
   `zepa web ship` က embed လုပ်ပေးမယ်။ File upload/progress,
   deferred props streaming, prefetch header: နောက် adapter feature။

---

## 8. Security model (အကျဉ်းချုပ်)

| Threat | ကာကွယ်မှု |
|---|---|
| Template က XSS | Default escaped `@{}`; `@raw{}` က `html` field ပဲ + sanitize, ကျန်တာ check-time reject |
| SQL injection | Parameterized `?` bind ပဲ, identifier validate, SQLite authorizer က အန္တရာယ်ရှိတဲ့ statement ငြင်း |
| Mass assignment | `api_write` allowlist + session/token က `server_set`, client ပို့တဲ့ server field ပယ် |
| Draft/data leak | `api_where` row filter + `hide_from_api` field hiding, API **နဲ့** SPA props နှစ်ခုလုံး, admin login-guarded |
| CSRF | Browser POST မှာ per-route `csrf` guard, token guard header-only, cookie token reject |
| Session theft | HttpOnly + SameSite=Lax အမြဲ, Secure cookie က prod/https ပဲ (dev localhost login ဆက်ရ) |
| Brute force | Login throttle: 5 ကြိမ် fail / 15 မိနစ် ဆို key ကို 15 မိနစ် lock, lockout ထဲ password မှန်လည်း ငြင်း |
| Weak password storage | Argon2id/bcrypt builtin မရမချင်း ship gate fail, PHC format သတ်မှတ်ပြီး |
| မတော်တဆ destructive migration | ၃ အဆင့်, drop က manual-only, startup က additive ပဲ backup ပြီးမှ |
| Untrusted code | Capability-gated builtin (`network:listen`, db, crypto) untrusted/WASM မှာ fail closed |
| Error/stack leak | Prod generic error page, handler 500 stack မပါ, dev detail EN/MM က dev မှာပဲ |
| Oversized/malformed request | Header 64 KiB, body 1 MiB (413), header count 100, read timeout 10 s, handler timeout 30 s, max connection 128, malformed → 400, chunked → 411/501 implement မလုပ်မချင်း (ဘယ်တော့မှ မခန့်မှန်း) |

Auth build order (base မရှိဘဲ account feature ဘယ်တော့မှ မတင်):

1. `http_serve` minimal (GET/POST, headers, body limit, timeout)
2. Session (HttpOnly + SameSite + Secure) + CSRF
3. Password hashing argon2id/bcrypt — မပြီးမချင်း ship fail
4. ပြီးမှ account feature (register/login/logout)

---

## 9. ဘာတွေ ယူခဲ့လဲ, ဘာတွေ ငြင်းခဲ့လဲ

| ဘယ်က | ယူ (general idea) | ငြင်း (ကုန်ကျစရိတ်) |
|---|---|---|
| Django | MVT ရှင်းလင်းမှု, ORM + migration, auto admin, auth/CSRF batteries | Magic discovery, settings sprawl, horizontal file split, `{% %}` syntax |
| Laravel | Friendly CLI, scaffolding, Inertia-style SPA page | Facade magic, config sprawl, MVC controller ceremony |
| Go | Binary တစ်ခု deploy, file တစ်ခုက စ, explicit error | Verbosity, template အားနည်း |
| Rust | Check-time error, explicit wiring | Learning curve မတ်စောက် |
| Node | API-first, hot reload, Vite ecosystem | Callback chaos, dependency bloat |

Zepa ကိုယ်ပိုင်: per-field control ပါတဲ့ one-declaration-many-surfaces,
vertical slice, Shape/Action/Screen နာမည်, `@` screen syntax,
printed route table ပါတဲ့ manual-beats-auto routing, EN/MM error,
server မဖွင့်ဘဲ test လို့ရတဲ့ plain-function action, permission-gated
fail-closed builtin, AI-agent-friendly explicitness။

Single-binary honest: ship လုပ်တဲ့ binary က Zepa runtime + app
bundle ဖြစ်တယ်။ Go လောက် မြန်တယ်လို့ မပြောဘူး။

---

## 10. `http_serve` — ပျောက်နေတဲ့ builtin တစ်ခု (design ပြီးပြီ)

Goal: guest code ကို raw socket မပေးဘဲ dispatch core ကို
runnable server ဖြစ်အောင် လုပ်။

```
http_serve(port, handler) -> never returns (Ctrl-C / shutdown အထိ)
  handler(request_map) -> response_map
  request_map  = {method, path, query, headers, body, params:{}, user:""}
                 web_request shape အတိအကျ, headers lower-case
  response_map = {status, body, headers}   web_response shape အတိအကျ
```

App ဘက်က တစ်ကြောင်းတည်း: `http_serve(8000, app)`။

Safety contract (fail-closed, guest SQLite စည်းကမ်းအတိုင်း):

- Permission `network:listen` လိုတယ်, untrusted/WASM mode မှာ ငြင်းတယ်။
- Default bind `127.0.0.1`, `0.0.0.0` က explicit
  `http_serve_on(host, port, handler)` + permission prompt/`--yes` နဲ့ပဲ။
- Cap: header block 64 KiB, body 1 MiB (413), header count 100,
  read timeout 10 s, handler timeout 30 s (500 + log, server ဆက်ပြေး),
  max concurrent connection 128, v1 မှာ keep-alive off။
- V1 မှာ HTTP/1.1 ပဲ, malformed request → 400, chunked body →
  411/501 implement မလုပ်မချင်း။ ဘယ်တော့မှ မခန့်မှန်း။
- Handler panic/error → 500 text, stack leak မရှိ, error က stderr။
- `content-length` ကို host က တွက်တယ်, `connection: close`။
- V1 မှာ TLS မပါ (reverse-proxy story, start မှာ dev-server warning,
  Django runserver warning လို)။
- Graceful Ctrl-C, port-in-use ဆို ရှင်းတဲ့ error, non-zero exit။

Implementation order:

1. Rust host: `TcpListener` loop + parser + cap + fuzz test,
   guest builtin registration + permission gate။
2. Seed/VM parity decision: v1 မှာ server က host-only (`db_*` guest
   builtin လို), B4 seed က မလိုဘူး။ Honest မှတ်ထားတယ်။
3. `zepa web dev` CLI + starter wiring, clean-machine curl test:
   `GET /` 200, POST form + CSRF, 404/405, oversized body 413။
3b. Static serving က **v1 scope**, နောက်မဟုတ်: embedded `public/`
   read-only, path-traversal guard, extension အလိုက် content-type,
   hashed-asset immutable cache + etag/304 (pure core
   `web_static_serve`, test pass)။
4. နောက်: keep-alive, TLS (rustls), websocket/upgrade (Vite HMR
   dev proxy က ဒါကြောင့် 0.2 feature), reload, worker။

ဆက်စပ် server audit note: ပိုကျယ်တဲ့ codebase ထဲမှာ dev-grade
`web_serve` ရှိပြီးသား (127.0.0.1 hardcoded, plain HTTP, sequential,
query handling မပြည့်) migration + health endpoint လည်း ရှိတယ်,
batch တွေက S1 host+query → S2 signals → S3 TLS → S4 concurrency
→ S5 coverage။ Framework public contract က အပေါ်က design ပဲ။

---

## 11. Phase — scope cut (0.1.0 မှာ အကုန် မဆောက်)

Principle: **surface တစ်ခုကို blog မှာ အဆုံးထိ သက်သေပြ, ပြီးမှ
နောက် surface ထည့်။** "One declaration, many surfaces" ကို form
surface တစ်ခုတည်းနဲ့ သက်သေပြလို့ရတယ်, ကျန်တာက ပုံစံတူ လိုက်ရုံပဲ။

| Phase | ပါ | မပါသေး |
|---|---|---|
| **0.1.0 MVP** | `http_serve` minimal, SQLite, Shape+Action+Screen blog end-to-end, HTML form + CSRF, session login, argon2id, migration safe-add ပဲ, `new/dev/check/test`, single binary (`public/` embedded) | Postgres/MySQL/Mongo/Redis driver (builder-ready စာသားပဲ), auto API, admin polish |
| **0.2** | Auto API (`expose: api`, `/api/v1/`, token guard), admin basic (shape က list/search/form), relations queryset, `expose: spa` + Inertia/Vite (core က local implement ပြီးပြီ), web package 0.2.0 re-pack | Bulk admin, audit log |
| **0.3** | Postgres driver (tcp builtin ပြီးရင်), admin filter/order/pagination, migration rename/review flow | MySQL/Mongo/Redis driver |
| **နောက်** | MySQL/MongoDB/Redis driver, TLS, keep-alive, worker, SSR sidecar, upload/progress, deferred props, registry index signing | — |

Plan နဲ့ ယှဉ်ရင် အခု နေရာ: dispatch core + v2.1 + v2.2 + SPA core က
phase order ထက် စောပြီး local implement + test pass ပြီးပြီ,
gate ဖြစ်နေတာက `http_serve` နဲ့ argon2id builtin ပဲ။ Registry
`web` 0.1.0 live, နောက် push က 0.2.0 re-pack (v2.1+v2.2+SPA),
ပြီးရင် သီးသန့် framework repo + docs repo + main Zepa entry။

---

## 12. Decisions log

| ရက် | ဆုံးဖြတ်ချက် | ဘယ်သူ |
|---|---|---|
| 2026-12-28 | Web framework ကြိုဆောက်: routing/ORM/migrations/admin/auth/session/CSRF/templates/forms dispatch core, test pass | Smith order |
| 2026-12-29 | Django-like batteries, ဒါပေမယ့် ပိုလွယ်, Laravel pros + Django pros, cons ပြင် | Smith |
| 2026-12-29 | MVC ထက် MVT (ပိုရှင်း, admin နဲ့ ကိုက်, သင်ရလွယ်), ကိုယ်ပိုင်နာမည် Shape/Action/Screen | Smith မေး, recommendation လက်ခံ |
| 2026-12-29 | Flow က Django copy လို မဖြစ်ရ — vertical slice, one declaration | Smith |
| 2026-12-29 | ကိုယ်ပိုင် template syntax, `{% %}` မဟုတ် — `@` directive, `@{}` output | Smith |
| 2026-12-29 | နာမည်: **Zepa Web** | Smith |
| 2026-12-29 | သီးသန့် framework repo + သီးသန့် docs repo + main Zepa entry | Smith |
| 2026-12-29 | Database အကုန်, MongoDB အစတည်းက | Smith |
| 2026-12-29 | React/Vue/Inertia/Vite သုံးလို့ရရမယ် | Smith |
| 2026-12-29 | v2.1 patch: per-field expose, auto-CRUD-only, manual>auto, per-route guard, auth order, migration tier, ship gate, scope phase | Review file, လက်ခံ |
| 2026-12-29 | v2.2 patch: `api_where` row filter, `server_set`, raw allowlist, distinct end tag, form=validation only, `on_delete` restrict, secure-cookie prod only, login throttle, token header-only | Review file, implement ပြီးပြီ |

## 13. v2.3 freeze patch (local implement ပြီးပြီ, 2026-12-29)

Design freeze ပြီးပြီ။ Surface အသစ် ထပ်မပေါင်းဘဲ အစဉ်အတိုင်း:
`http_serve` minimal + static serving + clean-machine curl test,
argon2id builtin, blog MVP clean machine end-to-end, Inertia
adapter npm verification (install + first visit + POST 303)။
ပြီးမှ repo public + registry 0.2.0 + docs announce။
**Implemented locally != verified != shipped။**

1. Example ပြင်ပြီး: `POST /api/v1/posts` က auto-generated, manual
   example က `POST /api/v1/posts/:id:int/publish`, auto CRUD နဲ့
   ထပ်တဲ့ manual route က `web_check` error (`web_auto_route_specs`)။
2. Sanitize = allowlist (§1.4 tag/attr စာရင်း)။ Blocklist ဖယ်ပြီး,
   SVG/MathML/`java\tscript:` bypass payload တွေ test case ပါ။
   Escaped `@{}` က default, host builtin sanitizer က long-term ပိုကောင်း။
3. `http_serve` v1 မှာ static serving ပါ (§10 step 3b)။
   Keep-alive/TLS/websocket နောက်, Vite dev/HMR က 0.2, 0.1.0
   quick start က @ screen blog ပဲ ပြတယ်။
4. Inertia: protocol-compatible by design, adapter verification
   pending (verified လို့ ပြောထားတဲ့နေရာ အကုန် ပြင်ပြီး)။
5. CSRF guard က form field + `X-CSRF-TOKEN` header နှစ်ခုလုံး လက်ခံ။
   CORS same-origin default, opt-in exact origin ပဲ, preflight
   `web_cors` မှာ, credentialed request မှာ `Allow-Origin: *` ဘယ်တော့မှ မသုံး။
6. Session = server-side SQLite `sessions` table, cookie မှာ opaque
   id ပဲ (row မှာ sha256 သိမ်း), login rotate, logout delete,
   expiry 14 ရက် (`web_session_create/rotate/invalidate/lookup`)။
7. Template: `@{}` canonical, `{{key}}` legacy deprecated
   (check warning အခု, 0.3.0 ဖျက်)။ Quote rule ကို
   `web_template_check` က စစ်: string quote နဲ့, identifier quote မရှိ။
8. Pagination: limit 20 default / 100 max, auto API + admin list
   မှာ cursor envelope, unbounded list ဘယ်တော့မှ မထုတ်။
9. Model တစ်ခု: `web_shape_orm(shape, name)` က Shape ကို `orm`
   package model map အဖြစ် compile (orm package အစစ်နဲ့ DDL +
   queryset SQL စစ်ပြီး)။ Model နှစ်မျိုး သင်စရာ မလို။
10. Repo tag = source of truth, registry package ကို script နဲ့
    publish (`tools/publish-from-repo.sh`), manual copy မလုပ်။
    Scaffold က live version ပဲ pin (`web = "0.1.0"`, 0.2.0 live
    ဖြစ်မှ တက်)။

Verify: zepa 2.13.0 `zepa test packages/web` pass (v0.1 + v2.1 +
v2.2 + SPA + v2.3 freeze assert), `zepa check` valid,
`zepa fmt --check` clean။ Honest limit မပြောင်း: `http_serve`
builtin မရှိသေး (dispatch + static-decision core ပဲ), SHA-256
hashing ship gate block, SQLite ပဲ run ရ, Inertia adapter npm
မစမ်းရသေး, registry index signing pending။
