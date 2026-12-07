# Project Hub

**start anything, together.**

Project Hub is a website for students aged 11 to 25. It brings together:

- **AI project guide:** suggests ideas, a step-by-step plan and the materials to buy.
- **Community:** students share builds, ask questions and give feedback. Posts that contain personal info are blocked.
- **Recommended materials:** kits and supplies for each kind of project, linked to online retailers.
- **My projects:** a research → plan → create → share checklist for each project.

## Run it

It's one self-contained file. Open `index.html` in a browser, or host the folder on any static host (GitHub Pages, Netlify, Vercel).

## Settings

At the top of the script in `index.html`:

```js
const CONFIG = {
  amazonTag: "",   // Amazon Associates tracking id
  aiEndpoint: "",  // your own server route that calls an AI model
};
```

See [HANDOFF.md](HANDOFF.md) for ownership transfer, hosting, live AI setup and what's needed before launch.

## Personal-info check

Run `python3 pii_scan.py index.html` (needs Python 3 and Pillow) after any edit.
