# S_Guard — Store Listing Kit

Use this content when filling out the Chrome Web Store, Edge Add-ons, and
Firefox AMO submission forms.

---

## Short description (≤132 chars, Chrome limit)

Block ads and trackers instantly. No data collection, no remote code —
everything runs locally on your device.

## Detailed description

S_Guard is a lightweight ad and tracker blocker built around one principle:
your browsing data stays on your device.

- Blocks ads and known tracking domains automatically.
- No sign-up, no accounts, no analytics, no remote servers.
- Per-site "allow ads on this site" toggle for sites you want to support.
- Simple popup shows how many requests were blocked on the current page.
- Fully open permission model — see the privacy policy for exactly what
  each permission is used for.

S_Guard uses a curated, locally-bundled blocklist rather than downloading
filter lists at runtime, so there's nothing to trust but the code itself.

## Category
Productivity / Privacy & Security

## Screenshots to prepare (all stores require at least 1, most want 3-5)
1. Popup open on a normal webpage showing the blocked-count and toggles.
2. Options page showing the allowlist manager.
3. Before/after of a page with ads vs. S_Guard blocking them (use a page you
   have rights to screenshot, or a mock/test page — don't screenshot a real
   publisher's site loaded with visible third-party ad creative, since that
   creative isn't yours to redistribute in your own promotional images).

## Icon / promo assets required
- Chrome: 128x128 icon (have it), optional 440x280 small promo tile,
  1280x800 or 640x400 screenshots.
- Edge: logo + small promo tile (same sizing as Chrome generally accepted).
- Firefox: 128x128 icon (have it); screenshots optional but recommended.

---

## Permission justification (paste into each store's "why do you need this
## permission" field — reviewers for ad blockers check this closely)

**declarativeNetRequest / declarativeNetRequestFeedback (Chrome/Edge)**
Required to block network requests matching the bundled ad/tracker domain
list. This is Chrome's designated API for content-blocking extensions and
does not expose request content to the extension's own code.

**webRequest / webRequestBlocking (Firefox)**
Required because Firefox's declarativeNetRequest support does not yet cover
all blocking scenarios reliably; webRequest is the standard, Mozilla-
documented API for content-blocking extensions on Firefox.

**storage**
Used only to save the user's allowlist and on/off preference locally on
the device. No data is transmitted anywhere.

**activeTab (Chrome/Edge)**
Used only when the user opens the extension popup, to read the current
tab's domain so it can be displayed and optionally allowlisted. Not used
for any background tracking.

**Host permission `<all_urls>` (Firefox only)**
Required for webRequest to observe and block requests on any site the user
visits — this is the same scope requested by other established content
blockers on Firefox, since ad/tracker domains can appear on any site.

---

## Before you submit — checklist

- [ ] Replace the placeholder Firefox `browser_specific_settings.gecko.id`
      in `firefox/manifest.json` with a real, unique ID you control
      (e.g. `s-guard@yourdomain.com`).
- [ ] Host `PRIVACY_POLICY.md` somewhere public (GitHub Pages, a simple
      webpage, a Gist) and add that URL to each store listing form.
- [ ] Fill in a real support/contact email in the privacy policy and each
      store's support field.
- [ ] Bump `version` in both manifest.json files for every future update
      (stores reject re-uploads with an unchanged version number).
- [ ] Consider swapping the placeholder generated icon for real artwork.
- [ ] Test "Load unpacked" (Chrome/Edge) and "Load Temporary Add-on"
      (Firefox) one more time on a clean profile before submitting.
