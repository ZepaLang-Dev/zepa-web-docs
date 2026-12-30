# Zepa Web Docs

Documentation for **Zepa Web** (framework repo:
ZepaLang-Dev/zepa-web), EN + MM.

- `docs/FLOW-FINAL-DETAILED.md` / `_MM.md` — full flow, structure,
  security model, databases, frontend, phases, decisions log
- `docs/FLOW-V2.3.md` — v2.3 design-freeze patch
- `docs/FRONTEND-INTEGRATION.md` — React/Vue/Inertia/Vite
- `docs/HTTP_SERVE.md` — server builtin design
- `site/index.html` / `site/index-mm.html` — static docs pages
  (GitHub Pages ready, no build step)

Honest status (2026-12-31): Zepa **v2.14.0** is Latest
(Linux + Windows binaries; macOS pending; `self_hosted=false`;
B4 partial, Linux + Windows only). `http_serve` is on master
for v2.15 and is **not** in v2.14. Registry live: **79
packages**, `web` **0.2.0**, others 0.1.0, signing pending
(checksum-only). Zepa Web dispatch core is in v2.14; argon2id
is pending (iterated SHA-256 now); SQLite runs, while
postgres/mysql/redis/mongodb are builder/protocol-ready and
need a TCP driver; Inertia adapter verification is pending.
Design frozen at v2.3 — docs update with every completed step, EN and MM.

Live: https://zepalang-dev.github.io/zepa-web-docs/site/ ·
Also under https://zepalang-dev.github.io/Zepa-Docs/web/ ·
Framework: https://github.com/ZepaLang-Dev/zepa-web ·
Language: https://github.com/hidecard/zepa ·
Agent Skills + MCP: https://github.com/ZepaLang-Dev/zepa-skills

MIT. Topics: zepa, web-framework, docs.
