# Project Hub — Handoff and Ownership Transfer

## What's in this package

| File | What it is |
|---|---|
| `index.html` | The full website: home page, AI project guide, community, materials shop, and project planner. One self-contained file (styles, scripts and images are inside it). |
| `pii_scan.py` | The script used to scan the code for personal info. Re-run it after any edit: `python3 pii_scan.py index.html` (needs Python 3 and Pillow). |
| `HANDOFF.md` | This document. |

## Personal-info scan (run 2026-12-07)

Result: **0 items flagged.** The scan checked for:
- emails, phone numbers, street addresses, SSN-like and card-like numbers
- API keys, tokens and passwords
- IP addresses and local file paths
- the developer's name or device name, and author/creator meta tags
- hidden metadata (EXIF, GPS) in the two embedded photos. Both are clean.

Sample community posts use made-up usernames (e.g. `maya.designs`, `circuit.fox`). No real people are named. The page also blocks students from posting emails, phone numbers, addresses, school names or social handles in the community.

## How to transfer ownership

The client owns the site once these files and the accounts below are in their name. Recommended order:

1. **Give the client the files.** Send this zip. Whoever holds the files controls the site.
2. **Put the code in the client's GitHub (recommended).** Either:
   - the client creates a repository and invites you; you upload the files, then they remove you as a collaborator; or
   - you create the repository, then go to **Settings → General → Danger Zone → Transfer ownership** and enter the client's GitHub username. They accept the transfer by email.
3. **Host it on the client's account.** Any static host works because it's one HTML file:
   - **Netlify:** drag the folder onto app.netlify.com/drop while signed in as the client.
   - **GitHub Pages:** repository **Settings → Pages → Deploy from branch → main**.
   - **Vercel:** import the GitHub repository.
4. **Domain.** Register the domain in the client's name and point it at their host.
5. **Accounts in the client's name, not yours:** the hosting account, domain registrar, Amazon Associates account, and any AI provider account.
6. **Written assignment.** Send a short signed statement transferring the rights. For example: *"I assign to [Client] all rights, title and interest in the Project Hub website code and design delivered on [date], and I keep no license to it except to show it in my portfolio."* Have both parties sign and date it. This is a template, not legal advice. For anything with money attached, a lawyer should review it.
7. **The Claude preview link** stays in the developer's Claude account and can't be transferred. Share it with the client as a view-only preview, and treat the hosted copy as the real site.

## Settings the client changes (top of the script in `index.html`)

```js
const CONFIG = {
  amazonTag: "",   // Amazon Associates tracking id, e.g. "projecthub-20"
  aiEndpoint: "",  // the client's own server route that calls an AI model, e.g. "/api/ask"
};
```

- **Amazon links:** apply to Amazon Associates under the client's name and paste the tracking id. The required "As an Amazon Associate…" disclosure appears automatically once it's set.
- **Live AI:** right now the guide runs on built-in rules (free, works offline). To use a real model, the client puts a small server route that holds the API key and calls the model, then sets `aiEndpoint`. The route receives `{ "message": "..." }` and returns `{ "reply": "..." }`. **Never put an API key in `index.html`.** Anyone can read it.

## Before launching to real students

The demo saves community posts and projects in each visitor's own browser only. A public launch needs:

- **A backend and database** for accounts, posts and replies (e.g. Supabase or Firebase), so posts are shared between students.
- **Moderation:** a review queue for reported posts, and server-side filtering for personal info and bad language. The in-page check helps but is easy to bypass.
- **Under-13 users (US):** COPPA requires verifiable parental consent before collecting personal info from children under 13. Many platforms limit the community to 13+ or add a parent-consent step.
- **AI provider terms:** check the minimum user age in the chosen AI provider's terms. Many require 13+ or 18+ with supervision.
- **A privacy policy and terms of use** written for a student audience.
