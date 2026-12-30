# http_serve — design (prep, not implemented)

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


Goal: turn the `web` dispatch core into a runnable Django/Laravel-style
server without giving guest code raw sockets.

## Guest builtin (proposed, capability-gated like db_*/crypto)

```
http_serve(port, handler) -> never returns (until Ctrl-C / shutdown)
  handler(request_map) -> response_map
  request_map  = {method, path, query, headers, body, params:{}, user:""}
                 exactly web_request(...) shape, headers lower-cased
  response_map = {status, body, headers}   exactly web_response(...) shape
```

App side stays one line:

```
fn app(request): return web_dispatch(routes, middleware, request)
http_serve(8000, app)
```

## Safety contract (fail-closed, mirror guest SQLite rules)

- Permission `network:listen` required; denied in untrusted/WASM mode
  (`ZEPA_UNTRUSTED`), same fail-closed pattern as `db_open`.
- Bind `127.0.0.1` by default; `0.0.0.0` only via explicit
  `http_serve_on(host, port, handler)` + permission prompt/`--yes`.
- Caps: header block 64 KiB, body 1 MiB (413 over), header count 100,
  read timeout 10 s, handler timeout 30 s (500 + log, server stays up),
  max concurrent connections 128, keep-alive off in v1.
- HTTP/1.1 only v1; reject malformed request line/headers with 400,
  chunked request bodies 411/501 until implemented — never guess.
- Handler panic/error -> 500 text, no stack leak to client; error to stderr.
- Response: status line + headers as given, `content-length` computed
  by host (handler value ignored), `connection: close`.
- No TLS in v1 (reverse-proxy story, like Django runserver warning:
  "development server, not for production" printed on start).
- Graceful Ctrl-C shutdown; port-in-use = clear error, exit non-zero.

## CLI layer (Laravel artisan / Django manage.py equivalent)

```
zepa serve [--port 8000] [--host 127.0.0.1]   # dev server, reload later
zepa migrate [--check]                        # apply web_migration plans via db_*
zepa make:controller <Name> / make:model <Name>
zepa new web <name>                           # scaffold starter (registry:web)
```

`zepa serve` = load app entry, call its exported `app(request)`,
hand to `http_serve`. Until the builtin lands, `serve` must print the
honest blocker, not fake-listen. Starter `src/manage.zp` already
dispatches serve/migrate/help in that shape.

## Implementation order

1. Rust host: std TcpListener loop + parser + caps + tests (fuzz
   request parser), guest builtin registration + permission gate.
2. Seed/VM parity decision: server is host-only v1 (like db_* guest
   builtins); B4 seed does not need it. Document honestly.
3. `zepa serve` CLI + starter wiring; clean-machine curl test
   GET / 200, POST form+CSRF, 404/405, oversized body 413.
3b. Static serving is v1 scope (embedded public/, read-only,
   traversal guard, content-type by extension, hashed-asset
   immutable cache, etag/304). Pure decision core
   web_static_serve in the web package is implemented and
   test-passed; the host executes it. Embed without serve
   would break the blog MVP's first page.
4. Later: keep-alive, TLS, websocket/upgrade (Vite HMR dev
   proxy execution is a 0.2 feature), reload-on-change, workers.

## Honest status

Design only. No socket builtin exists in v2.13.0; `web` 0.1.0 is a
dispatch core. Do not claim "runnable server" until step 3 passes.
