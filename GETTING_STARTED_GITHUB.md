# Getting S_Guard onto GitHub — a beginner's walkthrough

This assumes you've never used Git or GitHub. Two quick definitions first:

- **Git** — a tool on your computer that tracks changes to your files.
- **GitHub** — a website that stores a copy of your Git project online, so
  you (or anyone) can access it, and so store submissions can link to it.

You have two options below. **Option A (GitHub Desktop)** is easier if
you're new to this — it's a graphical app, no typed commands. **Option B**
is the terminal version, useful once you're comfortable.

---

## Step 1 — Create a GitHub account

1. Go to https://github.com/join
2. Pick a username, email, and password. Verify your email.

## Step 2 — Create the repository on GitHub

1. Once logged in, click the **+** icon top-right → **New repository**.
2. Repository name: `s-guard` (or whatever you'd like).
3. Set it to **Public** (needs to be public for the store links and GitHub
   Pages to work).
4. **Do not** check "Add a README" — you already have one locally, and
   this avoids a merge conflict in the very next step.
5. Click **Create repository**. GitHub will show you a page with setup
   instructions — keep that tab open, you'll copy the repo URL from it in
   Step 3 or 4.

---

## Option A — GitHub Desktop (recommended for beginners)

1. Download and install GitHub Desktop: https://desktop.github.com
2. Open it and sign in with the GitHub account from Step 1.
3. Click **File → Add Local Repository**, and point it at your `s_guard`
   project folder on your computer (the one containing `chrome-edge/`,
   `firefox/`, `README.md`, etc.).
4. If it says "This directory does not appear to be a Git repository,"
   click **create a repository** — it will turn the folder into one.
5. You'll see a list of all your files under "Changes." Type a short
   summary like `Initial commit` in the box at the bottom left, then click
   **Commit to main**.
6. Click **Publish repository** in the top bar. Uncheck "Keep this code
   private" if you want it public (recommended, matches Step 2 above).
   Click **Publish**.

That's it — your files are now on GitHub. Any time you make changes later:
open GitHub Desktop, you'll see the changed files, write a short commit
message describing what changed, click **Commit to main**, then click
**Push origin** (top bar) to send the changes to GitHub.

---

## Option B — Command line (Terminal / Command Prompt)

1. Install Git if you don't have it: https://git-scm.com/downloads
2. Open a terminal, navigate to your project folder:
   ```
   cd path/to/s_guard
   ```
3. Turn it into a Git repository and make your first commit:
   ```
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   ```
4. Connect it to the GitHub repo you created in Step 2 (replace
   `YOUR-USERNAME` with your actual GitHub username):
   ```
   git remote add origin https://github.com/YOUR-USERNAME/s-guard.git
   git push -u origin main
   ```
5. The first push may ask you to sign in — a browser window will open for
   you to authorize it. Approve it and the push will continue.

For future changes:
```
git add .
git commit -m "describe what you changed"
git push
```

---

## Step 3 — Turn on GitHub Pages (to host your privacy policy link)

The `docs/privacy-policy.html` file in this project is meant to become a
live webpage the app stores can link to.

1. On your repo's GitHub page, click **Settings** (top tab).
2. In the left sidebar, click **Pages**.
3. Under "Build and deployment" → **Source**, choose **Deploy from a
   branch**.
4. Under "Branch," choose **main** and folder **/docs**, then **Save**.
5. Wait 1–2 minutes, then refresh the page. GitHub will show you the live
   URL, something like:
   ```
   https://YOUR-USERNAME.github.io/s-guard/privacy-policy.html
   ```
6. Use that exact URL in the privacy policy field when submitting to the
   Chrome Web Store, Edge Add-ons, and Firefox AMO (see
   `STORE_LISTING_KIT.md`).

---

## Repo structure reference

```
s-guard/
├── .gitignore              # tells Git which files to ignore (zips, caches, etc.)
├── LICENSE                 # MIT license - lets others legally use/modify your code
├── README.md                # project overview, build/load instructions
├── PRIVACY_POLICY.md        # markdown copy of the privacy policy
├── STORE_LISTING_KIT.md     # copy-paste content for store submission forms
├── domains.txt               # the master ad/tracker blocklist
├── build_rules.py            # regenerates both browsers' rule files from domains.txt
├── build_icons.py            # regenerates the icon set
├── docs/
│   └── privacy-policy.html   # the live page GitHub Pages will serve
├── chrome-edge/               # Manifest V3 build for Chrome + Edge
└── firefox/                   # Manifest V2 build for Firefox
```

## A few habits worth building now

- **Commit often, in small chunks.** "Fix popup toggle bug" is a better
  commit message than one giant "updates" commit covering ten unrelated
  changes — it makes it much easier to find what broke something later.
- **Never commit secrets.** API keys, passwords, certificates — none of
  those belong in a public repo. This project doesn't have any, and the
  `.gitignore` already blocks common secret file patterns as a safety net.
- **Bump the version number** in both `manifest.json` files before every
  store re-submission, and it's worth tagging that same point in Git too
  (GitHub Desktop: History tab; command line: `git tag v1.0.1`), so you can
  always find exactly which code shipped as which store version.
