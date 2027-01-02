#!/usr/bin/env python3
"""Zepa Docs + Zepa Web docs: v2.15.0 / web 0.3.0 / seed-status sweep.

Targets (fresh checkouts, either or both):
  ZepaLang-Dev/Zepa-Docs       (language lessons EN+MM, site/, site/web/)
  ZepaLang-Dev/zepa-web-docs   (web docs site EN+MM)

Why: as of 2027-01-02 the EN README/home//web landing already say
v2.15.0 + web 0.3.0, but the MM /web/ landing, both READMEs_MM, the
whole zepa-web-docs site (EN+MM), the web status pages and the install
lessons still say v2.14.0 Latest / web 0.2.0 / http_serve on master /
argon2id pending, the EN /web/ status paragraph contradicts itself
(web 0.3.0 then web 0.2.0; roadmap grammar claims signing/Inertia/SSR
shipped), and the seed-built release status appears nowhere.

Truth applied (live fetch + memory 2027-01-02, see README.md here):
  - Zepa v2.15.0 Latest, Linux+Windows binaries, macOS pending
    (live release body wording; do not claim a macOS asset here),
    self_hosted=false, B4 partial.
  - http_serve ships in v2.15.0 (dev server, sequential, no TLS).
  - Registry 79 packages; web 0.3.0 + auth 0.2.0 live, both need
    Zepa >=2.15.0, argon2id (legacy iterated-SHA-256 upgrades on
    login); others 0.1.0; signing pending, checksum-only.
  - SQLite runs; postgres/mysql/redis/mongodb drivers not live;
    Inertia adapter verification pending.
  - Seed: release workflow on master (after v2.15.0) builds shipped
    binary from seed, no cargo, no silent Rust fallback, 73-case
    parity gate; CI #1480 16 passed/0 failed/1 skipped incl. Windows
    seed parity; Linux parity 41 match/32 declared/0 failed.
    self_hosted=false stands until first seed-built tag release +
    downloaded-asset smoke (Linux/Windows/macOS; macOS seed leg not
    run yet). v2.15.0 itself is the Rust reference build.

Usage:
  python3 patch_docs_web_v215.py --zepa-docs PATH [--zepa-web-docs PATH]
  python3 patch_docs_web_v215.py --zepa-docs PATH --check   # no writes
  python3 patch_docs_web_v215.py --zepa-docs PATH --dry-run # report only

Idempotent: a second run changes nothing. Exit 0 = clean, 2 = stale
patterns remain (listed file:line), 1 = usage/IO error. Historical
changelog lessons (18-changelog) and the dated design docs
(FLOW*/FRONTEND-INTEGRATION/HTTP_SERVE) are deliberately untouched.
"""
import argparse
import re
import sys
from pathlib import Path

# ---------------------------------------------------------------- canonical

