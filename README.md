# Cardano Design Centre knowledgebase

Articles and resources about design, UI/UX and product thinking on Cardano, by 45B - Cardano Enablement. Read it at **https://design.45b.io/pages/**.

It is plain markdown, rendered in the browser by [Docsify](https://docsify.js.org/). The Design Centre is funded by [Project Catalyst](https://projectcatalyst.io/funds/13/cardano-open-ecosystem/45b-cardano-design-center-to-supporting-projects) (Fund 13, project #1300014).

## The articles, by Catalyst milestone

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

## How it is organised

- `pages/<page>.md`: one file per page. `pages/README.md` is the home page and `pages/_sidebar.md` the navigation.
- `pages/img/`: images, linked relatively.
- Quizzes and diagrams are fenced JSON blocks, ` ```quiz ` and ` ```diagram `. Callouts are Docsify's `?>` and `!>`, not GitHub's `> [!WARNING]`.
- English only for now. A translation would be a folder per language (`pages/pt/`, …) with the same file names.

## What is not here

This repository holds the text and its images. The site around it (page shell, renderer, call recordings, video and audio files) and our work with supported projects are run by 45B separately. Links starting with `/`, such as `/calls` or `/explainers/…`, belong to design.45b.io and do not work on GitHub.

## Licence

[Apache License 2.0](LICENSE), for the text, images and everything else in this repository. You may use, change and share it, commercially too, as long as you include the licence and the `NOTICE` file and say what you changed. Contributions come in under the same licence.

It does not cover 45B's name and logos, or the outside sources the articles quote and link to.
