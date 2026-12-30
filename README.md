<p align="center">
  <a href="https://45b.io"><picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/images/45b-logo-on-dark.svg">
    <img src=".github/images/45b-logo-on-light.svg" alt="45B - Cardano Enablement" width="300">
  </picture></a>
</p>

<h1 align="center">Cardano Design Centre knowledgebase</h1>

<p align="center">
  Articles and resources about design, UI/UX and product thinking on Cardano.<br>
  <a href="https://design.45b.io/pages/"><b>Read it</b></a> · <a href="https://design.45b.io">Design Centre</a> · <a href="https://design.45b.io/calls">Calls</a> · <a href="https://design.45b.io/interventions">Interventions</a> · <a href="https://links.45b.io">Connect with 45B</a>
</p>

<p align="center">
  <a href="https://projectcatalyst.io/funds/13/cardano-open-ecosystem/45b-cardano-design-center-to-supporting-projects"><img src=".github/images/project-catalyst.png" alt="Project Catalyst" width="36"></a><br>
  <sub>Funded by <a href="https://projectcatalyst.io/funds/13/cardano-open-ecosystem/45b-cardano-design-center-to-supporting-projects">Project Catalyst</a>, Fund 13, project #1300014</sub>
</p>

## Come and explore the Design Centre

This knowledgebase is one part of the [Cardano Design Centre](https://design.45b.io), run by 45B - Cardano Enablement. The rest is open to you too:

- **[Calls](https://design.45b.io/calls):** open conversations about design and products on Cardano. Watch or listen to the past ones, and [join the next](https://meet.45b.io/calendar/design).
- **[Interventions](https://design.45b.io/interventions):** our hands-on design work with a number of Cardano apps, from research and identity to UI/UX and user testing.

**You can help make these apps better.** If you use apps, you already know enough: no design or technical experience needed. Open the [interventions page](https://design.45b.io/interventions), sign in, and tell us what you think of the products there. Please come and give it a try!

We want this to be a long-standing exercise in collaboration across the ecosystem, well beyond the funded project. Builders, designers and everyday users are all welcome: **[connect with 45B](https://links.45b.io)**.

## The initial articles, by Catalyst milestone

The articles are plain markdown, rendered in the browser by [Docsify](https://docsify.js.org/).

| Milestone | New article | Also delivered | What changed |
|---|---|---|---|
| 3 | [Beyond UCD](pages/beyond-ucd.md) | [UCD and Usability](pages/ucd-and-usability.md): two explainer videos. [Basic concepts](pages/basic-concepts.md), written in full. The media kit in [Resources](pages/resources.md) | [ms2...ms3](../../compare/ms2...ms3) |
| 4 | [Products vs Apps](pages/products-vs-apps.md) | Beyond UCD gets its video tour | [ms3...ms4](../../compare/ms3...ms4) |
| 5 | [Products that last](pages/products-that-last.md) | Three explainers inside the article | [ms4...ms5](../../compare/ms4...ms5) |

The tags `ms2` to `ms5` mark the knowledgebase at each milestone. `ms2` is the content reported for Milestone 2, after its move from the earlier Docusaurus site to this format.

## Contributing

Corrections, better sources, missing topics and translations are all welcome.

- **Something small:** edit the page on GitHub and open a pull request.
- **Something bigger,** such as a new article or section: open an issue first, so we can agree on where it fits.

We review every change, and accepted ones reach the site the next time we publish it. You can also bring your idea to one of our [calls](https://meet.45b.io/calendar/design).

## Run it yourself

```
git clone https://github.com/45B-Cardano/design-centre-kb.git
cd design-centre-kb
npx docsify-cli serve .
```

Then open <http://localhost:3000>. There is nothing to build: edit a page and reload. The images, videos and audio come with the clone.

To host it on your own site, upload the folder to any web server. Pages, videos and fonts are served from your copy. Docsify itself loads from a public CDN, and the media kit's pages from design.45b.io. Python's `http.server` works too, but jumping to a chapter in a video may not.

## How it is organised

- `pages/<page>.md`: one file per page. `pages/README.md` is the home page and `pages/_sidebar.md` the navigation. `pages/img/` holds the images.
- `explainers/`: the videos and audio the articles play.
- `videos/`: the [code and scripts that make them](videos/README.md).
- `index.html` and `assets/`: the page shell, the renderer (quizzes, diagrams, video chapters), styles and fonts.
- Quizzes and diagrams are fenced JSON blocks, ` ```quiz ` and ` ```diagram `. Callouts are Docsify's `?>` and `!>`, not GitHub's `> [!WARNING]`.
- Translations are a folder per language with the same file names: `pages/pt/`, `es/`, `fr/`, `tr/`, `ru/`, `hi/`, `ja-jp/`, `zh-tw/` and `sw/`, each with every page. The videos and their audio are in English. **They were translated by machine and nobody has proofread them yet: we are looking for community members to help.** English is the source. In a translated heading, keep the `:id=…` at the end, so links to it work in every language. A new page that is not translated yet shows in English: list the pages a language does have in `PAGES` in `assets/kb-lang.js`, and the banner says so.

Reading the pages directly on GitHub works for the text, but videos, quizzes and diagrams only appear when the site is running.

## What is not here

The rest of design.45b.io (call recordings, sign-in, our work with supported projects) is run by 45B separately. Links to those parts open the live site.

`assets/` (except `local.js`), `explainers/` and most of `videos/` are copied here from the site's own code. Pull requests on them are welcome: we apply accepted changes on our side, and they come back here with the next copy.

## Licence

[Apache License 2.0](LICENSE), for the text, images and everything else in this repository. You may use, change and share it, commercially too, as long as you include the licence and the `NOTICE` file and say what you changed. Contributions come in under the same licence.

It does not cover the names and logos of 45B and Project Catalyst, the outside sources the articles quote and link to, or the fonts in `assets/fonts/`, which are under the SIL Open Font License (texts beside them).