STATUS_EN_MD = (
    "Honest status (2027-01-02): Zepa **v2.15.0** is Latest "
    "(Linux + Windows binaries; macOS pending; `self_hosted=false`; "
    "B4 partial, Linux + Windows only). `http_serve` ships in v2.15.0 "
    "(dev server, sequential, no TLS). Registry live: **79 packages**, "
    "`web` **0.3.0** and `auth` **0.2.0** (both need Zepa >=2.15.0; "
    "argon2id, legacy iterated-SHA-256 hashes upgrade on login), others "
    "0.1.0, signing pending (checksum-only). SQLite runs; "
    "postgres/mysql/redis/mongodb are builder/protocol-ready and need a "
    "TCP driver; Inertia adapter verification is pending."
)
STATUS_MM_MD = (
    "အခြေအနေ အမှန် (2027-01-02): Zepa **v2.15.0** က Latest ပါ "
    "(Linux + Windows binary; macOS ကျန်သေး; `self_hosted=false`; "
    "B4 က Linux + Windows partial ပဲ)။ `http_serve` က v2.15.0 ထဲ "
    "ပါလာပြီ (dev server, sequential, TLS မပါ)။ Registry live: "
    "**79 packages**, `web` **0.3.0** နဲ့ `auth` **0.2.0** (နှစ်ခုလုံး "
    "Zepa >=2.15.0 လို; argon2id, legacy iterated-SHA-256 hash က login "
    "မှာ upgrade ဖြစ်), ကျန်တာ 0.1.0, signing ကျန်သေး "
    "(checksum-only)။ SQLite တကယ် run ရပြီး "
    "postgres/mysql/redis/mongodb က builder/protocol-ready အဆင့်၊ "
    "TCP driver လိုသေးတယ်; Inertia adapter verification ကျန်သေးတယ်။"
)
SEED_EN_MD = (
    "**Seed-built release (honest, 2027-01-02):** after v2.15.0, the "
    "release workflow on master builds the shipped binary from seed "
    "(seed1 Python-host bootstrap, seed2 Zepa-compiled shipped binary, "
    "seed3 fixpoint check; no cargo in the release build, no silent "
    "Rust fallback), gated by a 73-case seed CLI parity gate against "
    "the Rust reference. CI #1480 passed 16/0 with 1 skipped, including "
    "Windows seed parity; Linux parity is 41 exact match / 32 declared "
    "divergences / 0 failed. `self_hosted=false` still stands: v2.15.0 "
    "itself is the Rust reference build, and the flip waits for the "
    "first seed-built tag release plus downloaded-asset smoke on Linux, "
    "Windows and macOS (the macOS seed leg has not run yet). Declared "
    "divergences remain, including seed `check <file>` being "
    "frontend-only."
)
SEED_MM_MD = (
    "**Seed-built release (အမှန်၊ 2027-01-02):** v2.15.0 နောက်ပိုင်း "
    "master က release workflow က shipped binary ကို seed ကနေ build "
    "တယ် (seed1 Python-host bootstrap၊ seed2 Zepa-compiled shipped "
    "binary၊ seed3 fixpoint check; release build မှာ cargo မပါ၊ Rust "
    "fallback တိတ်တိတ်မရှိ)၊ Rust reference နဲ့ 73-case seed CLI "
    "parity gate က စောင့်ကြည့်တယ်။ CI #1480 က 16 passed / 0 failed / "
    "1 skipped၊ Windows seed parity ပါတယ်; Linux parity က 41 exact "
    "match / 32 declared divergence / 0 failed။ `self_hosted=false` "
    "အတိုင်းပဲ: v2.15.0 ကိုယ်တိုင်က Rust reference build ဖြစ်ပြီး flip "
    "က ပထမဆုံး seed-built tag release နဲ့ Linux/Windows/macOS "
    "downloaded-asset smoke ကို စောင့်ရမယ် (macOS seed leg "
    "မပြေးရသေး)။ Declared divergence တွေ ကျန်သေးတယ်၊ seed "
    "`check <file>` က frontend-only ဖြစ်တာအပါအဝင်။"
)


def md_to_html(text: str) -> str:
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    return text


STATUS = {"en": STATUS_EN_MD, "mm": STATUS_MM_MD}
SEED = {"en": SEED_EN_MD, "mm": SEED_MM_MD}
SEED_MARKER = "Seed-built release ("

