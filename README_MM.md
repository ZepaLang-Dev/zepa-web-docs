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

အခြေအနေ အမှန် (2027-01-02): Zepa **v2.15.0** က Latest ပါ (Linux + Windows binary; macOS ကျန်သေး; `self_hosted=false`; B4 က Linux + Windows partial ပဲ)။ `http_serve` က v2.15.0 ထဲ ပါလာပြီ (dev server, sequential, TLS မပါ)။ Registry live: **79 packages**, `web` **0.3.0** နဲ့ `auth` **0.2.0** (နှစ်ခုလုံး Zepa >=2.15.0 လို; argon2id, legacy iterated-SHA-256 hash က login မှာ upgrade ဖြစ်), ကျန်တာ 0.1.0, signing ကျန်သေး (checksum-only)။ SQLite တကယ် run ရပြီး postgres/mysql/redis/mongodb က builder/protocol-ready အဆင့်၊ TCP driver လိုသေးတယ်; Inertia adapter verification ကျန်သေးတယ်။

**Seed-built release (အမှန်၊ 2027-01-02):** v2.15.0 နောက်ပိုင်း master က release workflow က shipped binary ကို seed ကနေ build တယ် (seed1 Python-host bootstrap၊ seed2 Zepa-compiled shipped binary၊ seed3 fixpoint check; release build မှာ cargo မပါ၊ Rust fallback တိတ်တိတ်မရှိ)၊ Rust reference နဲ့ 73-case seed CLI parity gate က စောင့်ကြည့်တယ်။ CI #1480 က 16 passed / 0 failed / 1 skipped၊ Windows seed parity ပါတယ်; Linux parity က 41 exact match / 32 declared divergence / 0 failed။ `self_hosted=false` အတိုင်းပဲ: v2.15.0 ကိုယ်တိုင်က Rust reference build ဖြစ်ပြီး flip က ပထမဆုံး seed-built tag release နဲ့ Linux/Windows/macOS downloaded-asset smoke ကို စောင့်ရမယ် (macOS seed leg မပြေးရသေး)။ Declared divergence တွေ ကျန်သေးတယ်၊ seed `check <file>` က frontend-only ဖြစ်တာအပါအဝင်။

Live: https://zepalang-dev.github.io/zepa-web-docs/site/ ·
https://zepalang-dev.github.io/Zepa-Docs/web/ အောက်မှာလည်း ရှိတယ် ·
Framework: https://github.com/ZepaLang-Dev/zepa-web ·
Language: https://github.com/hidecard/zepa ·
Agent Skills + MCP: https://github.com/ZepaLang-Dev/zepa-skills

MIT။ Topics: zepa, web-framework, docs။
