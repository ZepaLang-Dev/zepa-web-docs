#!/usr/bin/env python3
"""Generate detailed Zepa Web docs pages (EN + MM) under site/en and site/my.
Edit PAGES below, then run: python3 tools/build_site.py
Home pages (site/index.html, site/index-mm.html) keep their inline CSS;
their sidebar links are rewritten to point at the generated pages.
"""
import pathlib, html

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"

# slug, group_en, group_my, title_en, title_my, body_en, body_my
PAGES = [
("quick-start","Get started","စတင်ရန်","Quick start","အမြန်စတင်ရန်","""
<p class="lead">From zero to a working blog dispatch in three steps. Zepa Web is Shape / Action / Screen — declare data once, expose surfaces explicitly.</p>
<div class="step"><div class="num">1</div><div><strong>Install Zepa</strong> — download the v2.15.0 release for your platform (Linux/Windows binaries; macOS pending), put <code>zepa</code> on your PATH, and verify:</div></div>
<pre>zepa --version
# zepa 2.14.0 (native)</pre>
<div class="step"><div class="num">2</div><div><strong>Add the web package</strong> from the official registry:</div></div>
<pre>zepa add web
zepa info web</pre>
<div class="step"><div class="num">3</div><div><strong>Run the blog starter</strong> from the <a href="https://github.com/ZepaLang-Dev/zepa-web">framework repo</a>. The dispatch demo answers <code>GET /</code> with 200 and serves API JSON through the test client — no server needed to learn the flow.</div></div>
<div class="callout warn"><strong>Honest status:</strong> <code>http_serve</code> is on master for v2.15 and is not in v2.14, so on v2.14 you run dispatch + test client, not a live HTTP server. Everything on these pages is marked where it depends on that builtin.</div>
<h2>What you will learn</h2><ul>
<li><a href="core-idea.html">Core idea</a> — one declaration, explicit surfaces, per-field control</li>
<li><a href="shape.html">Shape</a>, <a href="action.html">Action</a>, <a href="screen.html">Screen</a> — the three building blocks</li>
<li><a href="database.html">Database</a> and <a href="api.html">API</a> — SQLite today, other databases driver-ready</li>
<li><a href="frontend.html">React / Vue / Vite</a> — SPA frontend on a Zepa backend</li></ul>
""","""
<p class="lead">သုညကနေ blog dispatch အလုပ်လုပ်တဲ့အထိ အဆင့် ၃ ဆင့်ပဲ။ Zepa Web က Shape / Action / Screen — data ကို တစ်ခါပဲ ကြေညာ၊ surface တွေကို အတိအလင်း ဖွင့်ပြ။</p>
<div class="step"><div class="num">1</div><div><strong>Zepa install လုပ်ပါ</strong> — v2.15.0 release ကို download လုပ် (Linux/Windows binary; macOS ကျန်သေး)၊ <code>zepa</code> ကို PATH ထဲထည့်၊ စစ်ပါ:</div></div>
<pre>zepa --version
# zepa 2.14.0 (native)</pre>
<div class="step"><div class="num">2</div><div><strong>Web package ထည့်ပါ</strong> official registry ကနေ:</div></div>
<pre>zepa add web
zepa info web</pre>
<div class="step"><div class="num">3</div><div><strong>Blog starter run ပါ</strong> <a href="https://github.com/ZepaLang-Dev/zepa-web">framework repo</a> ကနေ။ Dispatch demo က <code>GET /</code> ကို 200 ပြန်ပြီး API JSON ကို test client နဲ့ ပြတယ် — flow လေ့လာဖို့ server မလိုသေးဘူး။</div></div>
<div class="callout warn"><strong>အခြေအနေ အမှန်:</strong> <code>http_serve</code> က master မှာ v2.15 အတွက် ရှိပြီး v2.14 ထဲ မပါလို့ v2.14 မှာ dispatch + test client ပဲ run ရတယ်၊ live HTTP server မဟုတ်သေးဘူး။ ဒီ page တွေမှာ အဲဒီ builtin ပေါ် မူတည်တဲ့နေရာတိုင်း မှတ်ထားတယ်။</div>
<h2>လေ့လာရမှာတွေ</h2><ul>
<li><a href="core-idea.html">အဓိက idea</a> — ကြေညာချက် တစ်ခု၊ surface အတိအလင်း၊ field တစ်ခုချင်း ထိန်းချုပ်</li>
<li><a href="shape.html">Shape</a>၊ <a href="action.html">Action</a>၊ <a href="screen.html">Screen</a> — အခြေခံ ၃ ခု</li>
<li><a href="database.html">Database</a> နဲ့ <a href="api.html">API</a> — SQLite အခု run ရ၊ ကျန် DB driver-ready</li>
<li><a href="frontend.html">React / Vue / Vite</a> — Zepa backend ပေါ် SPA frontend</li></ul>
"""),
("install","Get started","စတင်ရန်","Install","Install လုပ်ရန်","""
<p class="lead">Zepa Web ships as the official <code>web</code> package in the Zepa registry, and as its own framework repo.</p>
<h2>Registry package</h2>
<pre>zepa add web        # registry web 0.3.0 (live, needs Zepa >= 2.15)
zepa search web     # find packages
zepa info web       # version, checksum, permissions</pre>
<p>Packages are checksum-verified from the <a href="https://zepalang-dev.github.io/zepa-packages/index.json">official registry (79 packages)</a>. Index signing is pending — verification is checksum-only for now, and the CLI says so instead of pretending otherwise.</p>
<h2>Framework repo</h2>
<p>The framework source, starter, tests and design docs live at <a href="https://github.com/ZepaLang-Dev/zepa-web">ZepaLang-Dev/zepa-web</a> (MIT). The repo tag is the source of truth; the registry package is published from the repo by script, so the two never drift by hand-copying.</p>
<h2>Versions</h2>
<table><tr><th>Thing</th><th>Version</th><th>State</th></tr>
<tr><td>Zepa language</td><td>v2.15.0</td><td>Latest; Linux + Windows binaries, macOS pending</td></tr>
<tr><td>Registry <code>web</code> package</td><td>0.2.0</td><td>Live (registry: 79 packages, signing pending)</td></tr>
<tr><td>Design</td><td>v2.3 freeze</td><td>No new surfaces until http_serve + argon2id + blog MVP</td></tr></table>
<div class="callout">Scaffold pins only live versions. <code>web</code> 0.2.0 is live, so generated projects pin <code>web = "0.3.0"</code>.</div>
""","""
<p class="lead">Zepa Web က official <code>web</code> package အဖြစ် registry မှာရော၊ သီးသန့် framework repo အဖြစ်ပါ ရှိတယ်။</p>
<h2>Registry package</h2>
<pre>zepa add web        # registry web 0.3.0 (live, needs Zepa >= 2.15)
zepa search web     # package ရှာ
zepa info web       # version, checksum, permission</pre>
<p>Package တွေကို <a href="https://zepalang-dev.github.io/zepa-packages/index.json">official registry (79 packages)</a> ကနေ checksum စစ်ပြီး ယူတယ်။ Index signing ကျန်သေးလို့ checksum-only ပဲ — CLI က အဲဒါကို ဖုံးမထားဘဲ အတိအလင်း ပြောတယ်။</p>
<h2>Framework repo</h2>
<p>Framework source, starter, test, design doc တွေက <a href="https://github.com/ZepaLang-Dev/zepa-web">ZepaLang-Dev/zepa-web</a> (MIT) မှာ။ Repo tag က source of truth၊ registry package ကို script နဲ့ repo ကနေ publish လုပ်လို့ လက်နဲ့ copy လုပ်ပြီး ကွဲလွဲတာ မရှိဘူး။</p>
<h2>Version တွေ</h2>
<table><tr><th>အရာ</th><th>Version</th><th>အခြေအနေ</th></tr>
<tr><td>Zepa language</td><td>v2.15.0</td><td>Latest; Linux + Windows binary, macOS ကျန်သေး</td></tr>
<tr><td>Registry <code>web</code> package</td><td>0.2.0</td><td>Live (registry: 79 packages, signing ကျန်သေး)</td></tr>
<tr><td>Design</td><td>v2.3 freeze</td><td>http_serve + argon2id + blog MVP မပြီးမချင်း surface အသစ် မထည့်</td></tr></table>
<div class="callout">Scaffold က live version ပဲ pin လုပ်တယ်။ <code>web</code> 0.2.0 live ဖြစ်ပြီမို့ project တွေက <code>web = "0.3.0"</code> pin ထားတယ်။</div>
"""),
("first-app","Get started","စတင်ရန်","Your first app","ပထမဆုံး app","""
<p class="lead">One feature folder, one entry file, no magic discovery. Start small; split only when it hurts.</p>
<h2>Project structure</h2>
<pre>myapp/
  zepa.toml            # project + web version pin
  app.zp               # single entry — explicit wiring
  schema.lock          # committed, at the root
  migrations/
  features/
    blog/
      blog.zp          # Shape + Action for this feature
      screens/         # Screen templates for this feature
  shared/
    layout.html
    guards.zp
  public/              # static files, embedded at ship time
  data/app.db          # SQLite (gitignored)
  tests/blog_test.zp
  frontend/            # optional React/Vue + Vite</pre>
<h2>Vertical slices</h2>
<p>Everything for one feature — its Shape, Actions and Screens — lives in one folder. Cross-feature relations are explicit imports; circular imports are a check-time error. There is no settings file listing installed apps and no auto-discovery scanning your folders: <code>app.zp</code> wires exactly what runs.</p>
<h2>The blog slice</h2>
<p>The starter blog declares a <code>Post</code> shape, home/detail/API/admin routes, and a dispatch demo. It is the reference for every page in this guide: if a feature cannot be shown end-to-end in the blog, it is not claimed as done.</p>
<div class="callout">Rule of thumb: <strong>start in one file, split when it hurts.</strong> A feature folder is the first split, not the starting ceremony.</div>
""","""
<p class="lead">Feature folder တစ်ခု၊ entry file တစ်ခု၊ magic discovery မရှိ။ သေးသေးစပြီး နာလာမှခွဲ။</p>
<h2>Project structure</h2>
<pre>myapp/
  zepa.toml            # project + web version pin
  app.zp               # entry တစ်ခု — explicit wiring
  schema.lock          # root မှာ၊ commit လုပ်
  migrations/
  features/
    blog/
      blog.zp          # ဒီ feature ရဲ့ Shape + Action
      screens/         # ဒီ feature ရဲ့ Screen template
  shared/
    layout.html
    guards.zp
  public/              # static file၊ ship မှာ embed
  data/app.db          # SQLite (gitignore)
  tests/blog_test.zp
  frontend/            # React/Vue + Vite (optional)</pre>
<h2>Vertical slice</h2>
<p>Feature တစ်ခုရဲ့ အကုန် — Shape, Action, Screen — folder တစ်ခုထဲ စုထားတယ်။ Feature အချင်းချင်း relation က explicit import၊ circular import က check-time error။ Installed app စာရင်းပါတဲ့ settings file မရှိ၊ folder လိုက်ရှာတဲ့ auto-discovery မရှိ: <code>app.zp</code> က run မယ့်ဟာကို အတိအကျ ချိတ်ထားတယ်။</p>
<h2>Blog slice</h2>
<p>Starter blog မှာ <code>Post</code> shape၊ home/detail/API/admin route တွေနဲ့ dispatch demo ပါတယ်။ ဒီ guide ရဲ့ page တိုင်းအတွက် reference ပဲ: feature တစ်ခုကို blog မှာ အစဆုံး မပြနိုင်ရင် ပြီးပြီလို့ မပြောဘူး။</p>
<div class="callout">စည်းကမ်း: <strong>file တစ်ခုထဲ စပြီး နာလာမှခွဲ။</strong> Feature folder က ပထမဆုံး ခွဲတာဖြစ်ပြီး အစပိုင်း အခမ်းအနား မဟုတ်ဘူး။</div>
"""),
("core-idea","Learn","လေ့လာရန်","Core idea","အဓိက idea","""
<p class="lead"><strong>One declaration, explicit surfaces, per-field control.</strong> Auto-generate the boring CRUD. Never auto-guess custom actions.</p>
<h2>Shape / Action / Screen</h2>
<p>Zepa Web is MVT with its own names: <strong>Shape</strong> is the model, <strong>Action</strong> is the view, <strong>Screen</strong> is the template. The names are deliberate — the flow is familiar to Django/Laravel developers, but the API, syntax and structure are Zepa's own.</p>
<h2>One declaration, many surfaces</h2>
<pre>shape Post:
    title: text required max 200
    body: text
    published: bool
    author: ref User required index
    expose: admin, api, form, spa
    hide_from_api: [published]
    api_where: published: true
    server_set: [author]</pre>
<p>From this one declaration the framework can generate the admin list/form, the JSON API, form validation and SPA props — but only the surfaces you list in <code>expose</code>, and only with the per-field controls you write. Nothing is exposed by default.</p>
<h2>What is borrowed, what is refused</h2>
<table><tr><th>From</th><th>Borrowed</th><th>Refused</th></tr>
<tr><td>Django</td><td>MVT clarity, admin, migrations</td><td>Magic discovery, settings sprawl</td></tr>
<tr><td>Laravel</td><td>Explicit routes, guards, Vite/Inertia flow</td><td>Facade magic, hidden container wiring</td></tr>
<tr><td>Go</td><td>Single-binary ship, simple deployment</td><td>Boilerplate for every CRUD screen</td></tr>
<tr><td>Rust</td><td>Typed params, check-time errors</td><td>Compile-time complexity for app code</td></tr></table>
<div class="callout warn">Single binary means <strong>runtime + app bundled</strong>. We do not claim Go-level speed or a native-compiled app.</div>
""","""
<p class="lead"><strong>ကြေညာချက် တစ်ခု၊ surface အတိအလင်း၊ field တစ်ခုချင်း ထိန်းချုပ်။</strong> ပျင်းစရာ CRUD ကို auto-generate လုပ်။ Custom action ကို ဘယ်တော့မှ auto-guess မလုပ်။</p>
<h2>Shape / Action / Screen</h2>
<p>Zepa Web က ကိုယ်ပိုင်နာမည်နဲ့ MVT: <strong>Shape</strong> က model၊ <strong>Action</strong> က view၊ <strong>Screen</strong> က template။ နာမည်တွေ တမင်ရွေးထားတာ — flow က Django/Laravel developer တွေအတွက် ရင်းနှီးပေမယ့် API, syntax, structure က Zepa ကိုယ်ပိုင်။</p>
<h2>ကြေညာချက် တစ်ခု၊ surface အများ</h2>
<pre>shape Post:
    title: text required max 200
    body: text
    published: bool
    author: ref User required index
    expose: admin, api, form, spa
    hide_from_api: [published]
    api_where: published: true
    server_set: [author]</pre>
<p>ဒီကြေညာချက်တစ်ခုကနေ admin list/form၊ JSON API၊ form validation၊ SPA props တွေ generate လုပ်နိုင်တယ် — ဒါပေမယ့် <code>expose</code> မှာ ရေးထားတဲ့ surface ပဲ၊ ရေးထားတဲ့ per-field control အတိုင်းပဲ။ Default အနေနဲ့ ဘာမှ မဖွင့်ဘူး။</p>
<h2>ယူတာနဲ့ ငြင်းတာ</h2>
<table><tr><th>ဘယ်က</th><th>ယူတယ်</th><th>ငြင်းတယ်</th></tr>
<tr><td>Django</td><td>MVT ရှင်းလင်းမှု၊ admin၊ migration</td><td>Magic discovery၊ settings ပြန့်ကျဲမှု</td></tr>
<tr><td>Laravel</td><td>Explicit route၊ guard၊ Vite/Inertia flow</td><td>Facade magic၊ ဝှက်ထားတဲ့ container wiring</td></tr>
<tr><td>Go</td><td>Single-binary ship၊ deploy ရိုးရှင်း</td><td>CRUD screen တိုင်း boilerplate</td></tr>
<tr><td>Rust</td><td>Typed param၊ check-time error</td><td>App code အတွက် compile-time ရှုပ်ထွေးမှု</td></tr></table>
<div class="callout warn">Single binary ဆိုတာ <strong>runtime + app bundle</strong>။ Go အဆင့် မြန်တယ်လို့ရော native-compiled app လို့ပါ မပြောဘူး။</div>
"""),
("shape","Learn","လေ့လာရန်","Shape (model)","Shape (model)","""
<p class="lead">A Shape declares data once — fields, types, relations — and exactly how each surface may see and write it.</p>
<h2>Fields and relations</h2>
<pre>shape Post:
    title: text required max 200
    body: text
    body_html: html sanitize
    published: bool
    author: ref User required index
    created: datetime auto</pre>
<p><code>ref</code> is a relation to another Shape. <code>on_delete</code> defaults to <code>restrict</code>; <code>cascade</code>, <code>set_null</code> and <code>set_default</code> must be written explicitly. <code>index</code>, <code>unique</code> and <code>auto</code> are field options, not afterthoughts.</p>
<h2>Per-field control</h2>
<table><tr><th>Control</th><th>Meaning</th></tr>
<tr><td><code>expose: admin, api, form, spa</code></td><td>Which surfaces exist for this Shape</td></tr>
<tr><td><code>readonly</code></td><td>Nobody edits it through a surface</td></tr>
<tr><td><code>hide_from_api</code></td><td>Field hidden from JSON output</td></tr>
<tr><td><code>api_where</code></td><td>Row filter — e.g. drafts never reach the public API</td></tr>
<tr><td><code>api_write</code></td><td>Fields a client may write</td></tr>
<tr><td><code>server_set</code></td><td>Set by the server from session/token, never the request body</td></tr>
<tr><td><code>guard: login</code></td><td>Surface requires login</td></tr>
<tr><td><code>admin_search</code></td><td>Fields searchable in admin</td></tr></table>
<div class="callout warn"><strong>Field hiding is not row hiding.</strong> <code>hide_from_api: [published]</code> hides the flag, but a draft's body would still leak without <code>api_where: published: true</code>. Admin (login-guarded) still sees drafts; the public API does not.</div>
<h2>One model</h2>
<p>A Shape compiles to the <code>orm</code> package model — DDL, relations and queryset come from the same declaration. You learn one declaration, not two systems.</p>
""","""
<p class="lead">Shape က data ကို တစ်ခါပဲ ကြေညာတယ် — field, type, relation — နဲ့ surface တစ်ခုချင်းက ဘယ်လိုမြင်၊ ဘယ်လိုရေးရမလဲ အတိအကျ။</p>
<h2>Field နဲ့ relation</h2>
<pre>shape Post:
    title: text required max 200
    body: text
    body_html: html sanitize
    published: bool
    author: ref User required index
    created: datetime auto</pre>
<p><code>ref</code> က တခြား Shape ကို relation။ <code>on_delete</code> default က <code>restrict</code>၊ <code>cascade</code>၊ <code>set_null</code>၊ <code>set_default</code> ကို အတိအလင်း ရေးရမယ်။ <code>index</code>၊ <code>unique</code>၊ <code>auto</code> က field option တွေ။</p>
<h2>Field တစ်ခုချင်း ထိန်းချုပ်</h2>
<table><tr><th>Control</th><th>အဓိပ္ပာယ်</th></tr>
<tr><td><code>expose: admin, api, form, spa</code></td><td>ဒီ Shape အတွက် ဘယ် surface ရှိမလဲ</td></tr>
<tr><td><code>readonly</code></td><td>Surface ကနေ ဘယ်သူမှ edit မရ</td></tr>
<tr><td><code>hide_from_api</code></td><td>JSON output မှာ field ဖျောက်</td></tr>
<tr><td><code>api_where</code></td><td>Row filter — ဥပမာ draft က public API ကို မရောက်</td></tr>
<tr><td><code>api_write</code></td><td>Client ရေးလို့ရတဲ့ field</td></tr>
<tr><td><code>server_set</code></td><td>Server က session/token ကနေ ထည့်၊ request body ကနေ မယူ</td></tr>
<tr><td><code>guard: login</code></td><td>Surface က login လို</td></tr>
<tr><td><code>admin_search</code></td><td>Admin မှာ ရှာလို့ရတဲ့ field</td></tr></table>
<div class="callout warn"><strong>Field ဖျောက်တာနဲ့ row ဖျောက်တာ မတူဘူး။</strong> <code>hide_from_api: [published]</code> က flag ပဲ ဖျောက်တာ၊ <code>api_where: published: true</code> မရှိရင် draft body ပေါက်မယ်။ Admin (login-guarded) က draft မြင်ရတယ်၊ public API က မမြင်ရဘူး။</div>
<h2>Model တစ်ခု</h2>
<p>Shape က <code>orm</code> package model အဖြစ် compile ဖြစ်တယ် — DDL, relation, queryset က ကြေညာချက်တစ်ခုတည်းက လာတယ်။ စနစ် နှစ်ခု မဟုတ်၊ ကြေညာချက် တစ်ခုပဲ သင်ရတယ်။</p>
"""),
("migrations","Learn","လေ့လာရန်","Migrations","Migration များ","""
<p class="lead">Migrations are planned in three tiers, so a schema change can never silently destroy data.</p>
<h2>Three tiers</h2>
<table><tr><th>Tier</th><th>Examples</th><th>Behaviour</th></tr>
<tr><td><strong>Safe</strong></td><td>Add table, add nullable column, add index</td><td>Auto-applied; additive only</td></tr>
<tr><td><strong>Review</strong></td><td>Rename, tighten constraint, change type</td><td>Plan shown; human confirms</td></tr>
<tr><td><strong>Blocked</strong></td><td>Drop table/column</td><td>Never auto; manual migration only</td></tr></table>
<h2>schema.lock</h2>
<p><code>schema.lock</code> lives at the project root and is version-controlled — not in <code>data/</code>. It records the schema the code expects, so <code>zepa web check</code> and the ship gate can fail when it is missing or stale. Migrations live in <code>migrations/</code> at the root too.</p>
<h2>Production startup</h2>
<p>On ship/startup, only Safe (additive) migrations auto-apply, and only after a SQLite backup is taken. Review and Blocked changes stop startup with a clear message instead of guessing.</p>
<div class="callout">Rename detection is a Review item, never a guess: the planner shows “rename X to Y?” rather than drop-and-add.</div>
""","""
<p class="lead">Migration ကို အဆင့် ၃ ဆင့်နဲ့ plan လုပ်လို့ schema ပြောင်းတာက data ကို တိတ်တိတ် ဖျက်တာ မဖြစ်ဘူး။</p>
<h2>အဆင့် ၃ ဆင့်</h2>
<table><tr><th>အဆင့်</th><th>ဥပမာ</th><th>အပြုအမူ</th></tr>
<tr><td><strong>Safe</strong></td><td>Table အသစ်၊ nullable column အသစ်၊ index အသစ်</td><td>Auto-apply; additive ပဲ</td></tr>
<tr><td><strong>Review</strong></td><td>Rename၊ constraint တင်းကျပ်၊ type ပြောင်း</td><td>Plan ပြတယ်; လူက confirm လုပ်</td></tr>
<tr><td><strong>Blocked</strong></td><td>Table/column drop</td><td>Auto ဘယ်တော့မှ မလုပ်; manual migration ပဲ</td></tr></table>
<h2>schema.lock</h2>
<p><code>schema.lock</code> က project root မှာ ရှိပြီး version-control လုပ်ထားတယ် — <code>data/</code> ထဲ မဟုတ်ဘူး။ Code မျှော်လင့်တဲ့ schema ကို မှတ်ထားလို့ ပျောက်နေရင်/ဟောင်းနေရင် <code>zepa web check</code> နဲ့ ship gate က fail လုပ်နိုင်တယ်။ Migration တွေလည်း root က <code>migrations/</code> မှာ။</p>
<h2>Production startup</h2>
<p>Ship/startup မှာ Safe (additive) migration ပဲ auto-apply လုပ်ပြီး SQLite backup အရင်ယူပြီးမှ လုပ်တယ်။ Review နဲ့ Blocked က ခန့်မှန်းမယ့်အစား ရှင်းလင်းတဲ့ message နဲ့ startup ရပ်တယ်။</p>
<div class="callout">Rename ရှာတွေ့တာက Review အရာ၊ ခန့်မှန်းချက် မဟုတ်ဘူး: planner က drop-and-add အစား “X ကို Y လို့ rename မလား?” လို့ ပြတယ်။</div>
"""),
("action","Learn","လေ့လာရန်","Action (view)","Action (view)","""
<p class="lead">Auto-generate the boring CRUD. Never auto-guess custom actions — you write them and choose the response.</p>
<h2>Auto vs manual</h2>
<pre>route POST "/post" -&gt; create_post  guard [login, csrf]
route POST "/api/v1/posts/:id:int/publish" -&gt; publish_api  guard [token]
# plain POST /api/v1/posts is auto-generated by expose: api
# writing it manually is a check-time error</pre>
<p>Manual routes beat auto routes. A manual route that duplicates an auto-generated one fails <code>zepa web check</code> — the beginner copy-paste trap is closed at check time, not in production.</p>
<h2>Responses are explicit</h2>
<ul><li><code>screen(...)</code> — render a Screen template (HTML)</li>
<li><code>json(...)</code> — JSON response with the standard error envelope</li>
<li><code>web_page(...)</code> — Inertia page for React/Vue</li>
<li><code>redirect(...)</code> — 302 for browser, 303 after PUT/PATCH/DELETE</li></ul>
<p>There is no content-negotiation guessing for custom actions: the same action never silently returns HTML to one client and JSON to another unless you wrote both branches.</p>
<h2>Request data</h2>
<p>Actions receive parsed query, form and JSON body, plus the current user from the session/token guard. Writes go through <code>api_write</code> + <code>server_set</code> filtering, so a client-sent <code>author: 999</code> is dropped, never trusted.</p>
""","""
<p class="lead">ပျင်းစရာ CRUD ကို auto-generate လုပ်။ Custom action ကို ဘယ်တော့မှ auto-guess မလုပ် — ကိုယ်တိုင်ရေးပြီး response ကိုယ်တိုင်ရွေး။</p>
<h2>Auto vs manual</h2>
<pre>route POST "/post" -&gt; create_post  guard [login, csrf]
route POST "/api/v1/posts/:id:int/publish" -&gt; publish_api  guard [token]
# plain POST /api/v1/posts က expose: api က auto-generate လုပ်တယ်
# manual ရေးရင် check-time error</pre>
<p>Manual route က auto route ကို နိုင်တယ်။ Auto-generated နဲ့ ထပ်တဲ့ manual route က <code>zepa web check</code> မှာ fail ဖြစ်တယ် — beginner copy-paste ထောင်ချောက်ကို production မှာ မဟုတ် check time မှာ ပိတ်ထားတယ်။</p>
<h2>Response က အတိအလင်း</h2>
<ul><li><code>screen(...)</code> — Screen template render (HTML)</li>
<li><code>json(...)</code> — standard error envelope နဲ့ JSON</li>
<li><code>web_page(...)</code> — React/Vue အတွက် Inertia page</li>
<li><code>redirect(...)</code> — browser အတွက် 302၊ PUT/PATCH/DELETE နောက် 303</li></ul>
<p>Custom action အတွက် content-negotiation ခန့်မှန်းချက် မရှိဘူး: branch နှစ်ခု ကိုယ်တိုင်မရေးရင် action တစ်ခုက client တစ်ခုကို HTML၊ နောက်တစ်ခုကို JSON တိတ်တိတ် မပြန်ဘူး။</p>
<h2>Request data</h2>
<p>Action က parse လုပ်ပြီး query, form, JSON body နဲ့ session/token guard က current user ကို ရတယ်။ Write တွေက <code>api_write</code> + <code>server_set</code> filter ကို ဖြတ်လို့ client ပို့တဲ့ <code>author: 999</code> ကို ပယ်တယ်၊ ဘယ်တော့မှ မယုံဘူး။</p>
"""),
("screen","Learn","လေ့လာရန်","Screen (template)","Screen (template)","""
<p class="lead">Zepa's own template syntax — no <code>{% %}</code>. Escaped by default, small directive set, readable nesting.</p>
<h2>Syntax</h2>
<pre>@layout main
@slot title
  Posts
@endslot

@for post in posts
  &lt;h2&gt;@{post.title}&lt;/h2&gt;
  @if post.published
    &lt;p&gt;@{post.body}&lt;/p&gt;
  @else
    &lt;p&gt;Draft&lt;/p&gt;
  @endif
@endfor</pre>
<table><tr><th>Syntax</th><th>Meaning</th></tr>
<tr><td><code>@{post.title}</code></td><td>Escaped output (canonical)</td></tr>
<tr><td><code>@raw{post.body_html}</code></td><td>Raw output — <code>html</code> fields only, allowlist-sanitized</td></tr>
<tr><td><code>@for/@endfor</code>, <code>@if/@else/@endif</code></td><td>Loops and conditions, distinct end tags</td></tr>
<tr><td><code>@layout main</code> + <code>@slot/@yield</code></td><td>Layout inheritance</td></tr>
<tr><td><code>@include "partials/nav"</code></td><td>Partial (quoted path)</td></tr>
<tr><td><code>@csrf</code>, <code>@url</code></td><td>CSRF field, reverse URL</td></tr></table>
<h2>Safety rules</h2>
<ul><li>Expressions are dotted paths only — function calls are rejected at check time.</li>
<li><code>@raw{}</code> on a text field is a check error; raw output passes an <strong>allowlist</strong> sanitizer (tags <code>p br b i em strong a ul ol li code pre blockquote</code>, <code>a[href]</code> http/https/mailto/relative only).</li>
<li>Bare <code>@end</code> is rejected — <code>@endfor/@endif/@endslot</code> keep nesting obvious for humans and AI agents.</li>
<li>Legacy <code>{{key}}</code> still renders with a deprecation warning; removal is planned for 0.3.0.</li>
<li>Missing variables raise in dev, render empty in prod.</li></ul>
""","""
<p class="lead">Zepa ကိုယ်ပိုင် template syntax — <code>{% %}</code> မဟုတ်။ Default escaped၊ directive အနည်းငယ်ပဲ၊ nesting ဖတ်ရရှင်း။</p>
<h2>Syntax</h2>
<pre>@layout main
@slot title
  Posts
@endslot

@for post in posts
  &lt;h2&gt;@{post.title}&lt;/h2&gt;
  @if post.published
    &lt;p&gt;@{post.body}&lt;/p&gt;
  @else
    &lt;p&gt;Draft&lt;/p&gt;
  @endif
@endfor</pre>
<table><tr><th>Syntax</th><th>အဓိပ္ပာယ်</th></tr>
<tr><td><code>@{post.title}</code></td><td>Escaped output (canonical)</td></tr>
<tr><td><code>@raw{post.body_html}</code></td><td>Raw output — <code>html</code> field ပဲ၊ allowlist-sanitize လုပ်ပြီး</td></tr>
<tr><td><code>@for/@endfor</code>, <code>@if/@else/@endif</code></td><td>Loop နဲ့ condition၊ end tag ခွဲထား</td></tr>
<tr><td><code>@layout main</code> + <code>@slot/@yield</code></td><td>Layout inheritance</td></tr>
<tr><td><code>@include "partials/nav"</code></td><td>Partial (quoted path)</td></tr>
<tr><td><code>@csrf</code>, <code>@url</code></td><td>CSRF field၊ reverse URL</td></tr></table>
<h2>Safety စည်းကမ်း</h2>
<ul><li>Expression က dotted path ပဲ — function call ကို check time မှာ reject လုပ်တယ်။</li>
<li>Text field မှာ <code>@raw{}</code> က check error; raw output က <strong>allowlist</strong> sanitizer ကို ဖြတ်တယ် (tag <code>p br b i em strong a ul ol li code pre blockquote</code>၊ <code>a[href]</code> http/https/mailto/relative ပဲ)။</li>
<li>Bare <code>@end</code> ကို reject လုပ်တယ် — <code>@endfor/@endif/@endslot</code> က လူနဲ့ AI agent နှစ်ယောက်စလုံးအတွက် nesting ရှင်းစေတယ်။</li>
<li>Legacy <code>{{key}}</code> က deprecation warning နဲ့ ဆက် render ဖြစ်တယ်; 0.3.0 မှာ ဖျက်ဖို့ plan။</li>
<li>Missing variable က dev မှာ raise၊ prod မှာ empty render။</li></ul>
"""),
("routes-guards","Learn","လေ့လာရန်","Routes & guards","Routes & guards","""
<p class="lead">Typed routes, manual-over-auto precedence, and guards attached to each route — not global guesswork.</p>
<h2>Typed params</h2>
<pre>route GET "/post/:id:int" -&gt; show_post
# /post/42  -> handler receives int 42
# /post/abc -> 404, handler never runs</pre>
<h2>Precedence and conflicts</h2>
<p>Manual routes are matched before auto-generated CRUD. Duplicate routes, duplicate names, unknown guards and manual/auto collisions are <code>zepa web check</code> errors. <code>zepa web routes</code> prints the resolved table — manual first, then auto — so what runs is never a mystery.</p>
<h2>Per-route guards</h2>
<table><tr><th>Guard</th><th>Use</th></tr>
<tr><td><code>[login, csrf]</code></td><td>Browser form routes (session cookie)</td></tr>
<tr><td><code>[token]</code></td><td>API routes — <code>Authorization: Bearer</code> header only, no CSRF</td></tr>
<tr><td><code>security_headers</code></td><td>The only global default</td></tr></table>
<p>A token carried in a cookie is rejected — that separation is what keeps API routes CSRF-safe by construction. CSRF accepts the <code>@csrf</code> form field or the <code>X-CSRF-TOKEN</code> header (for Inertia XHR). CORS is same-origin by default; cross-origin is opt-in exact origins, and <code>*</code> with credentials is a check error, never emitted.</p>
<h2>404 vs 405</h2>
<p>Unknown path → 404. Known path, wrong method → 405 with an <code>Allow</code> header. Reverse routing by name keeps URLs in one place.</p>
""","""
<p class="lead">Typed route၊ manual က auto ကိုနိုင်၊ guard က route တစ်ခုချင်းမှာ — global ခန့်မှန်းချက် မဟုတ်။</p>
<h2>Typed param</h2>
<pre>route GET "/post/:id:int" -&gt; show_post
# /post/42  -> handler က int 42 ရ
# /post/abc -> 404၊ handler မ run</pre>
<h2>Precedence နဲ့ conflict</h2>
<p>Manual route ကို auto-generated CRUD ထက် အရင် match လုပ်တယ်။ Route ထပ်၊ name ထပ်၊ guard မသိ၊ manual/auto တိုက်တာတွေက <code>zepa web check</code> error။ <code>zepa web routes</code> က resolved table ကို ပြတယ် — manual အရင်၊ ပြီးမှ auto — run မယ့်ဟာ လျှို့ဝှက်ချက် မဟုတ်ဘူး။</p>
<h2>Route တစ်ခုချင်း guard</h2>
<table><tr><th>Guard</th><th>အသုံး</th></tr>
<tr><td><code>[login, csrf]</code></td><td>Browser form route (session cookie)</td></tr>
<tr><td><code>[token]</code></td><td>API route — <code>Authorization: Bearer</code> header ပဲ၊ CSRF မလို</td></tr>
<tr><td><code>security_headers</code></td><td>Global default တစ်ခုတည်း</td></tr></table>
<p>Cookie ထဲက token ကို reject လုပ်တယ် — အဲဒီ ခွဲခြားမှုကပဲ API route တွေကို CSRF-safe ဖြစ်စေတာ။ CSRF က <code>@csrf</code> form field ဒါမှမဟုတ် <code>X-CSRF-TOKEN</code> header (Inertia XHR အတွက်) လက်ခံတယ်။ CORS က same-origin default; cross-origin က opt-in exact origin ပဲ၊ credentials နဲ့ <code>*</code> က check error၊ ဘယ်တော့မှ မထုတ်ဘူး။</p>
<h2>404 vs 405</h2>
<p>Path မသိ → 404။ Path သိ၊ method မှား → <code>Allow</code> header နဲ့ 405။ Name နဲ့ reverse routing က URL တွေကို တစ်နေရာတည်း ထားတယ်။</p>
"""),
("forms-admin","Learn","လေ့လာရန်","Forms & admin","Form နဲ့ admin","""
<p class="lead"><code>expose: form</code> generates validation and fields. <code>expose: admin</code> generates a login-guarded admin. Neither invents routes you did not ask for.</p>
<h2>Forms</h2>
<p>In 0.1.0, <code>expose: form</code> means generated validation + field generation only — no auto form routes. You write the action, validate with the Shape, and re-render with errors and old input:</p>
<pre>route GET  "/post/new" -&gt; new_post    guard [login]
route POST "/post"     -&gt; create_post guard [login, csrf]
# create_post: validate(shape, data) -> errors ? re-render : save + redirect</pre>
<p>Validation covers text/email/int/bool, required, min/max — derived from the Shape, so the form, API and admin can never disagree about what is valid. Every browser form carries <code>@csrf</code>.</p>
<h2>Admin</h2>
<ul><li>List table + form fields generated from the Shape, output escaped</li>
<li>Drafts visible in admin (login-guarded) even though the public API hides them</li>
<li><code>admin_search</code> fields, bounded pagination (20 default / 100 max) with totals</li>
<li>Auto admin polish (filters, ordering) is a 0.2 item — basic admin first, honestly labelled</li></ul>
<div class="callout">Admin is generated from the same declaration as everything else. There is no second admin model to keep in sync.</div>
""","""
<p class="lead"><code>expose: form</code> က validation နဲ့ field generate လုပ်တယ်။ <code>expose: admin</code> က login-guarded admin generate လုပ်တယ်။ နှစ်ခုလုံး မတောင်းတဲ့ route ကို မထွင်ဘူး။</p>
<h2>Form</h2>
<p>0.1.0 မှာ <code>expose: form</code> ဆိုတာ generated validation + field generation ပဲ — auto form route မဟုတ်ဘူး။ Action ကိုယ်တိုင်ရေး၊ Shape နဲ့ validate လုပ်၊ error နဲ့ old input နဲ့ ပြန် render:</p>
<pre>route GET  "/post/new" -&gt; new_post    guard [login]
route POST "/post"     -&gt; create_post guard [login, csrf]
# create_post: validate(shape, data) -> errors ? re-render : save + redirect</pre>
<p>Validation က text/email/int/bool၊ required၊ min/max — Shape ကနေ ဆင်းသက်လို့ form, API, admin က ဘာမှန်လဲ ဆိုတာမှာ ကွဲလွဲလို့ မရဘူး။ Browser form တိုင်းမှာ <code>@csrf</code> ပါတယ်။</p>
<h2>Admin</h2>
<ul><li>List table + form field က Shape က generate၊ output escaped</li>
<li>Public API က ဖျောက်ထားတဲ့ draft ကို admin (login-guarded) မှာ မြင်ရ</li>
<li><code>admin_search</code> field၊ bounded pagination (20 default / 100 max) total နဲ့</li>
<li>Admin polish (filter, ordering) က 0.2 အရာ — basic admin အရင်၊ honest label နဲ့</li></ul>
<div class="callout">Admin က ကျန်တာတွေလိုပဲ ကြေညာချက်တစ်ခုတည်းက generate လုပ်တယ်။ Sync ထားရမယ့် ဒုတိယ admin model မရှိဘူး။</div>
"""),
("database","Learn","လေ့လာရန်","Database & ORM","Database နဲ့ ORM","""
<p class="lead">SQLite runs today. Postgres, MySQL, MongoDB and Redis are builder/protocol-ready — stated honestly until the tcp driver lands.</p>
<h2>SQLite (runnable)</h2>
<ul><li>Guest <code>db_open/exec/query/close</code>, one statement at a time, positional <code>?</code> binds only</li>
<li>Authorizer-guarded: no ATTACH, no load_extension, no PRAGMA writes, workspace-confined paths</li>
<li>Caps: 8 handles, 64KiB statements, 10k rows, 10s — fail-closed for untrusted/WASM</li></ul>
<h2>ORM</h2>
<p>The <code>orm</code> package provides models/fields, <code>belongs_to/has_many/many_to_many</code> with join DDL, and a queryset (<code>filter/exclude/order/limit/offset/select_related</code>) that emits <code>?</code>-bound SQL only. A Shape compiles to an orm model, so web and non-web code share one declaration.</p>
<h2>Other databases (driver-ready)</h2>
<table><tr><th>Package</th><th>Ready</th><th>Waiting on</th></tr>
<tr><td><code>postgres</code></td><td>DSN, <code>$1</code> placeholders, upsert, transactions</td><td>tcp builtin</td></tr>
<tr><td><code>mysql</code></td><td>DSN, quoting, InnoDB/utf8mb4 DDL, upsert</td><td>tcp builtin</td></tr>
<tr><td><code>mongodb</code></td><td>URI, filter/update operators, aggregation, indexes</td><td>tcp builtin</td></tr>
<tr><td><code>redis</code></td><td>RESP2 encode/decode, commands, pub/sub, cache-aside</td><td>tcp builtin</td></tr></table>
<div class="callout warn">Abstraction leaks are named, not hidden: MongoDB has no SQL migration, Redis has no tables. SQLite is proven end-to-end first; the rest are “driver-ready”, never “supported” before they connect.</div>
""","""
<p class="lead">SQLite အခု run ရတယ်။ Postgres, MySQL, MongoDB, Redis က builder/protocol-ready — tcp driver မလာမချင်း honest ပြောထားတယ်။</p>
<h2>SQLite (run ရ)</h2>
<ul><li>Guest <code>db_open/exec/query/close</code>၊ တစ်ခါ statement တစ်ခု၊ positional <code>?</code> bind ပဲ</li>
<li>Authorizer-guarded: ATTACH မရ၊ load_extension မရ၊ PRAGMA write မရ၊ path က workspace အတွင်း</li>
<li>Cap: handle 8၊ statement 64KiB၊ row 10k၊ 10s — untrusted/WASM အတွက် fail-closed</li></ul>
<h2>ORM</h2>
<p><code>orm</code> package က model/field၊ join DDL နဲ့ <code>belongs_to/has_many/many_to_many</code>၊ <code>?</code>-bound SQL ပဲ ထုတ်တဲ့ queryset (<code>filter/exclude/order/limit/offset/select_related</code>) ပေးတယ်။ Shape က orm model အဖြစ် compile ဖြစ်လို့ web နဲ့ non-web code က ကြေညာချက်တစ်ခု မျှသုံးတယ်။</p>
<h2>ကျန် database (driver-ready)</h2>
<table><tr><th>Package</th><th>Ready</th><th>စောင့်နေတာ</th></tr>
<tr><td><code>postgres</code></td><td>DSN၊ <code>$1</code> placeholder၊ upsert၊ transaction</td><td>tcp builtin</td></tr>
<tr><td><code>mysql</code></td><td>DSN၊ quoting၊ InnoDB/utf8mb4 DDL၊ upsert</td><td>tcp builtin</td></tr>
<tr><td><code>mongodb</code></td><td>URI၊ filter/update operator၊ aggregation၊ index</td><td>tcp builtin</td></tr>
<tr><td><code>redis</code></td><td>RESP2 encode/decode၊ command၊ pub/sub၊ cache-aside</td><td>tcp builtin</td></tr></table>
<div class="callout warn">Abstraction leak ကို နာမည်တပ်ပြောတယ်၊ မဖုံးဘူး: MongoDB မှာ SQL migration မရှိ၊ Redis မှာ table မရှိ။ SQLite ကို အစဆုံး prove အရင်လုပ်; ကျန်တာက တကယ်မချိတ်မချင်း “driver-ready” ပဲ၊ “supported” မဟုတ်ဘူး။</div>
"""),
("api","Learn","လေ့လာရန်","JSON API","JSON API","""
<p class="lead">Versioned from day one, one error format, bounded lists. Auto CRUD from <code>expose: api</code>; custom actions explicit.</p>
<h2>Shape of the API</h2>
<pre>GET    /api/v1/posts            # auto list (api_where applied)
POST   /api/v1/posts            # auto create (api_write + server_set)
GET    /api/v1/posts/:id:int    # auto detail
POST   /api/v1/posts/:id:int/publish   # your custom action [token]</pre>
<h2>Responses</h2>
<pre>{ "data": [ ... ], "next_cursor": 42 }
{ "error": { "code": "not_found", "message": "Post not found" } }</pre>
<ul><li>Pagination: cursor-based, 20 default / 100 max — unbounded lists are never emitted</li>
<li>Errors: always <code>{error:{code,message}}</code>, no stack traces in prod</li>
<li>Auth: <code>Authorization: Bearer</code> header only; cookie tokens rejected; no CSRF on API routes</li>
<li>Draft safety: <code>api_where</code> filters rows before <code>hide_from_api</code> hides fields</li></ul>
<h2>Versioning</h2>
<p><code>/api/v1/</code> from the start, so a future v2 never breaks existing clients silently. Auto API polish is a 0.2 item; the contract above is frozen now so clients can build against it.</p>
""","""
<p class="lead">Day one ကနေ versioned၊ error format တစ်ခု၊ list bounded။ <code>expose: api</code> က auto CRUD; custom action က explicit။</p>
<h2>API ပုံစံ</h2>
<pre>GET    /api/v1/posts            # auto list (api_where ပါ)
POST   /api/v1/posts            # auto create (api_write + server_set)
GET    /api/v1/posts/:id:int    # auto detail
POST   /api/v1/posts/:id:int/publish   # custom action [token]</pre>
<h2>Response</h2>
<pre>{ "data": [ ... ], "next_cursor": 42 }
{ "error": { "code": "not_found", "message": "Post not found" } }</pre>
<ul><li>Pagination: cursor-based၊ 20 default / 100 max — unbounded list ဘယ်တော့မှ မထုတ်</li>
<li>Error: အမြဲ <code>{error:{code,message}}</code>၊ prod မှာ stack trace မပါ</li>
<li>Auth: <code>Authorization: Bearer</code> header ပဲ; cookie token reject; API route မှာ CSRF မလို</li>
<li>Draft safety: <code>hide_from_api</code> က field မဖျောက်ခင် <code>api_where</code> က row filter အရင်လုပ်</li></ul>
<h2>Versioning</h2>
<p>အစကတည်းက <code>/api/v1/</code> မို့ နောင် v2 က ရှိပြီး client ကို တိတ်တိတ် မချိုးဘူး။ Auto API polish က 0.2 အရာ; အပေါ်က contract က အခု freeze လုပ်ထားလို့ client တွေ ဆောက်လို့ရပြီ။</p>
"""),
("auth-security","Learn","လေ့လာရန်","Auth & security","Auth နဲ့ security","""
<p class="lead">Safe by default, and honest about the one gate that is not passed yet: password hashing.</p>
<h2>Build order</h2>
<ol><li><code>http_serve</code> minimal + static serving</li>
<li>Server-side sessions + CSRF</li>
<li>argon2id builtin</li>
<li>Account feature (register/login/reset)</li></ol>
<p>Shipping is blocked until step 3: the ship gate fails on iterated SHA-256 hashing, debug mode, or a missing <code>schema.lock</code>. Dev mode warns loudly instead.</p>
<h2>Sessions</h2>
<ul><li>Server-side <code>sessions</code> table; cookie carries only an opaque id, row stores its hash</li>
<li>Login rotates the id (fixation defence), logout deletes the row, 14-day expiry</li>
<li>Cookie: HttpOnly + SameSite=Lax always; Secure in prod/https only, so dev login works on localhost</li>
<li>Login throttle: 5 failures / 15 minutes locks the key for 15 minutes</li></ul>
<h2>Threat table (summary)</h2>
<table><tr><th>Threat</th><th>Defence</th></tr>
<tr><td>XSS</td><td>Escaped <code>@{}</code>, allowlist-sanitized <code>@raw{}</code> html-only</td></tr>
<tr><td>SQL injection</td><td><code>?</code> binds only, identifier validation</td></tr>
<tr><td>Mass assignment</td><td><code>api_write</code> + <code>server_set</code></td></tr>
<tr><td>Draft leak</td><td><code>api_where</code> row filter</td></tr>
<tr><td>CSRF</td><td>Form field + header, token guard header-only</td></tr>
<tr><td>Brute force</td><td>Login throttle</td></tr>
<tr><td>Stack leak</td><td>Prod generic errors, dev file+line page (EN/MM)</td></tr></table>
""","""
<p class="lead">Default safe၊ မပြီးသေးတဲ့ gate တစ်ခုကိုလည်း honest: password hashing။</p>
<h2>ဆောက်တဲ့ အစဉ်</h2>
<ol><li><code>http_serve</code> minimal + static serving</li>
<li>Server-side session + CSRF</li>
<li>argon2id builtin</li>
<li>Account feature (register/login/reset)</li></ol>
<p>အဆင့် ၃ မပြီးမချင်း ship ပိတ်ထားတယ်: ship gate က iterated SHA-256 hashing၊ debug mode၊ <code>schema.lock</code> ပျောက်တာမှာ fail ဖြစ်တယ်။ Dev mode မှာ အကျယ်ကြီး သတိပေးတယ်။</p>
<h2>Session</h2>
<ul><li>Server-side <code>sessions</code> table; cookie က opaque id ပဲ သယ်၊ row က hash သိမ်း</li>
<li>Login မှာ id rotate (fixation ကာ)၊ logout မှာ row ဖျက်၊ 14 ရက် expiry</li>
<li>Cookie: HttpOnly + SameSite=Lax အမြဲ; Secure က prod/https ပဲ၊ dev login က localhost မှာ အလုပ်လုပ်</li>
<li>Login throttle: 15 မိနစ်အတွင်း 5 ကြိမ် fail ရင် 15 မိနစ် lock</li></ul>
<h2>Threat table (အကျဉ်း)</h2>
<table><tr><th>Threat</th><th>ကာကွယ်မှု</th></tr>
<tr><td>XSS</td><td>Escaped <code>@{}</code>၊ allowlist-sanitized <code>@raw{}</code> html-only</td></tr>
<tr><td>SQL injection</td><td><code>?</code> bind ပဲ၊ identifier validation</td></tr>
<tr><td>Mass assignment</td><td><code>api_write</code> + <code>server_set</code></td></tr>
<tr><td>Draft leak</td><td><code>api_where</code> row filter</td></tr>
<tr><td>CSRF</td><td>Form field + header၊ token guard header-only</td></tr>
<tr><td>Brute force</td><td>Login throttle</td></tr>
<tr><td>Stack leak</td><td>Prod generic error၊ dev file+line page (EN/MM)</td></tr></table>
"""),
("frontend","Learn","လေ့လာရန်","React / Vue / Inertia / Vite","React / Vue / Inertia / Vite","""
<p class="lead">Use Zepa Web as the backend for a React or Vue SPA — Inertia-compatible page protocol, Vite for assets.</p>
<div class="callout warn"><strong>Protocol-compatible by design; adapter verification pending</strong> (clean-machine <code>npm install</code> + <code>vite build</code>, first-visit hydrate, form POST → 303). JS starters are templates until that verification runs. Vite dev/HMR is a 0.2 feature; the 0.1.0 quick start is the @ Screen blog.</div>
<h2>How a page loads</h2>
<ol><li>First visit: HTML shell with <code>data-page</code> (escaped JSON) + Vite asset tags</li>
<li>Navigation: <code>X-Inertia</code> request → JSON page object <code>{component, props, url, version}</code></li>
<li>Stale asset version → 409 + <code>X-Inertia-Location</code> full reload</li>
<li>Partial reloads fetch only requested props; lazy props evaluate on demand</li></ol>
<h2>Props safety</h2>
<p>Shared props (auth, csrf token, flash) merge into every page. Shape props go through the same <code>api_where</code> + <code>hide_from_api</code> filtering as the API — draft rows never reach React/Vue props. Add <code>spa</code> to <code>expose</code> to enable the surface.</p>
<h2>Vite</h2>
<ul><li>Dev: <code>@vite/client</code> + entry tags (React refresh preamble when needed); dev proxy sends asset/HMR paths to Vite, page/API/auth to Zepa</li>
<li>Prod: hashed CSS/JS + modulepreload tags from <code>.vite/manifest.json</code></li>
<li>Generated <code>vite.config</code> for react/vue/svelte with manifest + <code>/api</code> proxy</li>
<li>No SSR yet — shell + hydration only, stated plainly</li></ul>
""","""
<p class="lead">Zepa Web ကို React/Vue SPA ရဲ့ backend အဖြစ် သုံး — Inertia-compatible page protocol၊ asset အတွက် Vite။</p>
<div class="callout warn"><strong>Protocol-compatible by design; adapter verification pending</strong> (clean-machine <code>npm install</code> + <code>vite build</code>၊ first-visit hydrate၊ form POST → 303)။ အဲဒီ verification မလုပ်မချင်း JS starter တွေက template ပဲ။ Vite dev/HMR က 0.2 feature; 0.1.0 quick start က @ Screen blog။</div>
<h2>Page load ပုံ</h2>
<ol><li>ပထမအကြိမ်: <code>data-page</code> (escaped JSON) + Vite asset tag ပါတဲ့ HTML shell</li>
<li>Navigation: <code>X-Inertia</code> request → JSON page object <code>{component, props, url, version}</code></li>
<li>Asset version ဟောင်း → 409 + <code>X-Inertia-Location</code> full reload</li>
<li>Partial reload က တောင်းတဲ့ prop ပဲ ယူ; lazy prop က လိုမှ evaluate</li></ol>
<h2>Props safety</h2>
<p>Shared prop (auth, csrf token, flash) က page တိုင်းမှာ merge ဖြစ်တယ်။ Shape prop က API လိုပဲ <code>api_where</code> + <code>hide_from_api</code> filter ကို ဖြတ်တယ် — draft row က React/Vue props ထဲ မရောက်ဘူး။ Surface ဖွင့်ဖို့ <code>expose</code> မှာ <code>spa</code> ထည့်။</p>
<h2>Vite</h2>
<ul><li>Dev: <code>@vite/client</code> + entry tag (လိုရင် React refresh preamble); dev proxy က asset/HMR path ကို Vite၊ page/API/auth ကို Zepa ပို့</li>
<li>Prod: <code>.vite/manifest.json</code> က hashed CSS/JS + modulepreload tag</li>
<li>React/vue/svelte အတွက် manifest + <code>/api</code> proxy ပါတဲ့ <code>vite.config</code> generate</li>
<li>SSR မပါသေး — shell + hydration ပဲ၊ အတိအလင်း ပြောထားတယ်</li></ul>
"""),
("commands","Reference","Reference","Commands","Command များ","""
<p class="lead">Six commands cover the whole flow: new → dev → check → routes → test → ship.</p>
<table><tr><th>Command</th><th>Does</th><th>State</th></tr>
<tr><td><code>zepa web new</code></td><td>Scaffold a project (blog slice)</td><td>Starter ready</td></tr>
<tr><td><code>zepa web dev</code></td><td>Dev server, hot reload, request log</td><td>Needs http_serve (v2.15; not in v2.14)</td></tr>
<tr><td><code>zepa web check</code></td><td>Route/shape/screen conflicts, guard and raw-html rules</td><td>Core ready</td></tr>
<tr><td><code>zepa web routes</code></td><td>Resolved route table (manual, then auto)</td><td>Core ready</td></tr>
<tr><td><code>zepa web test</code></td><td>Test client — full dispatch without a server</td><td>Core ready</td></tr>
<tr><td><code>zepa web ship</code></td><td>Single binary (runtime + app + public/ embedded), gated</td><td>Gate ready, server pending</td></tr></table>
<h2>Ship gate</h2>
<p><code>ship</code> fails — it does not warn — on weak password hashing, debug mode, missing <code>schema.lock</code>, or a committed secret. Fix the cause; there is no <code>--force</code>.</p>
<h2>Observability</h2>
<ul><li>Dev error page: file + line, EN/MM</li>
<li>Prod: generic error, no stack</li>
<li>Dev request log: method, path, status, duration ms</li></ul>
""","""
<p class="lead">Command ၆ ခုက flow အကုန် ကာမိတယ်: new → dev → check → routes → test → ship။</p>
<table><tr><th>Command</th><th>လုပ်တာ</th><th>အခြေအနေ</th></tr>
<tr><td><code>zepa web new</code></td><td>Project scaffold (blog slice)</td><td>Starter ready</td></tr>
<tr><td><code>zepa web dev</code></td><td>Dev server၊ hot reload၊ request log</td><td>http_serve လို (v2.15; v2.14 ထဲ မပါ)</td></tr>
<tr><td><code>zepa web check</code></td><td>Route/shape/screen conflict၊ guard နဲ့ raw-html စည်းကမ်း</td><td>Core ready</td></tr>
<tr><td><code>zepa web routes</code></td><td>Resolved route table (manual၊ ပြီးမှ auto)</td><td>Core ready</td></tr>
<tr><td><code>zepa web test</code></td><td>Test client — server မလိုဘဲ dispatch အပြည့်</td><td>Core ready</td></tr>
<tr><td><code>zepa web ship</code></td><td>Single binary (runtime + app + public/ embed)၊ gated</td><td>Gate ready၊ server ကျန်</td></tr></table>
<h2>Ship gate</h2>
<p><code>ship</code> က သတိပေးတာ မဟုတ် fail ဖြစ်တယ် — weak password hashing၊ debug mode၊ <code>schema.lock</code> ပျောက်၊ secret commit လုပ်ထားရင်။ အကြောင်းရင်း ပြင်; <code>--force</code> မရှိဘူး။</p>
<h2>Observability</h2>
<ul><li>Dev error page: file + line၊ EN/MM</li>
<li>Prod: generic error၊ stack မပါ</li>
<li>Dev request log: method၊ path၊ status၊ duration ms</li></ul>
"""),
("status","Reference","Reference","Status & limits","အခြေအနေနှင့် ကန့်သတ်ချက်","""
<p class="lead">Implemented locally is not verified, and verified is not shipped. This page is the honest ledger.</p>
<h2>Phases</h2>
<table><tr><th>Phase</th><th>Scope</th></tr>
<tr><td><strong>0.1.0 MVP</strong></td><td>http_serve minimal + static, SQLite, Shape/Action/Screen blog end-to-end, session + CSRF, argon2id, safe-add migrations, new/dev/check/test, single binary</td></tr>
<tr><td><strong>0.2</strong></td><td>Auto API polish, admin basic+, Vite dev/HMR, Inertia adapter verified</td></tr>
<tr><td>**0.3.0 (live)**</td><td> argon2id + Inertia completion (needs Zepa >=2.15.0); still pending: Postgres driver (after tcp), admin filter/order/pagination, migration rename/review, legacy `{{key}}` removal</td></tr></table>
<h2>Pending today</h2>
<ul>
<li><code>http_serve</code> release — on master for v2.15, not in v2.14; dispatch core is in v2.14, runnable server arrives with v2.15</li>
<li>argon2id — shipped in web 0.3.0 / auth 0.2.0 (legacy iterated-SHA-256 hashes upgrade on login; ship gate blocks weak hashing)</li>
<li>Registry index signing (checksum-only today; <code>web</code> 0.2.0 live, 79 packages)</li>
<li>Inertia adapter npm verification; SSR</li>
<li>Postgres/MySQL/MongoDB/Redis network drivers (tcp builtin)</li>
<li>Session-id CSPRNG builtin</li></ul>
<h2>Freeze rule</h2>
<p>`http_serve` (Zepa v2.15.0) and argon2id (web 0.3.0) have shipped; no new surfaces until, in order: blog MVP end-to-end → Inertia adapter verification → then announce. Scope discipline is a feature.</p>
<h2>Full documents</h2>
<ul>
<li><a href="https://github.com/ZepaLang-Dev/zepa-web-docs/blob/main/docs/FLOW-FINAL-DETAILED.md">Full flow (EN)</a> · <a href="https://github.com/ZepaLang-Dev/zepa-web-docs/blob/main/docs/FLOW-FINAL-DETAILED_MM.md">အပြည့်အစုံ (MM)</a></li>
<li><a href="https://github.com/ZepaLang-Dev/zepa-web-docs/blob/main/docs/FLOW-V2.3.md">v2.3 freeze patch</a></li>
<li><a href="https://github.com/ZepaLang-Dev/zepa-web-docs/blob/main/docs/FRONTEND-INTEGRATION.md">Frontend integration</a></li>
<li><a href="https://github.com/ZepaLang-Dev/zepa-web-docs/blob/main/docs/HTTP_SERVE.md">http_serve design</a></li></ul>
""","""
<p class="lead">Local implement ပြီးတာက verified မဟုတ်၊ verified က shipped မဟုတ်။ ဒီ page က honest ledger။</p>
<h2>Phase တွေ</h2>
<table><tr><th>Phase</th><th>Scope</th></tr>
<tr><td><strong>0.1.0 MVP</strong></td><td>http_serve minimal + static၊ SQLite၊ Shape/Action/Screen blog အစဆုံး၊ session + CSRF၊ argon2id၊ safe-add migration၊ new/dev/check/test၊ single binary</td></tr>
<tr><td><strong>0.2</strong></td><td>Auto API polish၊ admin basic+၊ Vite dev/HMR၊ Inertia adapter verified</td></tr>
<tr><td>**0.3.0 (live)**</td><td> argon2id + Inertia completion (Zepa >=2.15.0 လို); ကျန်သေး: Postgres driver (tcp နောက်), admin filter/order/pagination, migration rename/review, legacy `{{key}}` ဖျက်</td></tr></table>
<h2>အခု ကျန်တာ</h2>
<ul>
<li><code>http_serve</code> release — master မှာ v2.15 အတွက်၊ v2.14 ထဲ မပါ; dispatch core က v2.14 ထဲ ပြီး၊ runnable server က v2.15 နဲ့ လာမယ်</li>
<li>argon2id — web 0.3.0 / auth 0.2.0 ထဲ ပါလာပြီ (legacy iterated-SHA-256 hash က login မှာ upgrade ဖြစ်; ship gate က weak hashing ကို block)</li>
<li>Registry index signing (အခု checksum-only; <code>web</code> 0.2.0 live, 79 packages)</li>
<li>Inertia adapter npm verification; SSR</li>
<li>Postgres/MySQL/MongoDB/Redis network driver (tcp builtin)</li>
<li>Session-id CSPRNG builtin</li></ul>
<h2>Freeze စည်းကမ်း</h2>
<p>Surface အသစ် မထည့်မချင်း အစဉ်: http_serve + static + clean-machine curl test → argon2id → blog MVP အစဆုံး → Inertia verification → ပြီးမှ announce။ Scope discipline က feature တစ်ခု။</p>
<h2>Document အပြည့်အစုံ</h2>
<ul>
<li><a href="https://github.com/ZepaLang-Dev/zepa-web-docs/blob/main/docs/FLOW-FINAL-DETAILED.md">Full flow (EN)</a> · <a href="https://github.com/ZepaLang-Dev/zepa-web-docs/blob/main/docs/FLOW-FINAL-DETAILED_MM.md">အပြည့်အစုံ (MM)</a></li>
<li><a href="https://github.com/ZepaLang-Dev/zepa-web-docs/blob/main/docs/FLOW-V2.3.md">v2.3 freeze patch</a></li>
<li><a href="https://github.com/ZepaLang-Dev/zepa-web-docs/blob/main/docs/FRONTEND-INTEGRATION.md">Frontend integration</a></li>
<li><a href="https://github.com/ZepaLang-Dev/zepa-web-docs/blob/main/docs/HTTP_SERVE.md">http_serve design</a></li></ul>
"""),
]