# ------------------------------------------------------------- phrase rules
# (name, regex, replacement) -- applied to every scoped file. Patterns are
# whitespace-tolerant and allow inline HTML tags / code ticks between words
# where the live pages wrap them. Specific phrases only: no blanket
# v2.14 -> v2.15 rewrite, so historical mentions survive.
S = r"(?:\s|<[^>]+>)+"
T = r"(?:`|</?code>)?"
RULES = [
    # hero / banner / registry line (docs home EN+MM, lesson banners)
    ("hero-version", r"Zepa v2\.14\.0(?=\s*(?:—|&mdash;|-)\s*B4 partial)",
     "Zepa v2.15.0"),
    ("banner-version", r"\bv2\.14\.0(?=\s*(?:·|&middot;)\s*B4 partial)",
     "v2.15.0"),
    ("registry-line-web",
     r"Registry 79 packages \(web 0\.2\.0, signing pending\)",
     "Registry 79 packages (web 0.3.0, auth 0.2.0, signing pending)"),
    ("registry-line-web-mm",
     r"Registry 79 packages \(web 0\.2\.0, signing ကျန်သေး\)",
     "Registry 79 packages (web 0.3.0, auth 0.2.0, signing ကျန်သေး)"),
    # install lessons / quick-start (EN+MM)
    ("install-release-en", r"get the v2\.14\.0 release",
     "get the v2.15.0 release"),
    ("install-release-mm", r"v2\.14\.0 release \(Linux/Windows; macOS ကျန်သေး\)",
     "v2.15.0 release (Linux/Windows; macOS ကျန်သေး)"),
    ("latest-release-en",
     r"(latest release,\s*(?:\*\*)?)v2\.14\.0", r"\g<1>v2.15.0"),
    ("marked-latest-en", r"v2\.14\.0 is marked Latest",
     "v2.15.0 is marked Latest"),
    ("macos-pending-for", r"macOS — pending for v2\.14\.0",
     "macOS — pending for v2.15.0"),
    ("macos-pending-for-html", r"macOS &mdash; pending for v2\.14\.0",
     "macOS &mdash; pending for v2.15.0"),
    ("expected-version", r"(?m)^(\s*(?:<code>)?)zepa 2\.14\.0\s*$",
     r"\g<1>zepa 2.15.0"),
    ("book-targets-en", r"(book targets\s+)v2\.14\.0", r"\g<1>v2.15.0"),
    ("targets-en", r"(This book targets\s+)v2\.14\.0", r"\g<1>v2.15.0"),
    # web quick-start blog starter (EN+MM)
    ("blog-starter-en",
     r"dispatch demo returns" + S + r"`?GET / 200`?" + S + r"and API JSON "
     r"today; the runnable server (?:arrives with the|ships in) v2\.15"
     r"(?:\.0)?(?: release)? containing" + S + T + r"http_serve" + T +
     r"(?: \(on master, not in v2\.14\)| \(dev server, sequential, no TLS\))?\.",
     "dispatch demo returns `GET / 200` and API JSON today; the runnable "
     "server ships in Zepa v2.15.0 (`http_serve`, dev server, sequential, "
     "no TLS)."),
    ("blog-starter-mm",
     r"အခုက dispatch demo \(`GET / 200` \+ API JSON\)၊ runnable server က "
     r"`http_serve` ပါတဲ့ v2\.15\s+release နဲ့မှ လာမယ် \(master မှာရှိ၊ "
     r"v2\.14 ထဲ မပါ\)။",
     "အခုက dispatch demo (`GET / 200` + API JSON)၊ runnable server က "
     "Zepa v2.15.0 ထဲ ပါလာပြီ (`http_serve`, dev server, sequential, "
     "TLS မပါ)။"),
    # install snippet comments / scaffold pins
    ("add-web-comment-en",
     r"zepa add web(\s+)# registry web 0\.2\.0 \(live\)",
     r"zepa add web\g<1># registry web 0.3.0 (live, needs Zepa >= 2.15)"),
    ("scaffold-pin", r"(web\s*=\s*[\"'])0\.2\.0([\"'])", r"\g<1>0.3.0\g<2>"),
    ("scaffold-pin-bare", r"(?m)^(\s*web\s*=\s*)0\.2\.0\s*$", r"\g<1>0.3.0"),
    # roadmap paragraph, web landing (EN stale + EN self-contradicting)
    ("roadmap-en",
     r"Roadmap: 0\.1\.0 MVP SQLite \+ blog end-to-end;[\s\S]*?"
     r"registry signing, Inertia adapter verification, SSR\.",
     "Roadmap: 0.1.0 MVP SQLite + blog end-to-end; 0.2 auto API + admin; "
     "0.3.0 argon2id + Inertia completion (registry `web` 0.3.0 live, "
     "`auth` 0.2.0, both need Zepa >=2.15.0). Shipped: `http_serve` in "
     "Zepa v2.15.0 (dev server, sequential, no TLS) and argon2id in web "
     "0.3.0 / auth 0.2.0 (legacy iterated-SHA-256 hashes upgrade on "
     "login; ship gate blocks weak hashing). Pending today: "
     "Postgres/MySQL/MongoDB/Redis drivers, registry signing, Inertia "
     "adapter verification, SSR."),
    ("roadmap-mm",
     r"Roadmap: 0\.1\.0 MVP SQLite \+ blog end-to-end;[\s\S]*?"
     r"registry signing၊ Inertia adapter verification၊ SSR။",
     "Roadmap: 0.1.0 MVP SQLite + blog end-to-end; 0.2 auto API + admin; "
     "0.3.0 argon2id + Inertia completion (registry `web` 0.3.0 live, "
     "`auth` 0.2.0, နှစ်ခုလုံး Zepa >=2.15.0 လို)။ ပါလာပြီ: `http_serve` "
     "Zepa v2.15.0 ထဲ (dev server, sequential, TLS မပါ) နဲ့ argon2id web "
     "0.3.0 / auth 0.2.0 ထဲ (legacy iterated-SHA-256 hash က login မှာ "
     "upgrade ဖြစ်; ship gate က weak hashing ကို block)။ အခု ကျန်သေး: "
     "Postgres/MySQL/MongoDB/Redis driver၊ registry signing၊ Inertia "
     "adapter verification၊ SSR။"),
    # web status page: phase table + pending list + freeze rule (EN+MM
    # share the table/pending wording apart from the notes below)
    ("phase-020-live", r"\*\*0\.2\.0 \(live\)\*\*", "**0.2.0**"),
    ("phase-020-live-html", r"<strong>0\.2\.0 \(live\)</strong>",
     "<strong>0.2.0</strong>"),
    ("phase-03-en",
     r"(\*\*0\.3\*\*|<strong>0\.3</strong>)(\s*\||</td>\s*<td>)\s*Postgres "
     r"driver \(after tcp\), admin filter/order/pagination, "
     r"migration rename/review, legacy " + T + r"\{\{key\}\}" + T
     + r" removal",
     r"**0.3.0 (live)**\g<2> argon2id + Inertia completion (needs Zepa "
     r">=2.15.0); still pending: Postgres driver (after tcp), admin "
     r"filter/order/pagination, migration rename/review, legacy "
     r"`{{key}}` removal"),
    ("phase-03-mm",
     r"(\*\*0\.3\*\*|<strong>0\.3</strong>)(\s*\||</td>\s*<td>)\s*Postgres "
     r"driver \(tcp နောက်\)၊ admin filter/order/pagination၊ migration "
     r"rename/review၊ legacy " + T + r"\{\{key\}\}" + T + r" ဖျက်",
     r"**0.3.0 (live)**\g<2> argon2id + Inertia completion (Zepa "
     r">=2.15.0 လို); ကျန်သေး: Postgres driver (tcp နောက်), admin "
     r"filter/order/pagination, migration rename/review, legacy "
     r"`{{key}}` ဖျက်"),
    ("pending-http-en",
     T + r"http_serve" + T + r" builtin — on master for v2\.15, not in "
     r"v2\.14; dispatch \+ static-decision core is test-passed, runnable "
     r"server is not here yet",
     "`http_serve` builtin — shipped in Zepa v2.15.0 (dev server, "
     "sequential, no TLS); production hardening/TLS still pending"),
    ("pending-http-mm",
     T + r"http_serve" + T + r" builtin — master မှာ v2\.15 အတွက်၊ "
     r"v2\.14 မှာ မပါ; dispatch \+ static-decision core test-pass၊ "
     r"runnable server မရောက်သေး",
     "`http_serve` builtin — Zepa v2.15.0 ထဲ ပါလာပြီ (dev server, "
     "sequential, TLS မပါ); production hardening/TLS ကျန်သေး"),
    ("pending-argon-en",
     r"argon2id/bcrypt builtin — ship gate blocks SHA-256 until then",
     "argon2id — shipped in web 0.3.0 / auth 0.2.0 (legacy "
     "iterated-SHA-256 hashes upgrade on login; ship gate blocks weak "
     "hashing)"),
    ("pending-argon-mm",
     r"argon2id/bcrypt builtin — အဲဒီအထိ ship gate က SHA-256 ကို ပိတ်ထား",
     "argon2id — web 0.3.0 / auth 0.2.0 ထဲ ပါလာပြီ (legacy "
     "iterated-SHA-256 hash က login မှာ upgrade ဖြစ်; ship gate က weak "
     "hashing ကို block)"),
    ("pending-registry",
     r"Registry " + T + r"web" + T + r" 0\.2\.0 live \(registry 79\); "
     r"index signing \(checksum-only today\)",
     "Registry `web` 0.3.0 / `auth` 0.2.0 live (registry 79, need Zepa "
     ">=2.15.0); index signing pending (checksum-only today)"),
    ("pending-registry-mm",
     r"Registry " + T + r"web" + T + r" 0\.2\.0 live \(registry 79\); "
     r"index signing \(အခု checksum-only\)",
     "Registry `web` 0.3.0 / `auth` 0.2.0 live (registry 79, Zepa "
     ">=2.15.0 လို); index signing ကျန်သေး (အခု checksum-only)"),
    ("freeze-en",
     r"No new surfaces until, in order: http_serve \+ static \+ "
     r"clean-machine curl test → argon2id → blog MVP end-to-end → "
     r"Inertia verification → then announce\.",
     "`http_serve` (Zepa v2.15.0) and argon2id (web 0.3.0) have "
     "shipped; no new surfaces until, in order: blog MVP end-to-end → "
     "Inertia adapter verification → then announce."),
    # related links / studio line
    ("skills-version", r"(zepa-skills[^\n]{0,90}\n?\s*)\(v0\.2\.0\)",
     r"\g<1>(v0.3.1)"),
    ("studio-mm",
     r"\(mirror entry 88 ခု, WASM v2\.14\.0 pin\)",
     "(registry entry 88 ခု (79 packages, `web` 0.3.0, `auth` 0.2.0), "
     "example 18 ခု, WASM v2.14.0 pin)"),
    ("studio-en-stale",
     r"\(88 mirror entries, WASM pinned v2\.14\.0\)",
     "(88 registry entries (79 packages, `web` 0.3.0, `auth` 0.2.0), "
     "18 examples, WASM pinned v2.14.0)"),
]

