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

Honest status (2027-01-02): Zepa **v2.15.0** is Latest (Linux + Windows + macOS arm64 binaries with signatures + manifest, tag CI 22/22; `self_hosted=false`). `http_serve` ships in v2.15.0 (dev server, sequential, no TLS). Registry live: **79 packages**, `web` **0.3.0** and `auth` **0.2.0** (both need Zepa >=2.15.0; argon2id, legacy iterated-SHA-256 hashes upgrade on login), others 0.1.0, signing pending (checksum-only). SQLite runs; postgres/mysql/redis/mongodb are builder/protocol-ready and need a TCP driver; Inertia adapter verification is pending.

**Seed-built release (honest, 2027-01-02):** after v2.15.0, the release workflow on master builds the shipped binary from seed (seed1 Python-host bootstrap, seed2 Zepa-compiled shipped binary, seed3 fixpoint check; no cargo in the release build, no silent Rust fallback), gated by a 73-case seed CLI parity gate against the Rust reference. CI #1480 passed 16/0 with 1 skipped, including Windows seed parity; Linux parity is 41 exact match / 32 declared divergences / 0 failed. `self_hosted=false` still stands: v2.15.0 itself is the Rust reference build, and the flip waits for the first seed-built tag release plus downloaded-asset smoke on Linux, Windows and macOS (the macOS seed leg has not run yet). Declared divergences remain, including seed `check <file>` being frontend-only.

Live: https://zepalang-dev.github.io/zepa-web-docs/site/ ·
Also under https://zepalang-dev.github.io/Zepa-Docs/web/ ·
Framework: https://github.com/ZepaLang-Dev/zepa-web ·
Language: https://github.com/hidecard/zepa ·
Agent Skills + MCP: https://github.com/ZepaLang-Dev/zepa-skills

MIT. Topics: zepa, web-framework, docs.