def sidebar(lang, current):
    out, group = [], None
    for slug, gen, gmy, ten, tmy, *_ in PAGES:
        g = gen if lang == "en" else gmy
        if g != group:
            out.append(f"<h4>{html.escape(g)}</h4>"); group = g
        cls = ' class="active"' if slug == current else ""
        out.append(f'<a{cls} href="{slug}.html">{html.escape(ten if lang=="en" else tmy)}</a>')
    return "".join(out)

def render(lang, i):
    slug, gen, gmy, ten, tmy, ben, bmy = PAGES[i]
    title = ten if lang == "en" else tmy
    body = ben if lang == "en" else bmy
    other = "my" if lang == "en" else "en"
    other_label = "မြန်မာ" if lang == "en" else "English"
    home = "../index.html" if lang == "en" else "../index-mm.html"
    search = "Search docs…" if lang == "en" else "Docs ရှာရန်…"
    prev = PAGES[i-1] if i > 0 else None
    nxt = PAGES[i+1] if i+1 < len(PAGES) else None
    pager = '<div class="pager">'
    pager += f'<a href="{prev[0]}.html">← {html.escape(prev[3] if lang=="en" else prev[4])}</a>' if prev else "<span></span>"
    pager += f'<a href="{nxt[0]}.html">{html.escape(nxt[3] if lang=="en" else nxt[4])} →</a>' if nxt else "<span></span>"
    pager += "</div>"
    return f"""<!DOCTYPE html>
<html lang="{'en' if lang=='en' else 'my'}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} — Zepa Web Docs</title><meta name="description" content="Zepa Web docs — {html.escape(title)}">
<link rel="stylesheet" href="../assets/style.css"></head><body>
<header><a class="logo" href="{home}">Zepa <span>Web</span></a>
<nav><a class="hide" href="core-idea.html">Learn</a><a class="hide" href="quick-start.html">Start</a>
<a href="https://github.com/ZepaLang-Dev/zepa-web">GitHub</a><a href="../{other}/{slug}.html">{other_label}</a>
<button class="iconbtn" id="theme" aria-label="theme">◐</button></nav></header>
<div class="layout"><aside><input id="search" placeholder="{search}">{sidebar(lang, slug)}</aside>
<main><div class="crumb"><a href="{home}">Zepa Web Docs</a> / {html.escape(gen if lang=='en' else gmy)} / {html.escape(title)}</div>
<h1>{html.escape(title)}</h1>{body}{pager}</main></div>
<footer>Zepa Web · MIT · <a href="https://zepalang-dev.github.io/Zepa-Docs/">Zepa Docs</a> · self_hosted=false</footer>
<script src="../assets/site.js"></script></body></html>
"""

# home sidebar anchor -> generated page
ANCHORS = {"#start":"quick-start","#install":"install","#first-app":"first-app",
"#learn":"core-idea","#shape":"shape","#action":"action","#screen":"screen",
"#routes":"routes-guards","#database":"database","#frontend":"frontend",
"#security":"auth-security","#commands":"commands","#status":"status","#more":"status"}

def patch_home(name, lang):
    p = SITE / name
    text = p.read_text()
    for anchor, slug in ANCHORS.items():
        text = text.replace(f'href="{anchor}"', f'href="{lang}/{slug}.html"')
    p.write_text(text)

def main():
    for lang in ("en", "my"):
        (SITE / lang).mkdir(parents=True, exist_ok=True)
        for i, page in enumerate(PAGES):
            (SITE / lang / f"{page[0]}.html").write_text(render(lang, i))
    patch_home("index.html", "en")
    patch_home("index-mm.html", "my")
    print(f"generated {len(PAGES)*2} pages")

if __name__ == "__main__":
    main()