# Stale patterns that must be gone from scoped files after patching.
STALE = [
    ("v214-latest-en", r"v2\.14\.0[^\n]{0,40}\bLatest\b"),
    ("v214-latest-mm", r"v2\.14\.0 က Latest"),
    ("web-020-live", r"web" + T + r"\s*(?:\*\*)?0\.2\.0(?:\*\*)?\s*(?:live|\(live\))"),
    ("registry-web-020", r"registry web 0\.2\.0"),
    ("http-on-master", r"http_serve" + T + r"[^\n]{0,60}on master for v2\.15"),
    ("http-not-in-214", r"not in v2\.14\b"),
    ("argon-pending-en", r"argon2id is pending"),
    ("argon-pending-mm", r"argon2id ကျန်သေး \(အခု iterated"),
    ("install-214", r"(?:get the|install[^\n]{0,30}) v2\.14\.0 release"),
    ("skills-020", r"zepa-skills[^\n]{0,90}\n?\s*\(v0\.2\.0\)"),
]

STATUS_ANCHOR = re.compile(
    r"Honest status \(|Status \(honest,|အခြေအနေ အမှန် \(")
MYANMAR = re.compile(r"[\u1000-\u109f]")


def lang_of(text: str, path: Path) -> str:
    if MYANMAR.search(text):
        return "mm"
    name = path.as_posix()
    if "_MM" in name or "index-mm" in name or "/mm/" in name or "/my/" in name:
        return "mm"
    return "en"


