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

Honest status (2027-01-02): Zepa **v2.15.0** is Latest
(Linux + Windows binaries; macOS pending; `self_hosted=false`;
B4 partial, Linux + Windows only). `http_serve` ships
in v2.15 (dev server, sequential, no TLS). Registry live: **79
packages**, `web` **0.3.0** (needs Zepa >= 2.15), `auth` **0.2.0** (Argon2id), signing pending
(checksum-only). Zepa Web dispatch core is in v2.15; argon2id
ships in web 0.3.0 / auth 0.2.0 (legacy iterated SHA-256 hashes upgrade on login); SQLite runs, while
postgres/mysql/redis/mongodb are builder/protocol-ready and
need a TCP driver; Inertia adapter verification is pending.
Design frozen at v2.3 — docs update with every completed step, EN and MM.

Live: https://zepalang-dev.github.io/zepa-web-docs/site/ ·
Also under https://zepalang-dev.github.io/Zepa-Docs/web/ ·
Framework: https://github.com/ZepaLang-Dev/zepa-web ·
Language: https://github.com/hidecard/zepa ·
Agent Skills + MCP: https://github.com/ZepaLang-Dev/zepa-skills

MIT. Topics: zepa, web-framework, docs.
