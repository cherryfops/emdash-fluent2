---
name: building-emdash-themes
description: Build, adapt or review reusable EmDash CMS themes on Astro for a chosen design language. Use for new theme starters, design-system ports, and theme release readiness.
---

# Build an EmDash theme

An EmDash theme is a complete Astro project that can be scaffolded and edited as a site. Before changing an existing theme, identify its routes, content model, design tokens and deployment target. For a new theme, choose the official EmDash starter closest to both the intended content and the deployment target. Keep its adapter, database, media storage and middleware aligned.

Check version-sensitive APIs and patterns with EmDash's `search_docs` MCP tool or the official docs. The `building-emdash-site` skill, when available, has implementation detail for queries and schema. [Create a Theme](https://docs.emdashcms.com/themes/creating-themes/)

## Translate the design language

1. Use the design system's official guidance and token source. Record the source version or revision, the subset you use and any deliberate departures. Check redistribution terms for tokens, fonts, icons and artwork. Keep notices with the distributed theme and choose a licensed alternative when an asset cannot be shipped.
2. Map upstream primitives to theme roles such as canvas, raised surface, text, links, focus and status. Let components consume those roles and keep brand overrides easy to find. Carry through typography, spacing, shape, elevation and interaction states. Set a comfortable reading measure and leading for long-form content independently of the UI type scale.
3. Use semantic Astro markup and native controls for the public UI. Add client JavaScript where the interaction needs it and keep the React integration required by the EmDash admin. Inspect the rendered markup of CMS components before writing selectors for menus, widgets or search. Use the system preference as the default if the theme supports multiple colour schemes. For an explicit switch, apply the saved choice before paint and verify it in a production build.

## Preserve the CMS contract

- Keep CMS routes server-rendered, with `output: "server"` and the EmDash live loader. Keep site identity, SEO, navigation and widgets editable via EmDash where the theme exposes them. Preserve the starter's EmDash head and supported body contribution hooks. Use CMS sitemap and robots routes when available for the project's version.
- For a starter with a seed, declare `package.json#emdash.seed` and keep queried collection, field and taxonomy names in sync with it. Use `entry.id` for slug-based links and `entry.data.id` for APIs that require the content ID. Render structured image fields and Portable Text with EmDash's `Image` and `PortableText`. If route caching is enabled, register hints for content and rendered CMS settings, menus, taxonomies and widget queries using the appropriate cache-aware APIs.
- Keep required schema and structural data usable when sample entries are omitted. Demo entries should exercise the actual layouts and supported blocks. Ship the seed and media needed for setup, and keep mechanics for regenerating them optional at install time. Keep stable identifiers and relationships when revising demo copy. Existing sites retain stored content and schema. Use the CMS's supported schema or content update path when existing installations need to change. [Seed File Format](https://docs.emdashcms.com/themes/seed-files/)

## Verify the changed surface

For a new theme or release, start from a clean install with the declared runtime and lockfile, then run the project's typecheck and production build. Exercise the built app and supported setup choices on separate fresh databases. Open representative routes with sample content, empty collections and missing optional fields, then edit an entry or setting in the admin and confirm the public result. Scope smaller changes to the affected routes, content states and interactions.

In a browser, check representative narrow and wide layouts and each supported colour scheme. Use realistic long titles, rich text and widget content. Verify keyboard navigation, visible focus, contrast on actual surfaces, reduced-motion behaviour where applicable, and working search or other core controls. For visual comparisons, wait for fonts and confirm the rendered font face. For an installable release, document the tested runtime, first-run setup, customisation entry point and supported deployment target.

Use [Fluent 2 lessons](references/fluent-lessons.md) when testing CMS integrations, public starter releases or visual fidelity. It contains concrete failure cases and checks from the Fluent 2 project.