def scoped_files(root: Path):
    out = []
    for pat in ("README.md", "README_MM.md", "index.html",
                "site/**/*.html", "site/assets/site.js",
                "docs/en/**/*.md", "docs/mm/**/*.md", "docs/SDKS_*.md",
                "tools/build_site.py"):
        out.extend(sorted(root.glob(pat)))
    seen, files = set(), []
    for f in out:
        if f in seen or "18-changelog" in f.name:
            continue
        seen.add(f)
        files.append(f)
    return files


def wants_seed(root: Path, path: Path) -> bool:
    rel = path.relative_to(root).as_posix()
    return rel in ("README.md", "README_MM.md", "site/index.html",
                   "site/index-mm.html", "site/web/index.html",
                   "site/web/index-mm.html", "tools/build_site.py")


def patch_text(text: str, path: Path, root: Path, counts: dict) -> str:
    # 1. status block(s): HTML <p>…</p> first (also covers build_site.py
    #    string templates), then Markdown paragraphs.
    def html_status(m):
        block = m.group(0)
        if not STATUS_ANCHOR.search(block):
            return block
        lang = lang_of(block, path)
        counts["status-block"] = counts.get("status-block", 0) + 1
        new = "<p>" + md_to_html(STATUS[lang]) + "</p>"
        if wants_seed(root, path) and SEED_MARKER not in text:
            new += "\n<p>" + md_to_html(SEED[lang]) + "</p>"
            counts["seed-insert"] = counts.get("seed-insert", 0) + 1
        return new

    text = re.sub(r"<p[^>]*>.*?</p>", html_status, text, flags=re.S)

    if path.suffix == ".md":
        paras = text.split("\n\n")
        for i, para in enumerate(paras):
            if STATUS_ANCHOR.search(para) and "Registry" in para:
                lang = lang_of(para, path)
                counts["status-block"] = counts.get("status-block", 0) + 1
                paras[i] = STATUS[lang]
                if wants_seed(root, path) and SEED_MARKER not in text:
                    paras.insert(i + 1, SEED[lang])
                    counts["seed-insert"] = counts.get("seed-insert", 0) + 1
                break
        text = "\n\n".join(paras)

    # 2. home pages without a status paragraph: seed after registry line.
    if (wants_seed(root, path) and SEED_MARKER not in text
            and path.suffix == ".html"):
        m = re.search(r"<p[^>]*>[^<]*Registry 79 packages.*?</p>",
                      text, flags=re.S)
        if m:
            lang = lang_of(m.group(0), path)
            text = (text[:m.end()] + "\n<p>" + md_to_html(SEED[lang])
                    + "</p>" + text[m.end():])
            counts["seed-insert"] = counts.get("seed-insert", 0) + 1

    # 3. phrase rules.
    for name, pat, repl in RULES:
        text, n = re.subn(pat, repl, text)
        if n:
            counts[name] = counts.get(name, 0) + n
    if path.suffix == ".html":
        # phase-table rule emits Markdown bold; render it in HTML files
        text = text.replace("**0.3.0 (live)**",
                            "<strong>0.3.0 (live)</strong>")
    return text


