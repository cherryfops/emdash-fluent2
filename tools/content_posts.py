"""Post and page content for the Fluent theme seed."""

POSTS = [
	{
		"slug": "why-fluent-2-still-sets-the-bar",
		"title": "How Fluent 2 handles surfaces and states",
		"category": "design",
		"tags": ["fluent", "tokens", "accessibility"],
		"byline": "byline-maya",
		"cover": "cover-fluent",
		"cover_alt": "Abstract Fluent composition: a brand plate with a stepped ramp and layered UI cards",
		"excerpt": "How Fluent 2 uses neutral surfaces, interaction states and a single brand ramp to keep a publishing theme consistent.",
		"body": """
Fluent 2 defines surfaces, type and interaction states that carry across components. A publishing theme can use those rules in an article layout, even when it has little use for a product widget such as a dialog.

## Surfaces before components

Fluent layers four neutral surfaces: the canvas, a raised surface, an alternate band and an inset. Light mode goes from `#f5f5f5` to `#ffffff` between canvas and card. In dark mode the equivalent steps are `#141414` and `#292929`.

Cards sit on the lighter surface in both schemes. The change in background does most of the work, so the dividers can stay quiet.

On a light card, a fine `#e0e0e0` stroke marks the edge of the surface.

## State is the design

Fluent defines aliases for hover, pressed and selected states. `colorNeutralBackground1` has four variants. In the light scheme, the pressed variant of `colorBrandBackground` is two ramp steps below its resting value.

A hovered card uses `colorNeutralBackground1Hover`. A pressed button takes a darker step on the brand ramp.

## Brand used three ways

Fluent groups roughly forty brand tokens around three roles: action, link and tint. Most surrounding surfaces stay neutral.

Status colours are reserved for messages such as errors and warnings.

## Applying Fluent to a publishing theme

Templates share the same layered surfaces, brand ramp, 4px spacing grid and elevation rules. Navigation and other controls use the UI ramp. Articles use a roomier reading style.

The theme implements its styles in CSS. Links styled as buttons use the existing action tokens for their states.
""",
	},
	{
		"slug": "a-theme-is-a-contract",
		"title": "What a publishing theme needs from its CMS",
		"category": "design",
		"tags": ["tokens", "emdash"],
		"byline": "byline-priya",
		"cover": "cover-tokens",
		"cover_alt": "A deep navy plate with a stepped token ramp beside floating content cards",
		"excerpt": "The content model gives templates fields to work with. Shared tokens keep the routes consistent as the site grows.",
		"body": """
A documentation sidebar needs to know which section a page belongs to and where it appears in that section. Those decisions start in the content model. Routes use the stored fields, and design tokens give the finished pages a consistent appearance.

## The model is part of the theme

This theme ships three collections. Posts have a title, excerpt, featured image and body. Docs add a section and an order. Pages add a template choice. Two taxonomies, three bylines.

Featured images give articles a cover and let the homepage select a lead story. The documentation navigation uses the section and order fields to group and sort entries.

The theme ships as an Astro project with an EmDash seed that creates the content model during setup.

## What the routes render

- `/posts` lists entries with excerpts and pagination.
- `/posts/[slug]` renders a single entry with its body, bylines and terms.
- `/docs` groups entries by section.
- `/search` searches the collections that enable full-text search.

Optional fields can be absent. For example, a card can omit its category label, and the article can render without a cover.

## Shared design tokens

A route uses `--color-surface` and `--radius-card` for its cards. Changing the brand ramp updates the routes that use it.

The styles keep Fluent primitives, semantic roles and theme overrides in separate files. A designer can rebrand the site in `theme.css` while the components keep their existing token references.

## What a fork inherits

When someone forks this theme they inherit:

- a content model that already supports writing, documentation and pages
- routes that render every field the model can produce
- a token layer with a documented override surface
- demo content that exercises the layouts rather than lorem ipsum

When you add a collection, give it a route and add a menu entry if readers need to find it there. When you rename a field, update the templates that read it.
""",
	},
	{
		"slug": "one-palette-two-schemes",
		"title": "One palette, two schemes",
		"category": "engineering",
		"tags": ["colour", "accessibility", "tokens"],
		"byline": "byline-jonas",
		"cover": "cover-light-dark",
		"cover_alt": "A slate-toned abstract composition with paired light and dark cards",
		"excerpt": "Fluent uses the same brand ramp in both schemes, with separate values for surfaces, shadows and links.",
		"body": """
Fluent assigns separate light and dark values to its colour roles. Designing those pairs lets the theme keep its surface hierarchy and check text contrast in each scheme.

## Surfaces rise in both schemes

Light mode: canvas `#f5f5f5`, card `#ffffff`, alternate `#fafafa`, inset `#f0f0f0`.

Dark mode: canvas `#141414`, card `#292929`, alternate `#1f1f1f`, inset `#0a0a0a`.

The card is lighter than the canvas in both schemes, so raised surfaces stay distinct.

## Shadows need different alpha

A 14% black shadow is easier to see on white than against `#141414`. The theme increases the ambient and key alpha in dark mode from 12/14% to 24/28%, and from 20/24% to 40/48% for larger shadows.

The shadow colours change with the scheme. Both schemes use the same offsets and blur:

```css
--fl-shadow-ambient-1: light-dark(rgb(0 0 0 / 0.12), rgb(0 0 0 / 0.24));
--fl-shadow-key-1: light-dark(rgb(0 0 0 / 0.14), rgb(0 0 0 / 0.28));
--fl-shadow-2: 0 1px 2px var(--fl-shadow-key-1), 0 0 2px var(--fl-shadow-ambient-1);
```

`light-dark()` resolves the two colour values in the shadow declaration.

## Brand needs a second step

The light-mode brand `#0f6cbd` is too dark on a `#141414` canvas for links. Fluent's dark aliases lift the brand foreground to `#479ef5` and keep the button background at `#115ea3` with white text. Same ramp, different steps for different jobs.

## Contrast is measured per scheme

The theme's `tools/check-contrast.mjs` asserts the pairs the templates actually use:

- light body on canvas: 14.24:1
- light muted on canvas: 5.68:1
- white on brand: 5.38:1
- dark body on canvas: 18.42:1
- dark muted on canvas: 8.21:1
- dark link on canvas: 6.56:1

Muted text has the lowest contrast among the light-mode canvas text pairs above. Measure the rendered foreground against the surface where you use it.

## The switch

The theme switcher writes a cookie for an explicit choice and sets a class before first paint. Without the cookie, `color-scheme: light dark` follows the operating system.

A single palette declaration supplies both values for each scheme-aware token.

## What to check when adding colour

1. Both values in the same `light-dark()` declaration.
2. The foreground/background pair measured in both schemes.
3. Hover and pressed steps, not just rest.
4. Focus visible on both surfaces.
5. The token used somewhere real, not just defined.
""",
	},
	{
		"slug": "typography-for-reading",
		"title": "Typography for long-form reading",
		"category": "design",
		"tags": ["typography", "accessibility"],
		"byline": "byline-maya",
		"cover": "cover-typography",
		"cover_alt": "A warm gold abstract plate with a large type specimen and layered cards",
		"excerpt": "The theme keeps Fluent’s 14px UI type and gives articles a wider measure and more leading.",
		"body": """
Fluent’s 14px body size with 20px leading fits dense tables, menus and 32px controls. In a 1,200-word article, longer line boxes give the reader more room to find the next line.

## Two jobs, two scales

Navigation, cards, metadata and labels use Fluent’s UI ramp. Articles use 16px body text at 1.68 line height and 24/32 for `h2`, below the display-size page title.

Card titles sit at 18px and article titles scale from 40–56px.

## Measure

The body caps its measure at 68ch. At 16px in Segoe, the 45rem grid track leaves room for that measure. A long line makes it harder to find the start of the next one.

The docs content column is fluid because code blocks and tables need room, but prose inside it still caps at the same measure.

## Leading and weight

A line height of 1.68 at 16px gives roughly 27px per line.

The heading weight is 600. Inline emphasis can use 700.

## The face

Segoe UI is a humanist sans with a large x-height and open apertures. It is designed for screen UI at small sizes, which is why it holds up at 14px.

The theme bundles Selawik under the SIL Open Font License. Browsers that find Segoe use the local font. Selawik supplies similar metrics on other systems.

## Code and labels

Inline code uses the mono stack at 0.85em with a fine border. Code blocks use 13px type at 1.7 line height on the alternate surface.

Uppercase labels use 12px semibold with `0.06em` tracking. Body text keeps the font’s default spacing.

## What to avoid

- Use the existing size and weight scale for headings.
- Do not set long-form text below 16px.
- Align prose to the start edge to avoid gaps between words.
- Do not centre paragraphs longer than two lines.
- Do not rely on colour alone for links; the underline is part of the affordance.

## The test

Read a page at arm’s length on a laptop. If you lose your place between lines, adjust the measure or leading and read the same passage again.
""",
	},
	{
		"slug": "design-the-content-model-first",
		"title": "Design the content model first",
		"category": "engineering",
		"tags": ["emdash", "content-modelling"],
		"byline": "byline-jonas",
		"cover": "cover-content-model",
		"cover_alt": "A teal abstract composition with stacked collection cards and a connected node",
		"excerpt": "Define the collections, fields and taxonomies that your templates need to publish and organise content.",
		"body": """
Start with the kinds of content the site publishes. When every page has its own fields, shared templates have fewer fields they can rely on.

## The three collections

This theme has `posts`, `docs` and `pages`.

**Posts** have dates, categories, tags and bylines. They support full-text search, drafts, revisions and preview. The optional featured image is used in cards and on the article page.

**Docs** are searchable, revisioned reference pages. Their section (Foundations, Components or Guides) and integer order determine where they appear in the docs navigation.

**Pages** are standalone entries with a body and a template choice. About and Colophon use this collection.

Separate collections let each template work with the fields for its own layout.

## How fields are used

- `excerpt` is indexed for search and used in cards, meta descriptions and RSS. A post can render without one.
- `featured_image` is optional. The homepage gives preference to posts with an image when choosing the lead story.
- `order` is indexed because the docs route sorts by it on every request.
- `section` is a select with three options, because a free-text field would drift into "foundation", "Foundations" and "basics".

## Taxonomies are navigation

Categories are broad and few: Design, Engineering, Product. Tags are specific and numerous: tokens, accessibility, performance. The archive routes use categories; the tag pages use tags.

Both are queried by slug. In `getTerm("category", slug)`, the taxonomy argument must match the seed’s `"name": "category"`. A mismatch returns empty results without an error.

## Author credits

A byline credits an author independently of their CMS account. It holds a display name, bio and optional avatar. A post can attach multiple credits with role labels. The sample uses three bylines and one credit per post.

## Layouts, media and comments

- Astro routes supply the layouts.
- Add a field to the collection if posts need to share it.
- Organise media through the Media Library.
- The theme omits comments and their moderation queue.

## Evolving the model

On a live site, change the model through the admin. Export a new seed when the repository needs an updated starting model for future installations.

After changing the model, check that existing entries still render. If a new required field would break them, make it optional and handle its absence in the template.
""",
	},
	{
		"slug": "motion-that-earns-its-place",
		"title": "Motion for hover and focus",
		"category": "design",
		"tags": ["motion", "accessibility", "fluent"],
		"byline": "byline-maya",
		"cover": "cover-motion",
		"cover_alt": "A purple abstract composition with layered panels and a circular accent",
		"excerpt": "Fluent uses short transitions for state changes and keeps cards in place on hover.",
		"body": """
Fluent’s motion tokens cover timing and easing. In this theme, they mostly serve small changes such as a button fill or a card shadow.

## Two curves

Entrances use Fluent’s decelerate-mid curve, `cubic-bezier(0, 0, 0, 1)`. It starts fast and settles. Exits use `cubic-bezier(1, 0, 1, 1)`, which starts slow and leaves quickly.

The expressive curve, `cubic-bezier(.1, .9, .2, 1)`, suits larger surfaces. The standard curve is enough at card scale.

## Durations

- 100ms for colour changes on hover.
- 150ms for small state changes.
- 200ms for the default transition.
- 300ms for image scale on card hover.

## Hover does not move

Fluent signals hover through the background, border or shadow while keeping the element in place.

Cards go from shadow 2 to shadow 8 and strengthen their border. The image scales inside its frame, so the card keeps its place in the grid. Buttons change background.

## What motion is for

The theme uses transitions to make state changes easier to see:

1. The 150ms background transition marks a change of state on a navigation item.
2. The image scales within its frame on card hover.

## Reduced motion

`prefers-reduced-motion: reduce` shortens animations and transitions to 0.01ms and disables smooth scrolling. The layout is complete without motion.

Large movements can make readers with vestibular disorders uncomfortable. Keep content readable and controls usable with reduced motion.

## Implementing a transition

```css
.card {
  transition: box-shadow 200ms cubic-bezier(0, 0, 0, 1),
              border-color 200ms cubic-bezier(0, 0, 0, 1);
}
.card:hover {
  box-shadow: var(--fl-shadow-8);
  border-color: var(--color-border-strong);
}
```
""",
	},
	{
		"slug": "shipping-content-at-the-edge",
		"title": "Shipping content at the edge",
		"category": "engineering",
		"tags": ["astro", "performance", "emdash"],
		"byline": "byline-jonas",
		"cover": "cover-edge",
		"cover_alt": "A green abstract composition with a layered deployment stack and a status dot",
		"excerpt": "How Astro serves published content on Node, and what changes when you deploy EmDash on Cloudflare Workers.",
		"body": """
Astro renders pages from the EmDash database. The browser handles the interactive parts, including live search and the theme switcher.

## What runs in the browser

- The theme switcher, which reads a cookie and toggles a class.
- A header height observer, so sticky offsets survive a wrapping nav.
- The TOC builder, which scans headings and observes them.
- EmDash's live search component, on pages that include it.

Article content arrives in the HTML response. EmDash’s live search is a React island, and the separate admin application lives at `/_emdash/admin`.

## Why server rendering

EmDash stores revisions in the database. Server rendering reads the published revision on each request, so publishing takes effect without rebuilding the site and drafts stay private.

Content routes read the local SQLite database. EmDash returns cache hints for routes where Astro caching is enabled.

## Fonts, images and assets

The theme uses these browser loading controls:

- Bundles three Selawik WOFF2 files. Browsers use local Segoe UI when available.
- Bundles styles through Astro.
- Gives priority to the lead story and the article cover.
- Sets media aspect ratios so image loading doesn’t move the surrounding layout.

## The deployment shape

The Node configuration keeps SQLite on disk and media in a local directory. A Cloudflare Tunnel can connect a public hostname to the localhost listener. In that setup, `cloudflared` connects out and Cloudflare terminates TLS.

To adapt the theme for Workers, follow the [EmDash Cloudflare guide](https://docs.emdashcms.com/deployment/cloudflare/). Use D1 for the database, R2 for media, a Durable Object for co-editing, and a cron trigger for scheduled publishing. The demo seed's local media files need reachable URLs for Workers setup.

Use Node if you want to keep the database and media on a disk you manage. The Workers template uses Cloudflare’s runtime and storage bindings.

## Caching

Astro fingerprints its bundled CSS and JavaScript. Files in `public/` keep their original names, so set their cache policy accordingly. If you enable Astro’s route cache, pass EmDash’s query hints so publishing can invalidate cached pages.

## What to measure

- TTFB on a content route, from the edge.
- LCP on an article. Check whether the title or cover is the largest element.
- CLS on a page with images. Check whether the reserved media space prevents shifts.
- Total JS transferred on a public page.
""",
	},
]

