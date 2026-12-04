This is an EmDash site -- a CMS built on Astro with a full admin UI.

## Commands

```bash
npm run dev              # Start the Astro dev server
npx emdash types      # Regenerate TypeScript types from a running site
```

The admin UI is at `http://localhost:4321/_emdash/admin`.

## Key Files

| File                     | Purpose                                                                            |
| ------------------------ | ---------------------------------------------------------------------------------- |
| `astro.config.mjs`       | Astro config with `emdash()` integration, database, and storage                    |
| `src/live.config.ts`     | EmDash loader registration (boilerplate -- don't modify)                           |
| `seed/seed.json`         | Schema definition + demo content (collections, fields, taxonomies, menus, widgets) |
| `emdash-env.d.ts`        | Generated types for collections (auto-regenerated on dev server start)             |
| `src/layouts/Base.astro` | Base layout with EmDash wiring (menus, search, page contributions)                 |
| `src/pages/`             | Astro pages -- all server-rendered                                                 |

## Skills

Agent skills are in `.agents/skills/`. Load them when working on specific tasks:

- **building-emdash-site** -- Querying content, rendering Portable Text, schema design, seed files, site features (menus, widgets, search, SEO, comments, bylines). Start here.
- **creating-plugins** -- Building EmDash plugins with hooks, storage, admin UI, API routes, and Portable Text block types.
- **emdash-cli** -- CLI commands for content management, seeding, type generation, and visual editing flow.

## Documentation

The EmDash docs are available as an MCP server at `https://docs.emdashcms.com/mcp`. When you need to verify an API, hook, config option, field type, or pattern, call `search_docs` against the live documentation rather than relying on training-data recall. The docs reflect current behaviour; assumptions may not.

This template ships with `.mcp.json`, `.cursor/mcp.json`, and `.vscode/mcp.json` so Claude Code, Cursor, and VS Code auto-discover the docs server. Other tools (OpenCode, Windsurf, etc.) need a manual one-time setup -- see [docs.emdashcms.com/docs-mcp](https://docs.emdashcms.com/docs-mcp).

## Rules

- All content pages must be server-rendered (`output: "server"`). No `getStaticPaths()` for CMS content.
- Image fields are objects (`{ src, alt }`), not strings. Use `<Image image={...} />` from `"emdash/ui"`.
- `entry.id` is the slug (for URLs). `entry.data.id` is the database ULID (for API calls like `getEntryTerms`).
- When Astro's cache is enabled, pass content-query hints to `Astro.cache.set(cacheHint)`. Use the `WithCacheHint` variants for site settings, menus, taxonomies, and widget areas rendered by cached routes.
- Taxonomy names in queries must match the seed's `"name"` field exactly (e.g., `"category"` not `"categories"`).

## This Theme

Fluent is a Node.js EmDash theme for writing, documentation and standalone pages.
The seed declares the `posts`, `docs` and `pages` collections, `category` and
`tag` taxonomies, a `primary` menu, and `sidebar` and `footer` widget areas.
Use the setup wizard against a fresh database to verify seed changes.

| Route | Purpose |
| ----- | ------- |
| `/` | Homepage, featured writing and documentation preview |
| `/posts`, `/posts/[slug]` | Paginated writing archive and article layout |
| `/docs`, `/docs/[slug]` | Sectioned documentation index and detail layout |
| `/pages/[slug]` | Standalone pages with default, wide or landing layout |
| `/category/[slug]`, `/tag/[slug]` | Paginated taxonomy archives |
| `/search` | Full-text search of published posts, docs and pages |
| `/rss.xml` | Feed of recent published posts |

EmDash supplies the sitemap and robots routes. `Base.astro` wires in EmDash
metadata and page contributions. Keep content routes server-rendered and use
the configured public origin for canonical links.

## Styling

- `src/styles/fluent.css` contains the Fluent primitives. `tokens.css` maps them to semantic roles. Use `theme.css` for theme overrides and preserve both colour schemes.
- `site.css` holds the shell and shared component styles. `prose.css` styles Portable Text.
- Preserve the wide-screen article rails and responsive reading column.
- Run `npm run check:contrast` when changing the colour tokens.

The demo source lives in `tools/content_docs.py` and `tools/content_posts.py`.
Run `npm run seed` after editing either file or the seed builder. The checked-in
seed and media are sufficient to run the theme without Python.