def stale_hits(text: str, path: Path, root: Path):
    hits = []
    for name, pat in STALE:
        for m in re.finditer(pat, text):
            line = text.count("\n", 0, m.start()) + 1
            hits.append(f"{path.relative_to(root)}:{line} [{name}] "
                        f"{m.group(0)[:90]!r}")
    # install pages must not point at the old release at all
    if "install" in path.name and "2.14.0" in text:
        for m in re.finditer(r"2\.14\.0", text):
            line = text.count("\n", 0, m.start()) + 1
            hits.append(f"{path.relative_to(root)}:{line} "
                        f"[install-still-2.14.0]")
    return hits


def run(root: Path, write: bool, label: str, check_only: bool = False) -> int:
    if not root.is_dir():
        print(f"ERROR: {label} path not a directory: {root}", file=sys.stderr)
        return 1
    files = scoped_files(root)
    if not files:
        print(f"ERROR: no scoped docs files under {root}", file=sys.stderr)
        return 1
    changed, counts, remaining = [], {}, []
    for f in files:
        old = f.read_text(encoding="utf-8")
        new = patch_text(old, f, root, counts)
        if new != old:
            changed.append(str(f.relative_to(root)))
            if write:
                f.write_text(new, encoding="utf-8")
        # --check judges the tree as it stands; patch/dry-run judge the
        # result after patching.
        remaining.extend(stale_hits(old if check_only else new, f, root))
    mode = "patched" if write else "would patch"
    print(f"== {label}: {root}")
    print(f"   scoped files: {len(files)}; {mode}: {len(changed)}")
    for c in changed:
        print(f"   - {c}")
    if counts:
        print("   rule hits: " + ", ".join(
            f"{k}×{v}" for k, v in sorted(counts.items())))
    if remaining:
        print(f"   STALE REMAINING ({len(remaining)}):")
        for h in remaining:
            print(f"   ! {h}")
        return 2
    print("   stale check: clean")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--zepa-docs", type=Path)
    ap.add_argument("--zepa-web-docs", type=Path)
    ap.add_argument("--check", action="store_true",
                    help="report stale patterns only, write nothing")
    ap.add_argument("--dry-run", action="store_true",
                    help="report what would change, write nothing")
    args = ap.parse_args()
    if not args.zepa_docs and not args.zepa_web_docs:
        ap.error("pass --zepa-docs and/or --zepa-web-docs")
    write = not (args.check or args.dry_run)
    rc = 0
    if args.zepa_docs:
        rc = max(rc, run(args.zepa_docs, write, "Zepa-Docs", args.check))
    if args.zepa_web_docs:
        rc = max(rc, run(args.zepa_web_docs, write, "zepa-web-docs",
                         args.check))
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
