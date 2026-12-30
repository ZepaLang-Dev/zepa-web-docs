# Zepa Web Docs

**Zepa Web** documentation (framework repo:
ZepaLang-Dev/zepa-web), EN + MM။

- `docs/FLOW-FINAL-DETAILED.md` / `_MM.md` — full flow, structure,
  security model, database, frontend, phase, decisions log
- `docs/FLOW-V2.3.md` — v2.3 design-freeze patch
- `docs/FRONTEND-INTEGRATION.md` — React/Vue/Inertia/Vite
- `docs/HTTP_SERVE.md` — server builtin design
- `site/index.html` / `site/index-mm.html` — static docs page
  (GitHub Pages ready, build မလို)

အခြေအနေ အမှန် (2026-12-31): Zepa **v2.14.0** က Latest ပါ
(Linux + Windows binary; macOS ကျန်သေး; `self_hosted=false`;
B4 က Linux + Windows partial ပဲ)။ `http_serve` က master မှာ
v2.15 အတွက် ရှိပြီး v2.14 ထဲ **မပါ**ပါ။ Registry live:
**79 packages**, `web` **0.2.0**, ကျန်တာ 0.1.0, signing
ကျန်သေး (checksum-only)။ Zepa Web dispatch core က v2.14 ထဲ
ပါတယ်; argon2id ကျန်သေး (အခု iterated SHA-256); SQLite
တကယ် run ရပြီး postgres/mysql/redis/mongodb က
builder/protocol-ready အဆင့်၊ TCP driver လိုသေးတယ်;
Inertia adapter verification ကျန်သေးတယ်။
Design v2.3 freeze — step တစ်ခုပြီးတိုင်း docs EN/MM update။

Live: https://zepalang-dev.github.io/zepa-web-docs/site/ ·
https://zepalang-dev.github.io/Zepa-Docs/web/ အောက်မှာလည်း ရှိတယ် ·
Framework: https://github.com/ZepaLang-Dev/zepa-web ·
Language: https://github.com/hidecard/zepa ·
Agent Skills + MCP: https://github.com/ZepaLang-Dev/zepa-skills

MIT။ Topics: zepa, web-framework, docs။
