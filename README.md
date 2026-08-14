# S_Guard Ad Blocker

A lightweight, privacy-respecting ad/tracker blocker for Chrome, Edge, and Firefox.

## What's inside

```
s_guard/
├── domains.txt              # master blocklist (single source of truth)
├── build_rules.py           # regenerates rules for both browser targets
├── build_icons.py           # regenerates the icon set
├── chrome-edge/             # Manifest V3 build (Chrome + Edge)
│   ├── manifest.json
│   ├── background/background.js   # service worker
│   ├── rules/ads-rules.json       # declarativeNetRequest static ruleset
│   ├── popup/                     # toolbar popup UI
│   └── options/                   # settings page (allowlist manager)
└── firefox/                 # Manifest V2 build (Firefox)
    ├── manifest.json
    ├── background/background.js   # webRequest-based blocker
    ├── rules/ads-rules.json       # plain domain list
    ├── popup/
    └── options/
```

## Why two builds?

Chrome and Edge require Manifest V3 and block via the `declarativeNetRequest`
API (fast, no raw request-body access, sandboxed rule evaluation). Firefox's
MV3 `declarativeNetRequest` support is still incomplete across shipped
versions, so the Firefox build uses the mature, still-fully-supported
`webRequest` blocking API instead (the same approach used by established
Firefox ad blockers). Both builds share the same underlying domain list.

## Loading for local testing

**Chrome / Edge**
1. Go to `chrome://extensions` (or `edge://extensions`).
2. Enable "Developer mode".
3. Click "Load unpacked" and select the `chrome-edge/` folder.

**Firefox**
1. Go to `about:debugging#/runtime/this-firefox`.
2. Click "Load Temporary Add-on…".
3. Select `firefox/manifest.json`.
   (Temporary add-ons are removed when Firefox restarts — for a permanent
   install, see "Publishing" below.)

## Updating the blocklist

Edit `domains.txt`, then run:

```
python3 build_rules.py
```

This regenerates both `chrome-edge/rules/ads-rules.json` and
`firefox/rules/ads-rules.json` from the same source list, so the two builds
never drift apart. No network access is used or required by this script.

## Security design choices

- **No remote code execution.** Every script is a static local file bundled
  in the package. Nothing is fetched from the network at runtime, and there
  is no `eval`, `new Function`, or remote `<script src>`.
- **Strict CSP** on all extension pages (`script-src 'self'`, no
  `unsafe-inline`, no `unsafe-eval`).
- **Minimal permissions.** The Chrome/Edge build does not request
  `<all_urls>` host access — `declarativeNetRequest` blocking works without
  it, and the popup only reads the active tab via `activeTab`. The Firefox
  build does need `<all_urls>` + `webRequest`/`webRequestBlocking`, because
  that's the only API Firefox offers for this kind of blocking — this is the
  same permission footprint used by mainstream Firefox ad blockers.
- **Input validation everywhere user input is accepted.** The allowlist
  hostname field is validated with a strict hostname regex before it's
  stored or used to build a rule, rejecting protocols, paths, wildcards, or
  stray characters.
- **No `innerHTML` with dynamic data.** All UI code writes user- or
  storage-derived strings via `textContent`, which cannot execute injected
  markup/scripts.
- **Local storage only.** The allowlist is stored in `storage.local` and is
  never transmitted anywhere; there is no analytics or telemetry code.
- **Least-trust dynamic rules (Chrome/Edge).** Per-site allowlisting uses
  *session* (in-memory) `declarativeNetRequest` rules, not persistent ones,
  so they're rebuilt from validated storage on every browser start rather
  than trusted blindly.

## Before publishing to a store

- **Firefox (AMO):** replace the placeholder `browser_specific_settings.gecko.id`
  in `firefox/manifest.json` with your own unique extension ID
  (e.g. `your-name@yourdomain.com`), then `zip` the contents of `firefox/`
  (not the folder itself) for submission at https://addons.mozilla.org/developers/.
- **Chrome Web Store / Edge Add-ons:** zip the contents of `chrome-edge/`
  and submit via the Chrome Web Store Developer Dashboard / Microsoft
  Partner Center. Both require a small one-time developer registration fee
  (Chrome) or free registration (Edge).
- **Icons:** the bundled icons are simple generated placeholders — swap in
  your own artwork before a public release if you want a distinct brand
  look.
- **Blocklist scope:** `domains.txt` is a curated starter list (~75 known
  ad/tracking domains), not a full EasyList replacement. For broader
  coverage, consider periodically reviewing and extending it — just avoid
  pulling in filter lists at runtime from remote URLs, which would
  reintroduce the "remote code/data source" risk this build intentionally
  avoids.
