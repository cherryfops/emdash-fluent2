# Fluent 2 — design language review

Notes taken while building the **Fluent** theme for EmDash. Everything below is
either quoted from Microsoft's own token source (`packages/tokens/src` in
[microsoft/fluentui](https://github.com/microsoft/fluentui)) or a decision this
theme makes on top of it. Where the two differ, the reason is written down.

## 1. What the repository actually contains

`microsoft/fluentui` is not one design system. It is three products sharing a
name and a colour ramp:

| Project | Package | Status |
| --- | --- | --- |
| Fluent UI React v9 | `@fluentui/react-components` | Current; used by Microsoft 365 |
| Fluent UI React v8 | `@fluentui/react` | Mature, still widely deployed |
| Web Components | `@fluentui/web-components` | Used by Edge |

The **design language** is Fluent 2, and it is version-independent: the same
tokens drive v9 React, the web components and Microsoft's own product surfaces.
That separation matters for a CMS theme. A theme should adopt the language —
tokens, type ramp, elevation, motion — not clone a component library's DOM.

The token package is the source of truth for values:

- `packages/tokens/src/global/*` — primitive scales: colour palette, type,
  spacing, radius, curves, durations.
- `packages/tokens/src/alias/lightColor.ts` / `darkColor.ts` — semantic aliases
  (`colorNeutralBackground1`, `colorBrandBackground`, …) with light and dark
  values.
- `packages/tokens/src/themes/*` — brand ramp overrides per product family.

## 2. The language, as observed

### 2.1 Surfaces are layered, not flat

Fluent does not paint one background and put borders on it. It stacks neutral
surfaces: a canvas (`colorNeutralBackground3`, `#f5f5f5`), a raised surface
(`colorNeutralBackground1`, `#ffffff`), and an inset or alternate band
(`colorNeutralBackground2`, `#fafafa`). In dark mode the same stack becomes
`#141414`, `#292929`, `#1f1f1f`.

The consequence for a content site is that **cards must be lighter than the
page in light mode and lighter than the page in dark mode too** — both schemes
raise the surface, neither inverts to pure black. Pure `#000` is not a Fluent
surface; the darkest neutral in the ramp is `grey[2]` `#050505`, reserved for
pressed states.

### 2.2 One brand ramp, used sparingly

The alias set has ~40 brand tokens, but the language uses them in three jobs:

- **Action** — `colorBrandBackground` `#0078d4` (package) / `#0f6cbd` (Fluent 2
  guidance) with `colorNeutralForegroundOnBrand` white.
- **Link** — `colorBrandForegroundLink` `#106ebe` light, `#2899f5` dark.
- **Tint** — `colorBrandBackground2` `#eff6fc` light, `#002848` dark, for
  selected rows, info surfaces and quiet callouts.

Everything else is neutral. Fluent never uses a second accent hue for
decoration; status colour appears only as status (`colorStatusDangerBackground3`
etc.) and personas get their own 28-hue palette for avatars.

### 2.3 Geometry is 4px

`borderRadiusMedium` is `4px`, large `6px`, x-large `8px`, 2x-large `12px`.
Spacing is a 4px grid with 2px and 6px half-steps (`xxs`, `xs`, `sNudge`, `s`,
`mNudge`, `m`, `l`, `xl`, `xxl`, `xxxl`). Nothing in the system is 10px or
14px for its own sake.

### 2.4 Type is Segoe, sized by role

`fontFamilyBase` is
`'Segoe UI', 'Segoe UI Web (West European)', -apple-system, BlinkMacSystemFont, Roboto, 'Helvetica Neue', sans-serif`.

The ramp is unusually tight and UI-oriented:

| Style | Size / line-height | Weight |
| --- | --- | --- |
| caption2 | 10 / 14 | 400 |
| caption1 | 12 / 16 | 400 |
| body1 | 14 / 20 | 400 |
| body1Strong | 14 / 20 | 600 |
| body2 | 16 / 22 | 400 |
| subtitle1 | 20 / 28 | 600 |
| subtitle2 | 16 / 22 | 600 |
| title3 | 24 / 32 | 600 |
| title2 | 28 / 36 | 600 |
| title1 | 32 / 40 | 600 |
| largeTitle | 40 / 52 | 600 |
| display | 68 / 92 | 600 |

Two things stand out. First, **600 is the heavy end of normal UI**; 700 is
reserved for `body1Stronger` and emphasis, not headings. Second, the ramp is
built for 14px UI text — Microsoft's products read dense. A long-form article
needs more leading than `body2`'s 22px, so this theme keeps the ramp for
interface text and opens the article body to 16/26 (see §4.1).

### 2.5 Elevation communicates interaction state

Fluent shadows are pairs of ambient + key shadows, not one blur:

| Token | Value (light) |
| --- | --- |
| shadow2 | `0 1px 2px rgba(0,0,0,.14), 0 0 2px rgba(0,0,0,.12)` |
| shadow4 | `0 2px 4px rgba(0,0,0,.14), 0 0 2px rgba(0,0,0,.12)` |
| shadow8 | `0 4px 8px rgba(0,0,0,.14), 0 0 2px rgba(0,0,0,.12)` |
| shadow16 | `0 8px 16px rgba(0,0,0,.14), 0 0 2px rgba(0,0,0,.12)` |
| shadow28 | `0 14px 28px rgba(0,0,0,.24), 0 0 8px rgba(0,0,0,.20)` |
| shadow64 | `0 32px 64px rgba(0,0,0,.24), 0 0 8px rgba(0,0,0,.20)` |

Dark mode raises the alpha (`colorNeutralShadowAmbient` `.24`, key `.28`)
because a shadow on `#141414` needs more contrast to register at all.

The rule this theme follows: **resting cards get shadow2 + a 1px stroke; hover
raises to shadow8.** Nothing moves. Fluent hover states change background or
shadow, not position — the "lift" idiom belongs to other systems.

### 2.6 Motion has one curve for entrances

`durationNormal` 200ms, `durationFast` 150ms. Entrances use
`curveDecelerateMid` `cubic-bezier(0,0,0,1)`; exits use
`curveAccelerateMid` `cubic-bezier(1,0,1,1)`; the expressive curve is
`curveDecelerateMax` `cubic-bezier(.1,.9,.2,1)` for larger surfaces. Durations
above 300ms exist but are for page-level transitions, not hover.

### 2.7 Focus is a visible object

`colorStrokeFocus2` is black in light mode and white in dark — the focus
indicator is drawn as a 2px outline with a 1px contrast ring, not a soft glow.
Fluent treats keyboard focus as a first-class component state
(`:focus-visible`), which this theme preserves everywhere, including inside the
search field and the theme switcher.

## 3. What the token package still ships

`@fluentui/tokens` master still emits the **v1 brand ramp**: `brand[80]` is
`#0078d4`, hover `#106ebe`, pressed `#004578`. Fluent 2's published ramp is
anchored at `#0f6cbd`:

| Step | Value |
| --- | --- |
| brand 10 | `#061724` |
| brand 20 | `#082338` |
| brand 30 | `#0a2e4a` |
| brand 40 | `#0c3b5e` |
| brand 50 | `#0e4775` |
| brand 60 | `#0f548c` |
| brand 70 | `#115ea3` |
| brand 80 | `#0f6cbd` |
| brand 90 | `#2886de` |
| brand 100 | `#479ef5` |
| brand 110 | `#62abf5` |
| brand 120 | `#77b7f7` |
| brand 130 | `#96c6fa` |
| brand 140 | `#b4d6fa` |
| brand 150 | `#cfe4fa` |
| brand 160 | `#ebf3fc` |

This theme uses the newer ramp. #0078d4 on white is 4.53:1 — technically AA for
normal text, with no headroom for tinted backgrounds or small labels. #0f6cbd
is 5.38:1 on white and 4.81:1 on the brand tint `#ebf3fc`, so the same token can
carry links, button labels and quiet callouts without a special case.

## 4. Decisions this theme makes

These are the places where a content site's needs diverge from a product UI.

### 4.1 Reading body: 16/26, not 14/20

Fluent's `body1` is a UI size. At 14/20 a 1,200-word article is exhausting. The
theme keeps 14/20 for all chrome and uses 16/26 for Portable Text prose, with
68ch measure. Headings step down one rung from the Fluent ramp (h2 = title3
24/32, h3 = subtitle1 20/28) so the page has a title hierarchy without a 68px
display heading in the middle of an article.

### 4.2 Cards are 8px, controls are 4px

`borderRadiusXLarge` for cards, `borderRadiusMedium` for inputs and buttons.
Fluent's own cards use 4px, but a content card with a 16:9 image reads better
with the x-large corner, and the image corner is inset to stay concentric
(`--card-pad` = 4px). This is the one place the theme deliberately spends a
larger radius.

### 4.3 Segoe UI first, Selawik as the webfont

Segoe UI ships with Windows; downloading a clone for every platform would be
waste. The stack is `"Segoe UI Variable Text", "Segoe UI", "Selawik", …`, and
**Selawik** (Microsoft's open, metric-compatible Segoe UI substitute, SIL OFL)
is self-hosted as the fallback. Windows uses the system font with zero font
requests; every other platform gets metrics that match, so line breaks and
density stay close to the reference.

### 4.4 No component-library dependency

The theme reimplements the *look* of Fluent's Card, Persona, Badge, Button,
SearchBox, Breadcrumb and Tab list in plain CSS. Shipping `@fluentui/react-components`
for a content site would add ~300KB of JavaScript and a React root to pages that
are otherwise server-rendered and static-by-default. The theme's total
JavaScript is the theme switcher, the header height observer, and EmDash's
`LiveSearch` island.

### 4.5 Mica, not acrylic

Fluent's material story is Mica (opaque, wallpaper-tinted) for app backgrounds
and Acrylic (translucent blur) for transient surfaces. A content site has no
wallpaper, so the header uses a Mica-like treatment: the neutral surface at 92%
with a 12px backdrop blur, and only on the sticky header. Article surfaces stay
opaque, which keeps text contrast deterministic.

## 5. Token map used by the theme

`src/styles/fluent.css` exposes the Fluent 2 subset under `--fl-*`. The
semantic layer in `src/styles/tokens.css` maps it to the names the templates
use:

| Theme token | Fluent token |
| --- | --- |
| `--color-bg` | `colorNeutralBackground3` |
| `--color-surface` | `colorNeutralBackground1` |
| `--color-surface-alt` | `colorNeutralBackground2` |
| `--color-fill` | `colorNeutralBackground1Hover` |
| `--color-text` | `colorNeutralForeground1` |
| `--color-text-secondary` | `colorNeutralForeground2` |
| `--color-muted` | `colorNeutralForeground3` |
| `--color-border` | `colorNeutralStroke2` |
| `--color-border-strong` | `colorNeutralStroke1` |
| `--color-brand` | `colorBrandBackground` |
| `--color-brand-hover` | `colorBrandBackgroundHover` |
| `--color-brand-pressed` | `colorBrandBackgroundPressed` |
| `--color-brand-tint` | `colorBrandBackground2` |
| `--color-focus` | `colorStrokeFocus2` |

The mapping is intentionally small. Every extra semantic token is a decision an
editor has to learn; the theme exposes the Fluent layer for anyone who needs
the rest.

## 6. Checklist the theme is verified against

- Every text/background pair used in the templates is measured (see
  `tools/check-contrast.mjs`), not eyeballed.
- Keyboard: skip link, visible focus on every interactive element, no
  `outline: none` without a replacement.
- 390px viewport: no horizontal scroll on any route.
- `prefers-reduced-motion: reduce` removes transitions and the hero's ambient
  animation.
- Light and dark are both first-class: no hard-coded hex outside the token
  layer.
