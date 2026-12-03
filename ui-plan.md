# UI Plan

Working notes for this site's theme and design decisions. Living document — update as decisions get made, not just proposed.

## Framework

- Current: Nuxt 4 (Vue) — upgraded from the 3.8.2 the Vercel template shipped with. App code lives under `app/`.
- Component library: [shadcn-nuxt](https://nuxt.com/modules/shadcn) (wraps shadcn-vue). Component source is copied into `app/components/ui`, not installed as an opaque dependency — full ownership/customization of each component.
- CSS approach: Tailwind CSS (required by shadcn-nuxt), styled via shadcn's CSS-variable theming convention (`--background`, `--primary`, `--radius`, etc.)
- Explicitly *not* using Nuxt UI alongside it — both build on Reka UI + Tailwind and would fight over Tailwind config ownership and CSS variable names (shadcn and Nuxt UI v3 use overlapping token names), plus duplicate primitives (two different `Button`/`Dialog`/etc). Picking shadcn-nuxt only keeps one theming system and avoids that conflict.

## Navigation

- Pages: **Home, About/Bio, Projects/Portfolio, Contact/Links.** A fifth page, **Résumé** (`/resume`), is linked from the site footer rather than the header nav, and is marked `noindex`.
- Nav pattern: **simple top nav** — a horizontal header/nav bar linking to each section. Standard pattern that scales fine for this page count (4). Order: Home, Projects, About, Contact.

## Theme

- Base color: **Stone** (shadcn-vue's warmer, earthy neutral) was the starting preset. **Superseded for the neutrals:** both themes now use custom warm neutrals, a charcoal for dark and an eggshell for light. See the two neutral decisions at the end of the Decisions Log.
- Light/dark mode: **both, with a toggle.** Respects system preference by default, user can override. Needs a color-mode strategy at implementation time (e.g. `@nuxtjs/color-mode`) paired with shadcn's light/dark CSS variable sets.
- Typography: **Inter** (webfont, loaded via Google Fonts) — `shadcn-vue init` defaulted to this rather than prompting. It was imported but never applied until `--font-sans` was pointed at it, so the site showed the system font; it now renders in Inter. Loaded as a 400–700 variable range (one file for all weights), which allows in-between weights such as the hero headline's 650.
- Accent/brand color: **Amber** (warm accent, sets `--primary`/`--accent`/`--ring`). Pairs with Stone's warm undertone; used for links, buttons, focus states. Implemented in [app/assets/css/tailwind.css](app/assets/css/tailwind.css) using real Tailwind v4 amber OKLCH values, set manually post-init (not part of shadcn's `init` prompts). Primary is amber-600 with amber-950 text in both modes. The hover accent used by chips and menu items is a deep brown-orange (`#7b3306` with cream text) in both modes, and outline buttons fill with a brighter burnt orange (`#973c00`) on hover, through `--button-hover`.
- Border radius / component shape: **shadcn default, `--radius: 0.625rem`.** Balanced, moderate rounding; no reason found to deviate from the out-of-the-box value.

## Implementation Plan

Ordered build-out. Each phase flags which shadcn components it actually needs — see [Cost of the shadcn workaround](#cost-of-the-shadcn-workaround) for why that count matters.

### Phase 1 — Routing skeleton ✅ done

Convert the single-file `app/app.vue` into a real page structure.

- `app/app.vue` → `<NuxtLayout><NuxtPage /></NuxtLayout>`
- `app/layouts/default.vue` — header + `<slot />` + footer
- `app/pages/index.vue`, `about.vue`, `projects.vue`, `contact.vue`
- Drop the `routeRules` prerender-only-`/` rule in [nuxt.config.ts](nuxt.config.ts) in favour of prerendering all four routes

**shadcn components needed: none.** Pure Nuxt routing.

**Gotcha found while building:** `routeRules: { '/**': { prerender: true } }` does *not* work. It marks routes as prerenderable but never seeds the prerender queue, so the build silently emits zero HTML files. Use `nitro.prerender` with an explicit seed route plus `crawlLinks` instead.

### Phase 2 — Top nav ✅ done

- `app/components/SiteHeader.vue` — site name + four `<NuxtLink>`s, `active-class` for current-route styling
- Mobile: below `sm`, either a plain CSS disclosure or shadcn `sheet` for a slide-out drawer

**shadcn components needed: 0–1** (`sheet`, only if we want a drawer over a simple stacked menu). A four-link nav does not need `navigation-menu` — that component exists for multi-level dropdown menus.

Built with a plain Vue-state stacked menu, so **zero** shadcn components were needed. Note that `active-class` was not usable as written: routes are flat, so NuxtLink's prefix matching marks `/` active on every page. An exact `route.path === to` test is used instead.

**Resolved — the nav does not conflict with the hero.** The design exploration pointed at a hero with a minimal nav (name + hamburger). A minimal header was built and then reverted in favour of the four-link nav, because the header is a solid bar sitting *above* the hero rather than an overlay: the hero look does not depend on hiding the links. The four-link header stands. See [Hero direction](#hero-direction).

### Phase 3 — Dark/light toggle ✅ done

Implements the light/dark decision recorded under [Theme](#theme).

- Add [`@nuxtjs/color-mode`](https://github.com/nuxt-modules/color-mode) (v4.0.1)
- **Gotcha:** the module defaults to `classSuffix: '-mode'`, which puts `dark-mode` on `<html>`. Our Tailwind file declares `@custom-variant dark (&:is(.dark *))`, which needs a bare `.dark`. Set `colorMode: { classSuffix: '' }` in [nuxt.config.ts](nuxt.config.ts) or no dark styles will apply. Confirmed: this was required.
- `app/components/ThemeToggle.vue` — tri-state light/dark/system.

Built with **zero** shadcn components. `reka-ui`'s dropdown primitives are used
directly, as with any other menu or overlay here — see the note below.

**The trigger icon must not depend on the resolved theme.** The resolved value
is unknowable while prerendering, since it comes from localStorage or the OS,
so branching on it renders differently on server and client. Rather than defer
behind `ClientOnly`, both icons are rendered and CSS picks one from the `.dark`
class, which the module's inline script applies before paint. That keeps the
markup identical on both sides, with no hydration mismatch, no deferral and no
placeholder box to avoid layout shift.

### Prefer reka-ui primitives over adding shadcn components

Worth stating generally, since it applies well beyond any one component:
**`reka-ui` ships compiled**, so consuming its primitives directly sidesteps the
`@vue/compiler-sfc` `extends` problem entirely — no `shadcn-vue add`, no
`fix:shadcn-extends` run, and no `as`/`asChild` warnings. shadcn's components
are largely styled wrappers over these same primitives, so the cost of going
direct is writing the classes yourself.

Reach for `shadcn-vue add` only when a component's styling is substantial
enough to be worth inheriting. Both the nav menu and this theme toggle were
built this way, which is why the component budget below remains untouched.

### Phase 4 — Page content ✅ done

- Home: intro/hero
- About: bio prose
- Projects: list of project entries — shadcn `card`, or plain Tailwind divs
- Contact: links out (email, GitHub, etc.) — plain anchors, optionally `badge`

**shadcn components needed: 0–2** (`card`, `badge`), both optional and easily hand-rolled.

Built with **zero**: plain Tailwind for the cards and tags. Also added: a shared `ProjectCard` with the project data in one file, a Résumé page generated from one data file, and a closing call to action in the site footer.

### Hero direction

The Home hero is a large portrait with an oversized headline overlapping it, on a **dark-first** design. Dark is the primary design target; light mode is supported but secondary.

- **Layout:** portrait anchored to one side, giant bold headline overlapping the figure. The header stays a solid bar above it.
- **Portrait:** a full photo rather than a cutout. Its own background is already near-black, so it is faded into the page with gradients (and an image mask on the left edge) instead of being masked out. Right-anchored on desktop so the headline overlaps the arm and shoulder, not the face. The hero is forced dark in every mode by design: the portrait is a dark, warm-lit photo and would fade into a light page.
- **Motion:** CSS only, no animation library. Scroll-driven animations (`animation-timeline: scroll()` / `view()`) are supported in all three engines by default: Chrome 115, Safari 26 and Firefox 159 (current stable is 160, per MDN's compat data). Older Firefox will not animate, so it is a progressive enhancement: content must be fully visible with no animation, wrap rules in `@supports (animation-timeline: scroll())`, and honour `prefers-reduced-motion`.
- **Fallback:** a more conservative hero — a dark, single-accent layout with a framed portrait at lower right and the headline beside it rather than over it. The retreat position if the overlapping-headline approach gets out of hand.
- **Deferred:** a masonry Projects grid. It needs real project imagery.

Status: built, with the portrait and the headline "Engineer / Builder / Technologist" in Inter at weight 650. Each word turns the primary orange under a mouse pointer. A condensed display face and Sora were both tried and dropped in favour of Inter. The translucent header over the photo in light mode was reviewed and kept as it is. Below the hero, "What I've built" sits on a tinted band.

### Cost of the shadcn workaround

Every `shadcn-vue add` needs a follow-up `pnpm run fix:shadcn-extends` (see [README.md](README.md) for the full explanation — it's an architectural limitation of `@vue/compiler-sfc`, not a bug awaiting a fix upstream).

Totalling the phases above: **4–6 more `add` calls over the life of this site**, essentially all front-loaded into the initial build. In practice none have been needed since `Button`, so that figure is a ceiling. The friction scales with the number of shadcn components, and a personal site needs very few — most of the work here is layout, typography, and Tailwind utilities, which are unaffected. That count is the number to weigh against any future proposal to re-platform.

### Second-order cost: the ignored props become undeclared

Found while building Phase 1. The workaround is not purely cosmetic, and this was not accounted for when the stay-on-shadcn decision was made.

Because `/* @vue-ignore */` tells the compiler to skip `extends PrimitiveProps`, the props from that base type — `as` and `asChild` — are never declared as runtime props. `Button.vue`'s template still references them, so **every render logs two Vue warnings**:

```
[Vue warn]: Property "as" was accessed during render but is not defined on instance.  at <Button as-child="">
[Vue warn]: Property "asChild" was accessed during render but is not defined on instance.
```

`<Button as-child>` still renders the correct markup, but only incidentally: the attributes fall through to `Primitive`, which declares those props itself. `withDefaults(..., { as: "button" })` is silently dead, since `as` is not a prop to default.

The warnings are dev-only (stripped from production builds), so this is noise rather than breakage. Practical consequences:

- Prefer `buttonVariants()` on the element directly over `<Button as-child>`. This is shadcn's documented pattern for a link styled as a button anyway, and it produces identical markup with no warnings. Used on the Home CTAs.
- Expect the same for every future component whose props extend a reka-ui base type, which is most interactive ones.
- If this becomes noisy enough to matter, the fix is to declare `as`/`asChild` explicitly in the generated component instead of inheriting them — at which point `fix:shadcn-extends` would need to stop patching that file.

## Decisions Log

<!-- As choices are made, record them here with a short rationale. -->

- **Component library: shadcn-nuxt (not Nuxt UI).** Chosen for code ownership (components copied into repo, not black-boxed in `node_modules`) and to avoid running two overlapping Tailwind/Reka UI-based systems side by side.
- **Base color: Stone.** Superseded for the neutrals by the dark and light neutral decisions below; Stone was the starting preset.
- **Light/dark mode: both, with a toggle.** Standard expectation for a modern personal site; shadcn's theming is built around CSS variables per mode.
- **Typography: Inter (webfont), not system stack as originally planned.** `shadcn-vue init` defaulted to Inter without prompting; kept it rather than reverting, revisit later if desired. It turned out not to be applied; see the Inter decision below.
- **Accent/brand color: Amber.** Warm accent to pair with Stone; sets `--primary`/`--accent`/`--ring` manually post-init (not a CLI prompt), using real Tailwind v4 amber OKLCH values.
- **Border radius: shadcn default (`0.625rem`).** No case found for deviating from the default.
- **Pages: Home, About/Bio, Projects/Portfolio, Contact/Links.** Nav pattern: simple top nav.
- **Theme toggle is tri-state (light/dark/system), not a binary flip.** The Theme section above says system preference is respected by default with a user override, which needs all three states exposed rather than a two-way switch.
- **Prefer reka-ui primitives over `shadcn-vue add`.** reka-ui ships compiled, so using it directly avoids the compiler-sfc extends workaround altogether; add a shadcn component only when its styling is worth inheriting. Both the nav menu and the theme toggle were built this way.
- **Staying on shadcn-nuxt despite the `@vue/compiler-sfc` extends friction.** Re-evaluated after hitting it: upstream treats `/* @vue-ignore */` as the prescribed remedy rather than a bug to fix (Vue core emits it in the error itself; related `vuejs/core` issues have sat open since 2023), so it won't resolve on its own. Kept anyway because the cost is bounded — 4–6 remaining `add` calls, each needing one already-automated command. Nuxt UI would sidestep it entirely (ships compiled components, so nothing in-repo compiles an `extends` clause) but forfeits the code-ownership property that motivated the original choice.
- **Dark is the primary design target.** Stated when `colorMode.fallback` was changed to `'dark'`. The default preference is still `'system'`, so a visitor whose OS reports light still gets light; dark is the fallback and the design priority, not a forced theme.
- **Hero: large overlapping headline over a portrait, on dark, with a more conservative layout as the fallback.** The more creative approach is tried first; the conservative one is the retreat if it gets out of hand. The earlier nav-vs-hero conflict note is closed: the header is a bar above the hero, so the four-link nav stands.
- **Hero scroll motion is CSS only.** Verified rather than assumed: scroll-driven animations are in Chrome 115, Safari 26 and Firefox 159 by default. Treated as progressive enhancement behind `@supports`, with `prefers-reduced-motion` honoured. No animation library.
- **Dark neutrals: warm charcoal instead of the Stone preset.** Page background `#141413`, text `#faf9f5`, solid borders `#30302e`, muted text `#c8c6bc`; the amber accent is unchanged. Card backgrounds are three named presets (`--card-subtle`, `--card-standard`, `--card-raised`) with `--card` pointing at `standard` (`#1f1e1d`); to change them, edit that one line in `tailwind.css`. The hero photo needed no extra blending layer.
- **Light neutrals: warm eggshell instead of the Stone preset.** Page background `#f7f2e9`, cards `#fcf9f4`, text `#141413`, muted text `#5f5d55` (5.9:1 on the page, 5.3:1 on the quiet surface), borders `#ddd6c8`. The hover colour for chips and menu items matches dark mode, a deep brown-orange (`#7b3306`) with cream text (`#fef3c6`), in place of yellow. Outline buttons use a separate burnt orange, `#973c00` with `#fef3c6` text, on hover in both themes (`--button-hover` in `tailwind.css`). Small amber text on the page stays `amber-700`, which is 4.5:1 on the eggshell; a warmer page would need `amber-800`.
- **Inter is actually applied, as a 400–700 variable range.** The font was imported but `--font-sans` never pointed at it, so every visitor saw their system font. `--font-sans` now starts with Inter, and the Google Fonts import requests the range `wght@400..700`, which costs the same download as four fixed weights and allows true in-between weights.
- **Hero headline: Inter at weight 650, no display face.** Sora was tried and dropped; the same weight, spacing and size tweaks were applied to Inter instead. Line height 1.12, tracking `-0.04em`, size capped at 8.5rem on large screens. Each word turns the primary orange on hover, and the headline keeps the arrow cursor.
- **Nav order: Home, Projects, About, Contact.** Work before story; About stays reachable from Home through a "More about me" link.
- **Résumé page at `/resume`, linked from the footer, `noindex`.** Public content follows two rules: no phone number or location, and no team or usage figures or internal tool names. The text lives in one data file and the PDF and Word downloads are generated from it.
- **Closing call to action lives in the footer,** so it appears on every page. The About page's own button was removed as redundant.
- **Link-preview image (`og-image.jpg`) is redrawn when the headline's look changes,** so shared links match the site. Platforms refresh their cached copy on their own schedule; the URL is not versioned. The template and render script are in `scripts/og`.
- **Releases are tagged milestones, not every merge.** SemVer-style tags (`v1.0.0`) on `main`, with major for a redesign, minor for a new page or feature, and patch only when a fixed point is wanted. Dates in the changelog are ISO (`YYYY-MM-DD`). Each tag gets a GitHub Release. The steps are in the README's Release Process.
- **Light mode reviewed on every page.** Home, About, Projects, Contact, Résumé, the mobile menu and the footer were checked at desktop and phone widths. One bug came out of it: on Contact, the value text stayed muted grey on the dark hover fill (1.37:1), so it now takes the row's hover colour (8.1:1). Anything with muted text inside a hover fill needs the same treatment.
- **Generators live in `scripts/`,** documented in `scripts/README.md`: the résumé PDF (the `/resume` page printed from a production build), the Word file, and the link-preview image. Regenerate the résumé files together with the page, and the image when the headline's look changes.
- **The footer year is corrected in the browser,** with the same `useState` and `onMounted` pattern as the About years figure, so no rebuild is needed on 1 January.
- **Header over the photo in light mode stays as is.** The translucent header looks greyer over the hero portrait in light mode, and that was reviewed and kept on purpose. The header remains a bar above the hero.
- **One section band, on Home, under "What I've built".** The band is its own token (`--band` in `tailwind.css`): `#efe9dd` in light, a step darker than the eggshell, and `#0e0e0d` in dark, set darker than the page so the cards on it stand out (a lighter band flattened them). There is no hairline border, because one under the hero broke the photo's fade into the page; the footer's call to action brings its own top border. The "What I do" section stays on the plain page, so the page runs hero, page, band, call to action. Other pages get no bands for now, because their content doesn't warrant them: each is a single short section. If a page gains additional sections, give it bands then, alternating with the page colour as on Home and using the same `--band` token. The hero's bottom fade was lengthened (46% of the hero height from `md` up) and eased in six steps, so the photo dissolves instead of ending in a visible edge. In dark mode it fades to the page colour, which is also the "What I do" background, so the two meet without a seam.
- **Tighter space above the Home section titles.** The sections under the hero had 96 to 128px of padding above "What I do" and "What I've built". They now have 64px (80px from `sm` up) above the title, and the same inside the band.
- **The hero stays dark all the way down in light mode.** A light-coloured fade to the eggshell was tried and dropped: it needed extra bottom padding, washed out the buttons and looked worse than the clean edge of the dark hero against the light page.

## Open items

- **Masonry Projects grid:** deferred. It needs real project imagery.
