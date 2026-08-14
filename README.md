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




