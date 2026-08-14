# S_Guard Privacy Policy

**Last updated:** August 2026

S_Guard is an ad and tracker blocking browser extension. This policy explains
what data S_Guard does and does not collect.

## Data collection

S_Guard does not collect, store, or transmit any personal data, browsing
history, or usage analytics. There is no remote server that S_Guard
communicates with. All blocking decisions are made entirely on your device
using a bundled, static list of known ad and tracker domains.

## Data stored locally

S_Guard stores the following information locally in your browser, using the
browser's built-in extension storage. This data never leaves your device and
is not accessible to the developer or any third party:

- **Allowlist** — the list of sites you've chosen to exclude from blocking.
- **On/off preference** — whether S_Guard is currently enabled.

This data is deleted automatically if you uninstall the extension.

## Permissions

S_Guard requests the minimum permissions required to block ad/tracker
requests:

- **declarativeNetRequest** (Chrome/Edge) — lets the browser itself block
  matching requests using a bundled static rule list. S_Guard's code never
  sees the content of your requests.
- **webRequest / webRequestBlocking** (Firefox) — required because Firefox
  does not yet offer a mature declarativeNetRequest blocking API; this is
  the same permission used by other Firefox content blockers.
- **storage** — to save your allowlist and on/off preference locally.
- **activeTab** (Chrome/Edge only) — lets the popup show the current tab's
  domain so you can allowlist it; only active when you open the popup.

## Third parties

S_Guard does not include any analytics, advertising, or tracking SDKs. No
data is sold or shared, because none is collected.

## Changes to this policy

If this policy changes, the "Last updated" date above will be revised and
the new policy will be published at the same URL.

## Contact

[Add your contact email or support URL here before publishing.]
