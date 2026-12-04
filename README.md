<p align="center">
  <img src="docs/assets/banner-dark.png" alt="Fluent 2 for EmDash with a dark article preview and blue colour swatches" width="1200">
</p>

A publishing theme for EmDash, built on Astro and Microsoft’s Fluent 2 design language. Long-form articles have a dedicated reading column, documentation is grouped by section, and standalone pages can use default, wide or landing layouts. A shared set of CSS tokens controls colour, typography and spacing across the light and dark schemes.

<p align="center">
  <a href="https://emdashcms.com"><img alt="EmDash 1.7" src="https://img.shields.io/badge/EmDash-1.7-0F6CBD?style=for-the-badge"></a>
  <a href="https://astro.build"><img alt="Astro 7" src="https://img.shields.io/badge/Astro-7-663399?style=for-the-badge&amp;logo=astro&amp;logoColor=white"></a>
  <a href="https://www.typescriptlang.org"><img alt="TypeScript" src="https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&amp;logo=typescript&amp;logoColor=white"></a>
  <a href="https://nodejs.org"><img alt="Node.js 22.23.4 or later" src="https://img.shields.io/badge/Node.js-22.23.4%2B-287233?style=for-the-badge&amp;logo=nodedotjs&amp;logoColor=white"></a>
  <a href="LICENSE"><img alt="MIT licence" src="https://img.shields.io/badge/Licence-MIT-424242?style=for-the-badge"></a>
</p>

## Quick start

Install **Node.js 22.23.4 or later** and npm. Clone the repository or [download the source ZIP](https://github.com/cherryfops/emdash-fluent2/archive/refs/heads/main.zip) and run the npm commands from the extracted folder.

```sh
git clone https://github.com/cherryfops/emdash-fluent2.git
cd emdash-fluent2
npm ci
npm run dev
```

Open [the local EmDash admin](http://localhost:4321/_emdash/admin) using the port Astro prints. Give the site a title and register a passkey. Choose **Sample content** to install the example entries or **Empty site** to start with empty collections.

[View the sample homepage](docs/screenshots/demo-screenshot.png)

## Publish and customise

Manage posts, docs and pages in EmDash. The theme includes category and tag archives, full-text search, RSS and tables of contents.

Set brand overrides in [`src/styles/theme.css`](src/styles/theme.css). The [design notes](docs/DESIGN.md) cover the token map, typography and colour schemes.

The [Astro routes](src/pages/) control how entries render. For a fresh install, the [seed](seed/seed.json) defines the initial content model. Use the EmDash admin to change an existing site. If you edit the sample sources in [`tools/`](tools/), run `npm run seed` to regenerate the JSON.

## Deploy

The Node server uses SQLite and local media. From the project root, set your public HTTPS origin at build time and run the server behind a reverse proxy.

```sh
SITE_URL=https://example.com npm run build
HOST=127.0.0.1 PORT=4321 npm start
```

Keep `data.db` and `uploads/` on persistent storage and back them up together. For setup with sample content, keep `seed/media/` available at the path used during the build. When the site is ready for indexing, select **Go live** under **Settings → General → Site Status**.

[Node deployment guide](https://docs.emdashcms.com/deployment/nodejs/) · [Adapting for Cloudflare Workers](https://docs.emdashcms.com/deployment/cloudflare/) · [EmDash themes](https://docs.emdashcms.com/themes/overview/)

## Licence

[MIT](LICENSE). See the [third-party notices](THIRD-PARTY-NOTICES.md) for Fluent UI tokens, Selawik and the EmDash starter.