PAGES = [
	{
		"slug": "about",
		"title": "About this theme",
		"excerpt": "How this theme brings Fluent 2 typography, colour and layouts to EmDash.",
		"template": "default",
		"body": """
Fluent is an EmDash theme for publishing on Astro. It uses Microsoft’s Fluent 2 neutral surfaces, brand ramp, Segoe typography, elevation and 4px grid.

## Who it is for

Use the theme for a blog, a documentation site or a publication with standalone pages. The optional sample entries show how each layout handles real text.

## Publishing features

- Three collections: posts, docs and pages.
- Two taxonomies: categories and tags.
- Full-text search, RSS, sitemap and robots.
- A three-column article layout with a generated table of contents.
- A grouped documentation layout with previous/next navigation.
- A token layer with three levels and a documented override file.
- Light and dark themes, both measured for contrast.

## Layouts and extensions

Astro routes define the layouts. CSS implements the Fluent styles and EmDash supplies live search. You can add EmDash plugins as needed.

## Design notes

The repository’s `docs/DESIGN.md` explains the reading type (16px with roughly 26px leading), 8px card radius and Mica-inspired sticky header.

## Licence

The theme code is MIT. Selawik is SIL OFL 1.1 and is included with its licence. The demo cover art is generated by `tools/make-covers.py` and is part of the theme.
""",
	},
	{
		"slug": "colophon",
		"title": "Colophon",
		"excerpt": "The publishing stack, the typefaces, and how the sample covers and articles are made.",
		"template": "wide",
		"body": """
## Platform

The Node adapter renders EmDash 1.7 on Astro 7. SQLite stores the entries and content model, and media is stored locally. A Cloudflare Tunnel can serve the Node process behind a public HTTPS hostname.

## Type

Segoe UI Variable Text when the platform has it, Selawik otherwise. Selawik is Microsoft's metric-compatible open substitute, served as three WOFF2 files totalling about 44KB. Code uses Cascadia Mono, Cascadia Code or Consolas, whichever the platform provides.

## Colour

The theme uses Fluent 2’s neutral stack and a brand ramp anchored at `#0f6cbd`. Scheme-aware colour tokens use `light-dark()`. Run `tools/check-contrast.mjs` to measure text pairs in both schemes.

## Cover art

The eight sample covers use layered rounded rectangles, a 50px grid and the Fluent brand ramp. `tools/make-covers.py` renders them with Pillow. The theme bundles them for sample installations.

## Content

Edit the sample Markdown in `tools/content_docs.py` and `tools/content_posts.py`. `tools/build-seed.py` converts the entries to Portable Text in the generated seed.

## Icons

The theme renders its own line icons as inline SVG paths drawn on a 20px grid, independent of Fluent System Icons.

## Accessibility

The theme provides a skip link, visible keyboard focus and support for `prefers-reduced-motion`. The contrast script checks theme text pairs and the browser smoke pass checks horizontal overflow at 390px.

## Licence

The theme code is MIT and Selawik is SIL OFL 1.1. Microsoft created Fluent. This theme is independently maintained.
""",
	},
]
