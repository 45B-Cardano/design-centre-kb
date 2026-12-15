# Cardano Design Centre knowledgebase (design.45b.io/pages)

The knowledgebase of 45B - Cardano Enablement's Cardano Design Centre, served at **https://design.45b.io/pages/**: design and UI/UX on Cardano. Plain markdown, rendered in the browser by [Docsify](https://docsify.js.org/). It was first published as a Docusaurus site at design.45b.io and moved to this format in November 2026. The Design Centre was funded by Project Catalyst.

**This repository is meant to be open-sourced.** It holds only material that is public by design. The interventions in supported projects are not part of it: they are pages of the design.45b.io portal.

## What is in it

- `pages/` - the tree served at `/pages/`, exactly as it appears on the site: `README.md` (the home page), one `<page>.md` per page, `_sidebar.md` (the navigation: `- **Section**` lines and `- [Title](page.md)` links). English only for now; another language would be a folder per locale (`pt/`, …) with the same file names.
  - Exercises and diagrams are fenced JSON blocks, ` ```quiz ` and ` ```diagram `. Callouts are Docsify's `?>` / `!>`; never GitHub's `> [!WARNING]`.
  - Images the pages use go in `pages/img/` (none yet), linked relatively.
- `LICENSE` - see "Licence" below.

## How it is served

The page shell (`index.html`: masthead, Docsify configuration, `assets/kb-design.css`) and the renderer (`assets/kb.js`, `assets/kb.css`, from 45B's shared core) belong to the design.45b.io portal, not to this repository. The portal serves the shell and this repository's `pages/` under one URL, `/pages/`:

- **Locally** (the portal's Docker stack, `design-45b/`): nginx looks for a file in the portal's `public/pages/` first, then in this repository's `pages/` (mounted read-only).
- **On the web host**: the portal's deploy uploads `pages/` into the same `public/pages/` folder as the shell.

## Working on it

Edit the markdown, commit here.

## Licence

**Not chosen yet.** The recommendation is **CC BY-SA 4.0** for the content (share and adapt with credit, under the same terms), the usual licence for open educational material. `LICENSE` is a placeholder until then; until a licence is set, all rights are reserved by 45B - Cardano Enablement.
