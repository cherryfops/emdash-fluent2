"""Documentation content for the Fluent theme seed.

Each entry becomes a Portable Text document at /docs/<slug>. The body uses the
Markdown subset documented in build-seed.py.
"""

DOCS = [
	{
		"slug": "getting-started",
		"title": "Getting started",
		"section": "Guides",
		"order": 1,
		"excerpt": "Install the theme, complete EmDash setup and publish a first entry.",
		"body": """
Fluent includes Astro routes, styles and an EmDash seed for the content model. You can run it locally with Node.js and npm.

## What you need

- Node.js 22.23.4 or later, with npm.

The project uses Astro’s Node adapter with SQLite and local media storage. Development needs no external database or media service.

## Run the site

```bash
npm ci
npm run dev
```

Open `/_emdash/admin` on the URL Astro prints, usually `http://localhost:4321`. Enter a site title and register a passkey. Choose **Sample content** for the example posts, docs and pages, or **Empty site** for empty collections.

The setup wizard applies the seed to an empty database. Use the admin to edit content or fields after setup. Export a seed when you want a new baseline for future installations.

## What ships

- **Writing** at `/posts`, with categories, tags, cursor pagination, reading time and related posts.
- **Documentation** at `/docs`, a three-column layout with sectioned navigation, previous/next and an on-page table of contents.
- **Pages** at `/pages/<slug>` with three template variants: default, wide and landing.
- **Search** at `/search`, with live results in the header on wider screens.
- **Feeds**: `/rss.xml`, `/sitemap.xml` and `/robots.txt`.
- **A content model** with `posts`, `docs` and `pages`, plus category and tag taxonomies. The sample includes three bylines.

## Where things live

- `seed/seed.json` — the content model and demo content.
- `src/pages/` — one file per route; all server-rendered.
- `src/layouts/Base.astro` — the shell: header, footer, theme switcher, plugin hooks.
- `src/components/` — cards, bylines, breadcrumbs, pagination, the table of contents and icons.
- `src/styles/fluent.css` — Fluent 2 primitives (colour, type, spacing, radius, motion).
- `src/styles/tokens.css` — semantic tokens mapped onto those primitives.
- `src/styles/site.css` — layout and components.
- `src/styles/prose.css` — reading typography for Portable Text.
- `src/styles/theme.css` — the brand override surface.

## First edit

Open **Posts** in the admin. If you installed the sample, edit a title, save and publish the changes. On an empty site, create and publish a post. The public page reads the published revision on the next request.

Set brand overrides in `src/styles/theme.css`. In development, you can reload the page to see the change.

## Next

Read **Design tokens** for the stylesheet structure and **The article layout** for the reading grid and its breakpoints.
""",
	},
	{
		"slug": "design-tokens",
		"title": "Design tokens",
		"section": "Foundations",
		"order": 2,
		"excerpt": "Where Fluent primitives, semantic tokens and theme overrides are defined.",
		"body": """
Fluent primitives supply the values. The semantic layer names their roles, and the theme stylesheet overrides them.

## Layer one: primitives

`src/styles/fluent.css` defines the primitives used by the theme:

- the brand ramp, `--fl-brand-10` through `--fl-brand-160`
- neutral backgrounds, foregrounds and strokes
- the type scale, weights and line heights
- spacing, radius, stroke widths, durations and curves
- elevation, as ambient and key shadow pairs

## Layer two: semantics

`src/styles/tokens.css` maps primitives to the names the templates use:

```css
--color-surface: var(--fl-color-neutral-bg-1);
--color-text: var(--fl-color-neutral-fg-1);
--color-brand: var(--fl-color-brand-bg);
--radius-card: var(--fl-radius-xlarge);
```

Components use roles such as `--color-surface`. Updating the role changes each component that uses it.

## Layer three: overrides

Put brand overrides in `src/styles/theme.css`. Its unlayered declarations take precedence over the `@layer base` defaults.

```css
:root {
  --color-brand: light-dark(#0f766e, #2dd4bf);
  --color-brand-hover: light-dark(#115e59, #5eead4);
  --color-on-brand: #ffffff;
}
```

When choosing a lighter action colour for dark mode, check its contrast against the button label and adjust `--color-on-brand` for that scheme as needed.

## Colours are pairs

Use `light-dark(<light>, <dark>)` for scheme-aware tokens. The theme switcher sets `color-scheme`. When the reader selects System, the browser follows the operating system.

If you override a colour with a plain value, you change both schemes at once. Use `light-dark()` when the two modes should differ.

## Adding a token

Add a token when a value is used more than once and has a name a designer would say out loud. Do not add one for a single margin.

1. If the value is a Fluent primitive, add it to `fluent.css`.
2. If it expresses a role, add it to `tokens.css`.
3. If it is a one-off composition, leave it in the component.

## Using tokens in components

- Use a semantic token from a template, with primitives defined in `fluent.css`.
- Keep shared palette values in `fluent.css`. Use `theme.css` for theme overrides.
- Use brand for actions, neutral colours for structure and status colours for feedback.
""",
	},
	{
		"slug": "typography",
		"title": "Typography",
		"section": "Foundations",
		"order": 3,
		"excerpt": "The Segoe and Selawik stack, the Fluent type ramp and the settings used for reading.",
		"body": """
The theme uses Segoe UI where it is available and bundles Microsoft’s metric-compatible Selawik as a fallback.

## The font stack

```css
--fl-font-family-base:
  "Segoe UI Variable Text", "Segoe UI", "Selawik",
  -apple-system, BlinkMacSystemFont, Roboto, "Helvetica Neue", sans-serif;
```

The `@font-face` declarations in `fluent.css` load three WOFF2 files from `public/fonts` for weights 400, 600 and 700. Browsers that find Segoe use it first.

## The ramp

| Style | Size / line-height | Weight |
| --- | --- | --- |
| caption | 12 / 16 | 400 |
| body | 14 / 20 | 400 |
| body-strong | 14 / 20 | 600 |
| body-lg | 16 / 22 | 400 |
| subtitle | 20 / 28 | 600 |
| title-3 | 24 / 32 | 600 |
| title-2 | 28 / 36 | 600 |
| title-1 | 32 / 40 | 600 |
| large-title | 40 / 52 | 600 |
| display | 68 / 92 | 600 |

The type ramp uses 14px as its default for navigation, cards and metadata.

## Reading type

Portable Text bodies use 16px at 1.68 line height with a 68ch maximum measure. An article’s `h2` uses `title-3` (24/32), leaving the display size for the page title.

- **Measure.** The 68ch maximum keeps the next line’s start within easy reach.
- **Leading.** At 16px, a line height of 1.68 gives about 26.9px per line.
- **Weight.** Headings use 600. The font also includes 700 for heavier emphasis.

## Labels

Section eyebrows and footer headings use 12px semibold with `0.06em` tracking. Body text keeps the font’s default spacing.

## Code

Inline code uses `--font-mono` at 0.85em with a fine border and a 2px radius. Code blocks are 13px at 1.7 line height on the alternate surface, with a 4px radius. The stack falls back from `Cascadia Mono` to `Cascadia Code`, `Consolas` and generic monospace.

## Changing the face

If you swap the body face, change the stack in `fluent.css` and add an `@font-face` for the new family. Then check two things: the 14px UI text still fits the 32px controls, and the article measure still lands near 68ch.
""",
	},
	{
		"slug": "colour",
		"title": "Colour and themes",
		"section": "Foundations",
		"order": 4,
		"excerpt": "Neutral surfaces, brand colours and their measured contrast in both schemes.",
		"body": """
Fluent uses neutral colours for most surfaces. The theme draws on a single brand ramp for actions, links and selected states.

## Surfaces

| Role | Light | Dark |
| --- | --- | --- |
| Canvas | `#f5f5f5` | `#141414` |
| Raised surface | `#ffffff` | `#292929` |
| Alternate band | `#fafafa` | `#1f1f1f` |
| Inset | `#f0f0f0` | `#0a0a0a` |

Cards use a lighter surface than the canvas in both schemes.

## The brand ramp

The theme uses Fluent 2's ramp, anchored at `#0f6cbd`:

- `--fl-brand-40` `#0c3b5e` — pressed
- `--fl-brand-70` `#115ea3` — hover
- `--fl-brand-80` `#0f6cbd` — action
- `--fl-brand-100` `#479ef5` — links in dark mode
- `--fl-brand-140` `#b4d6fa` — quiet borders
- `--fl-brand-160` `#ebf3fc` — tint

The older web ramp in `@fluentui/tokens` uses `#0078d4`, which reaches 4.53:1 against white. Fluent 2’s `#0f6cbd` reaches 5.38:1 against white and 4.81:1 on the brand tint.

## Three jobs for brand

- **Action** — `--color-brand` on buttons, with white text.
- **Link** — `--color-link` in prose, a darker step in light mode and a lighter one in dark.
- **Tint** — `--color-brand-tint` for selected navigation, info callouts and quiet panels.

## Contrast, measured

`tools/check-contrast.mjs` measures text pairs used in the templates. Examples from the script:

- body `#242424` on canvas `#f5f5f5` — 14.24:1
- secondary `#424242` on canvas — 9.22:1
- muted `#616161` on canvas — 5.68:1
- link `#115ea3` on white — 6.66:1
- white on brand `#0f6cbd` — 5.38:1
- dark body `#ffffff` on `#141414` — 18.42:1
- dark muted `#adadad` on `#141414` — 8.21:1

Light-mode muted text reaches 5.68:1 on the canvas. Measure again if you change that foreground or its background.

## Focus

`--color-focus` gives focused controls a black outline in light mode and a white outline in dark mode. The outline is 2px wide with a 2px offset. Check its visibility on any surface you add.

## Theming

The switcher stores a `theme` cookie for `light` or `dark`. System clears the cookie. An inline script applies the class before first paint, so `color-scheme` can resolve the `light-dark()` pairs.

Give each new scheme-aware colour token both values and check it in both schemes.
""",
	},
	{
		"slug": "elevation",
		"title": "Elevation and motion",
		"section": "Foundations",
		"order": 5,
		"excerpt": "How paired shadows, hover states and motion tokens work in the theme.",
		"body": """
Fluent combines a tight key shadow and a wider ambient shadow to give a surface depth.

## Shadow pairs

| Token | Light value |
| --- | --- |
| `--fl-shadow-2` | `0 1px 2px /14%, 0 0 2px /12%` |
| `--fl-shadow-4` | `0 2px 4px /14%, 0 0 2px /12%` |
| `--fl-shadow-8` | `0 4px 8px /14%, 0 0 2px /12%` |
| `--fl-shadow-16` | `0 8px 16px /14%, 0 0 2px /12%` |
| `--fl-shadow-28` | `0 14px 28px /24%, 0 0 8px /20%` |

The theme raises the alpha of both shadows in dark mode so the edges remain visible on `#141414`.

## Where each one goes

- **Shadow 2** for resting cards and the sticky header.
- **Shadow 8** for hovered cards.
- **Shadow 16** for popovers and the homepage specimen.
- **Shadow 28** is available for dialog surfaces.

On hover, cards and controls can change shadow or background. Their position stays fixed.

## Keyboard focus

The ring uses `outline: 2px solid var(--color-focus)` with `outline-offset: 2px`. It is white on dark surfaces and black on light surfaces.

## Durations

- `--fl-duration-faster` 100ms — colour changes on hover
- `--fl-duration-fast` 150ms — small state changes
- `--fl-duration-normal` 200ms — the default
- `--fl-duration-slow` 300ms — image scale on card hover

## Curves

- Entrances: `--fl-curve-decelerate-mid`, `cubic-bezier(0, 0, 0, 1)`.
- Exits: `--fl-curve-accelerate-mid`, `cubic-bezier(1, 0, 1, 1)`.
- Larger surfaces: `--fl-curve-decelerate-max`, `cubic-bezier(.1, .9, .2, 1)`.

The decelerate curve starts fast and slows towards the end of a transition.

## Reduced-motion preference

`@media (prefers-reduced-motion: reduce)` shortens animation and transition durations to 0.01ms and disables smooth scrolling.
""",
	},
	{
		"slug": "layout",
		"title": "Layout and grids",
		"section": "Foundations",
		"order": 6,
		"excerpt": "The spacing scale, the 1280px shell and the grids used on index, article and documentation pages.",
		"body": """
Fluent’s spacing scale uses a 4px grid with 2px and 6px half-steps. The theme uses it for gaps, padding and control heights.

## The shell

```css
--shell-width: 1280px;
--shell-pad: clamp(1rem, 4vw, 2.5rem);
```

`.shell` is centred at `min(100% - 2 * shell-pad, shell-width)`. At 1440px it is 1280px wide with 80px margins. At 390px it is 358px wide with 16px margins.

## Three geometries

**Homepage and index pages** use the shell directly. Card grids size their tracks to fit the available space.

**Articles** use three tracks:

```css
grid-template-columns: 11rem minmax(0, 45rem) 13.5rem;
```

The 176px meta rail, 720px body track and 216px navigation rail are centred as a group. The right rail holds the table of contents and widgets.

**Documentation** uses a 224px navigation, a fluid content column and a 216px table-of-contents rail. The content column is fluid because code blocks and tables need room.

## Breakpoints

| Width | Change |
| --- | --- |
| 1120px | Article rail drops under the body; docs TOC hides |
| 900px | Hero stacks; feature card stacks; docs nav becomes a details element |
| 720px | Header wraps to two rows; header search becomes a link |
| 520px | Footer stacks; full-width buttons in hero and CTA |

The article layout moves the right rail below the body at 1120px, giving the reading column more room.

## Vertical rhythm

Sections use `clamp(3rem, 2rem + 4vw, 5rem)` for block padding. Page headers start at `clamp(2.5rem, ...)` and index headers end with a fine rule.

## Grid discipline

- Use the `--space-*` tokens for standard gaps and padding.
- Cards use `auto-fill, minmax(min(100%, 18rem), 1fr)` so a single card never stretches to full width awkwardly.
- Let text blocks grow as their contents wrap.
- For layout checks, run the Playwright smoke pass. It checks `scrollWidth <= clientWidth` on the routes and viewports it visits, including the homepage and article at 390px.
""",
	},
	{
		"slug": "cards",
		"title": "Content cards",
		"section": "Components",
		"order": 7,
		"excerpt": "Card layouts for grids, archives and the lead story, with one link per teaser.",
		"body": """
`PostCard.astro` renders every post teaser in the theme. It has three variants: `card` for grids, `row` for the archive and `feature` for the lead story.

## Anatomy

- **Media** — a 16:9 image inset by 4px inside the card, so its corner stays concentric with the card's 8px radius.
- **Eyebrow** — the category label in brand colour, 12px semibold.
- **Title** — 18px semibold at 1.32 line-height, linking to the post.
- **Excerpt** — three lines maximum, secondary colour.
- **Footer** — byline and date, pushed to the bottom so footers align across a row.

## One link per card

The title anchor stretches over the entire card:

```css
.card .card__title a::after {
  content: "";
  position: absolute;
  inset: 0;
}
```

The title link gives each card one tab stop, one accessible name and a target the size of the card. Keep other controls outside the card so the stretched link doesn’t cover them.

## Variants

**card** places the media above the body and footer in the grid.

**row** pairs a 192px image column with a text column in the archive. The excerpt is clamped to two lines.

**feature** pairs the body with full-bleed media at 1.1fr / 0.9fr. Below 900px the image moves above the text.

## Media

Pass the EmDash media object to `Image`:

```astro
<Image image={post.data.featured_image} sizes={sizes} priority={priority} />
```

Among the cards, the lead story on the homepage sets `priority`. Cards without an image show a grid placeholder.

## Hover

Hover raises the shadow from `--fl-shadow-2` to `--fl-shadow-8` and strengthens the border. The image scales to 1.02 over 300ms. The card does not move.

## Choosing a card

Use a card for an entry with a title, a summary and optional media. A link alone is enough when there’s no additional content to preview.
""",
	},
	{
		"slug": "navigation",
		"title": "Navigation and search",
		"section": "Components",
		"order": 8,
		"excerpt": "The primary menu, current-page states, search and the responsive header and footer.",
		"body": """
The 56px sticky header contains the site brand, primary menu, search and an admin shortcut for signed-in editors.

## Structure

```text
[ mark  Site name ]   Home  Documentation  Writing  About        [ search ] [ admin ]
```

The bar uses the raised surface at 92% opacity and a 12px backdrop blur.

## The current section

Navigation items are 32px tall with a 4px radius and a neutral hover fill. The current item gets brand text and a 2px underline:

```css
.app-nav__link[aria-current]::after {
  content: "";
  position: absolute;
  inset-inline: 12px;
  inset-block-end: -12px;
  height: 2px;
  background: var(--color-brand);
}
```

`aria-current="page"` is set by exact path match; a post inside `/posts` sets `aria-current="true"` on the Writing item. Both states share the styling.

## Search

`LiveSearch` from `emdash/ui/search` shows matches as you type in the header. Press Enter to open the results page if no suggestion is selected. The `/search` page accepts a query from the header, the article sidebar or its own form and renders matching entries with highlighted snippets.

The header search field uses the alternate surface with an accessible bottom stroke and a 2px brand border on focus. Use `⌘K` or `Ctrl K` to focus it.

At 720px and below, a search icon links to `/search`.

## Menus are CMS data

`getMenuWithCacheHint("primary")` supplies the header menu from EmDash. The theme renders the first level of items.

## Breadcrumbs

Article and doc breadcrumbs show the section and current title. The current title is plain text with `aria-current="page"`.

## Footer

The footer can show four columns: brand and tagline, the primary menu, resource links and an EmDash widget area. The copyright and theme switcher sit below.

## Mobile

At 720px and below, the brand and tools remain in the first row and navigation moves to the second. The underline sits directly under the current item.
""",
	},
	{
		"slug": "article-layout",
		"title": "The article layout",
		"section": "Components",
		"order": 9,
		"excerpt": "The article header, reading column and sidebars, including how they stack on smaller screens.",
		"body": """
An article starts with a header and optional cover image. On wide screens, the body sits between two rails.

## The header

The raised header contains the breadcrumb, category label, title and excerpt. Bylines, publication date and reading time sit below, before the transition to the canvas.

The title scales from 40–56px and has a 26ch maximum. The secondary-colour excerpt uses 18px text with a 58ch maximum. The title uses `text-wrap: balance`.

## The grid

```css
grid-template-columns: 11rem minmax(0, 45rem) 13.5rem;
```

**Left rail.** Author, publication date, reading time and tags stay visible as the reader scrolls on wider screens.

**Centre.** The track reaches 720px. Prose uses a 68ch maximum measure and 16px type at 1.68 line height.

**Right rail.** The table of contents sits above the sidebar widgets. The browser builds it from the body’s `h2` and `h3` headings, assigns IDs and uses an `IntersectionObserver` to mark the section in view.

## Collapse

At 1120px the right rail moves below the body. At 900px the grid becomes one column, with the article details above the body and widgets below it.

## Related posts

Related posts show up to three other entries from the same category. The route queries with `where: { category: slug }`, sorts by publication date, fetches up to four posts and removes the current entry.

## Reading time

`utils/reading-time.ts` counts words at 200 per minute and CJK characters at 500 per minute, with a minimum of one minute. Cards and the article header share the same calculation.
""",
	},
	{
		"slug": "writing",
		"title": "Writing content",
		"section": "Guides",
		"order": 10,
		"excerpt": "Writing with Portable Text, adding media and preparing entries for search and SEO.",
		"body": """
EmDash stores rich text as a JSON array of Portable Text blocks. The editor writes the blocks and `PortableText` renders them.

## Blocks the theme styles

- Paragraphs, `h2` and `h3` headings.
- Bullet and numbered lists.
- Blockquotes, with a brand rule and a tinted surface.
- Code blocks, with an optional language and filename.
- Images with captions, galleries, embeds, tables and file blocks.

The page title is the `h1`. Start body headings at `h2`.

## Headings are navigation

The table of contents uses `h2` and `h3` headings:

1. A long article needs at least two `h2`s, or the TOC stays hidden.
2. Write headings a reader can recognise when scanning the list, such as "The grid".

## Excerpts

Use `excerpt` for a short, self-contained summary. Post excerpts appear in cards, page metadata and RSS, and EmDash indexes the field for search.

## Images

Upload images through the Media Library. For alt text, describe what the image contributes to the page. A diagram might use "The three-column article grid at 1440px".

Featured images render at 16:9 in grid cards and 2.4:1 on article covers. Supply an image at least 1600px wide for a sharp cover.

## Links

Internal links use root-relative paths (`/docs/design-tokens`). External links open in the same tab unless the editor sets a target; the theme adds `rel="noopener noreferrer"` when a menu item targets `_blank`.

## What search indexes

EmDash indexes fields marked `"searchable": true` in collections that support search. This theme enables it for the title, excerpt and content fields of posts, docs and pages.

## SEO fields

The three collections support `seo`. In the admin, editors can set a title, description, canonical URL or noindex. Templates pass page metadata to `<EmDashHead>`.
""",
	},
	{
		"slug": "deploying",
		"title": "Deploying EmDash",
		"section": "Guides",
		"order": 11,
		"excerpt": "Build and run the Node server, keep data on persistent storage and set up a public origin.",
		"body": """
The theme’s Node adapter uses SQLite and local media for storage.

## Build

```bash
SITE_URL=https://example.com npm run build
HOST=127.0.0.1 PORT=4321 npm start
```

`npm run start` runs `node ./dist/server/entry.mjs`. Behind a reverse proxy, set `HOST=127.0.0.1` and choose the port the proxy should use.

Start the server from the project root. Keep `data.db` and `uploads/` on persistent storage and back them up together. For the first setup with sample content, keep `seed/media/` at the path used during the build.

## The encryption key

If a plugin stores secrets, run `npx emdash secrets generate` and pass the resulting `EMDASH_ENCRYPTION_KEY` in the server’s environment. Keep a private backup of the key. For a local production run with the key in `.env`, run `node --env-file=.env ./dist/server/entry.mjs`.

## Behind Cloudflare

A Cloudflare Tunnel can connect a public HTTPS hostname to the local Node listener.

```yaml
ingress:
  - hostname: preview.example.com
    service: http://127.0.0.1:4321
```

Set `SITE_URL` to the public HTTPS origin when building. Astro uses it for site URLs and EmDash uses it to configure setup, passkeys and metadata.

## Cloudflare Workers instead

For Workers, start with EmDash's Cloudflare template and follow the [Cloudflare deployment guide](https://docs.emdashcms.com/deployment/cloudflare/). Port the theme's templates and content model to its D1 and R2 configuration. Host the sample covers at reachable URLs and update the seed media references before importing sample content on Workers.

## First request

On the first request, EmDash applies pending migrations. Complete the setup wizard on your configured origin to create the content model. When the site is ready for indexing, select **Go live** under **Settings > General > Site Status**.

## Scheduled publishing

On Node, EmDash publishes scheduled entries on a timer. On Workers it needs a Cron Trigger and the `scheduled` handler exported from the worker entry. If scheduled posts never go live on Workers, check both before debugging content.

## Cache

Content routes read the database on request. If you enable route caching, pass query cache hints to `Astro.cache.set()`. Astro fingerprints built CSS and JavaScript. Assets in `public/` keep their file names, so configure their cache policy separately.

## Checks before cutover

- `npm run build` exits clean.
- `/`, `/posts`, a post, `/docs`, a doc, `/search`, `/rss.xml` and `/sitemap.xml` return 200.
- The admin loads and the passkey flow completes.
- The database and uploads directory are both backed up.
""",
	},
	{
		"slug": "extending",
		"title": "Extending the theme",
		"section": "Guides",
		"order": 12,
		"excerpt": "Add collections, page layouts and block types using the project’s Astro and EmDash configuration.",
		"body": """
Add routes and components under `src/`. Manage collection changes in the seed for new installations or through EmDash on an existing site.

## Add a collection

Define it in the seed before first setup, or create it under **Content Types** in the admin afterwards:

```json
{
  "slug": "changelog",
  "label": "Changelog",
  "labelSingular": "Entry",
  "urlPattern": "/changelog/{slug}",
  "supports": ["drafts", "revisions", "search", "seo"],
  "fields": [
    { "slug": "title", "label": "Title", "type": "string", "required": true },
    { "slug": "version", "label": "Version", "type": "string", "indexed": true },
    { "slug": "content", "label": "Notes", "type": "portableText", "searchable": true }
  ]
}
```

Then add a route at `src/pages/changelog/[slug].astro`, query with `getEmDashEntry("changelog", slug)` and render with `<PortableText>`. Regenerate types with `npx emdash types` so the collection is typed.

## Add a field

Add fields in the admin for a live site or in the seed for a fresh one. Mark a field `searchable` if it belongs in search results. Use `indexed` if you need to filter or sort by it.

## Add a page template

`pages/[slug].astro` maps a `template` select value to a layout. Add a validation option to the field and an explicit branch in the route. Never turn a stored value into a module path.

## Add a block type

Block types are versioned in the seed's `blockTypes`. Define the shape, then render it with `PortableText`'s `components` prop:

```astro
<PortableText
  value={page.data.content}
  components={{ type: { "acme.callout": Callout } }}
/>
```

Version the definition when the shape changes. EmDash keeps old versions renderable; reusing a version number for an incompatible shape fails the seed.

## Add a plugin

Plugins can add hooks, admin pages, API routes, storage and Portable Text blocks. Register one in `astro.config.mjs`:

```js
emdash({ database, storage, plugins: [myPlugin()] })
```

Sandboxed plugins need a runner (`sandboxRunner`) and, on Workers, the `LOADER` binding. Check that pages still render with the plugin disabled.

## Styling and interaction

When you add UI:

- Use semantic tokens, never `--fl-*` primitives directly.
- Set interactive states: rest, hover, pressed, focus-visible, disabled.
- Check light and dark schemes.
- Measure contrast for new text pairs.
- Add `prefers-reduced-motion` handling if you animate.

## Checking a new route

Run `tools/check-contrast.mjs` when changing colours. Add new routes to the Playwright smoke pass and check the heading, console and horizontal overflow at 1440px and 390px.
""",
	},
]
