# 🛡️ S_Guard — Ad & Tracker Blocker

**S_Guard** is a lightweight, privacy-respecting ad and tracker blocker for
**Chrome, Edge, and Firefox**. It blocks ads and known tracking domains
entirely on your own device — no accounts, no analytics, no remote servers,
and no data ever leaves your browser.

> Built for people who want ads gone without handing over their browsing
> data to do it.

---

## ✨ Features

- 🚫 **Blocks ads and trackers** using a curated, locally-bundled blocklist
  (~20,000 domains: hand-picked core entries plus a merged community list)
- 🔒 **Zero data collection** — no analytics, no telemetry, nothing sent
  anywhere, ever
- ⚡ **Runs entirely locally** — no filter lists downloaded at runtime, so
  there's nothing external to trust
- 🎚️ **Per-site allowlist** — easily turn blocking off for sites you want
  to support
- 📊 **Live blocked-request counter** in the toolbar popup
- 🌐 **Cross-browser** — native builds for both Manifest V3 (Chrome/Edge)
  and Firefox

---

## 📦 Install

S_Guard isn't on the extension stores yet — for now you can load it
manually (this takes about a minute):

### Chrome / Edge
1. Download this repo (or clone it — see [Contributing](#-contributing)).
2. Go to `chrome://extensions` (or `edge://extensions`).
3. Turn on **Developer mode** (top-right toggle).
4. Click **Load unpacked** and select the `chrome-edge/` folder.

### Firefox
1. Download this repo.
2. Go to `about:debugging#/runtime/this-firefox`.
3. Click **Load Temporary Add-on…** and select `firefox/manifest.json`.

*(Firefox temporary add-ons are removed when the browser restarts — that's
a Firefox limitation for unsigned local installs, not a bug.)*

---

## 🧠 How it works

S_Guard ships two builds because Chrome/Edge and Firefox each expect a
different blocking approach:

| | Chrome / Edge | Firefox |
|---|---|---|
| Manifest version | V3 | V2 |
| Blocking API | `declarativeNetRequest` | `webRequest` |
| Why | Required by Chrome/Edge; rules are matched by the browser itself, not by extension code | Firefox's `declarativeNetRequest` support is still incomplete; `webRequest` is the mature, well-supported option |

Both builds read from the same underlying list — [`domains.txt`](domains.txt)
— so they never drift out of sync. Run `python3 build_rules.py` after
editing that file to regenerate both builds' rules in one go.

---

## 🔐 Privacy & security

This is the core design constraint, not an afterthought:

- No `eval`, no dynamically injected scripts, no remote code execution
- Strict Content Security Policy on every extension page
- No `innerHTML` with dynamic data anywhere (prevents injection via any
  user-entered value)
- All user input (the allowlist field) is validated against a strict
  hostname pattern before it's stored or used
- Chrome/Edge build requests no broad host permissions — blocking works
  without them
- Full privacy policy: [`PRIVACY_POLICY.md`](PRIVACY_POLICY.md) /
  [live version](docs/privacy-policy.html)

If you find a security issue, please open an issue describing it — this
project has no bug bounty, but reports are genuinely welcome.

---

---

## 🛠️ Contributing

Contributions are welcome, especially additions to the blocklist.

1. Fork the repo and clone it locally.
2. Add domains to `domains.txt` (one per line, keep it alphabetized-ish and
   commented if the source isn't obvious).
3. Run `python3 build_rules.py` to regenerate the rule files — **don't
   hand-edit** `chrome-edge/rules/ads-rules.json` or
   `firefox/rules/ads-rules.json` directly, they're generated files.
4. Load the extension locally (see [Install](#-install)) and confirm it
   still works.
5. Open a pull request describing what changed and why.


---

## ⚠️ Limitations

- `domains.txt` currently ships ~20,000 domains (a hand-picked core list
  plus a merged, deduplicated slice of the community-maintained
  [StevenBlack/hosts](https://github.com/StevenBlack/hosts) project, MIT
  licensed). It's broad but still not a full EasyList-scale blocklist, and
  the community section is capped well below Chrome's 30,000
  guaranteed-static-rule limit so the ruleset always loads reliably.
- No filter-list auto-updates by design — updating means pulling the
  latest code, to avoid trusting a remote data source at runtime.
- Firefox temporary installs don't persist across restarts until the
  extension is signed and published, or you package it yourself.

---

## 📄 License

[MIT](LICENSE) — free to use, modify, and distribute.

---

## 🙏 Acknowledgments

Domain list assembled from widely known public ad/tracker infrastructure
providers. Not affiliated with or endorsed by any browser vendor.

