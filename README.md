# Fluent 2 for EmDash

<p align="center">
  <img src="docs/assets/banner-dark.png" alt="Fluent 2 for EmDash with a dark article preview and blue colour swatches" width="1200">
</p>

A publishing theme for EmDash, built on Astro and Microsoft’s Fluent 2 design language. Long-form articles have a dedicated reading column, documentation is grouped by section, and standalone pages can use default, wide or landing layouts. A shared set of CSS tokens controls colour, typography and spacing across the light and dark schemes.

<p align="center">
  <a href="https://emdashcms.com"><img alt="EmDash 1.7" src="https://img.shields.io/badge/EmDash-1.7-F48120?style=for-the-badge"></a>
  <a href="https://astro.build"><img alt="Astro 7" src="https://img.shields.io/badge/Astro-7-663399?style=for-the-badge&amp;logo=astro&amp;logoColor=white"></a>
  <a href="https://www.typescriptlang.org"><img alt="TypeScript" src="https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&amp;logo=typescript&amp;logoColor=white"></a>
  <a href="https://nodejs.org"><img alt="Node.js 22.23.4 or later" src="https://img.shields.io/badge/Node.js-22.23.4%2B-287233?style=for-the-badge&amp;logo=nodedotjs&amp;logoColor=white"></a>
  <a href="LICENSE"><img alt="MIT licence" src="https://img.shields.io/badge/Licence-MIT-424242?style=for-the-badge"></a>
</p>

## Quick start

Install **Node.js 22.23.4 or later** and npm, then clone the repository:

```sh
git clone https://github.com/cherryfops/emdash-fluent2.git
cd emdash-fluent2
npm ci
npm run dev
```

Or [download the source ZIP](https://github.com/cherryfops/emdash-fluent2/archive/refs/heads/main.zip), extract it, and run the same commands from the extracted `emdash-fluent2-main` folder:

```sh
cd emdash-fluent2-main
npm ci
npm run dev
```

Append `/_emdash/admin` to the local URL Astro prints and open it in your browser. For example, if Astro prints `http://localhost:4321/`, open `http://localhost:4321/_emdash/admin`.

1. Enter a **Site Title** and optional **Tagline**. Choose **Sample content** for the example entries and covers or **Empty site** for the same content model with empty collections. To restore an exported `.emdash` package, choose **Import an existing EmDash site**.
2. Enter **Your Email** and optionally **Your Name** for the administrator account.
3. Register a passkey, then select **Open the dashboard** for a new site or **Continue to import** for an existing export.

Passkeys work on HTTPS and on `http://localhost`. If you cannot register one while running `npm run dev`, open the **Dev bypass** URL printed in the terminal to sign in as a local development administrator. The shortcut imports sample content by default. Append `&content=0` to the printed bypass URL to start with empty collections on a fresh database.

[View a screenshot of the sample site](docs/screenshots/demo-screenshot.png)

## Publish and customise

Manage posts, docs and pages in EmDash. The theme includes category and tag archives, full-text search, RSS and tables of contents.

Set brand overrides in [`src/styles/theme.css`](src/styles/theme.css). The [design notes](docs/DESIGN.md) cover the token map, typography and colour schemes.

The [Astro routes](src/pages/) control how entries render. For a fresh install, the [seed](seed/seed.json) defines the initial content model. Use the EmDash admin to change an existing site. The checked-in seed and media are enough to run the theme. If you edit the seed sources in `tools/`, run `npm run seed` with **Python 3** to regenerate the seed. Redrawing the cover art with `npm run covers` also requires **Pillow**.

## Deploy

The Node server uses SQLite and local media. Set `SITE_URL` to your public HTTPS origin at build time, for example `https://example.com`, and run the server behind a reverse proxy. The build uses this origin for Astro URLs and for EmDash production setup and passkeys. For an existing site, the **Site URL** under **Settings → General** takes precedence for canonical links, RSS, sitemaps and `robots.txt`.

Linux and macOS:

```sh
SITE_URL=https://example.com npm run build
HOST=127.0.0.1 PORT=4321 npm start
```

PowerShell:

```powershell
$env:SITE_URL="https://example.com"; npm run build
$env:HOST="127.0.0.1"; $env:PORT="4321"; npm start
```

Command Prompt:

```bat
set SITE_URL=https://example.com
npm run build
set HOST=127.0.0.1
set PORT=4321
npm start
```

Or set the same variables in your host’s environment or dashboard. [`.env.example`](.env.example) lists the project’s environment variables.

Keep `data.db` and `uploads/` on persistent storage and back them up together. For setup with sample content, keep `seed/media/` available at the path used during the build. When the site is ready for indexing, select **Go live** under **Settings → General → Site Status**.

[Node deployment guide](https://docs.emdashcms.com/deployment/nodejs/) · [Adapting for Cloudflare Workers](https://docs.emdashcms.com/deployment/cloudflare/) · [EmDash themes](https://docs.emdashcms.com/themes/overview/)

## Repository tooling

The repo ships [`.mcp.json`](.mcp.json) so AI assistants can query the EmDash documentation MCP server. [`.agents/skills/`](.agents/skills/) and [`AGENTS.md`](AGENTS.md) are optional setup for agent tools such as Claude Code; neither is needed to build or deploy the theme. For Cursor, VS Code or another client, see [the docs MCP setup guide](https://docs.emdashcms.com/docs-mcp).

## Licence

[MIT](LICENSE). See the [third-party notices](THIRD-PARTY-NOTICES.md) for Fluent UI tokens, Selawik and the EmDash starter.
