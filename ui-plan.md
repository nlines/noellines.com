# UI Plan

Working notes for this site's design. Living document: update it as decisions get made, not just proposed. The sections below describe how the site is now. The [Decisions Log](#decisions-log) records why, including what was tried and dropped.

## Framework

- Nuxt 4 (Vue), upgraded from the 3.8.2 the Vercel template shipped with. App code lives under `app/`.
- Component library: [shadcn-nuxt](https://nuxt.com/modules/shadcn) (wraps shadcn-vue). Component source is copied into `app/components/ui` rather than installed as an opaque dependency, so each component can be customized freely. Only `Button` is in use.
- CSS: Tailwind CSS v4 (required by shadcn-nuxt), themed with shadcn's CSS-variable convention (`--background`, `--primary`, `--radius`, and so on) in [app/assets/css/tailwind.css](app/assets/css/tailwind.css).
- Not Nuxt UI alongside it. Both build on Reka UI and Tailwind, would fight over Tailwind config and overlapping CSS variable names, and would duplicate primitives (two different `Button` and `Dialog` components).

## Pages and navigation

- Header nav, in this order: **Home, Projects, About, Contact.** Work before story; About stays reachable from Home through a "More about me" link.
- **Résumé** (`/resume`) is linked from the footer rather than the nav, and is marked `noindex`.
- The nav is a simple top bar. It is a translucent bar sitting *above* the hero, not an overlay, so the hero doesn't depend on hiding the links. Below `sm` it collapses into a stacked menu.
- A closing call to action (Email, LinkedIn, Résumé) lives in the footer, so it appears on every page.

## Theme

- **Modes:** light, dark and system, chosen with a tri-state toggle in the header (`@nuxtjs/color-mode`). System preference is respected by default and the visitor can override it, which needs all three states exposed rather than a two-way flip. **Dark is the primary design target:** `colorMode.fallback` is `'dark'`, but the default preference stays `'system'`, so a visitor whose OS reports light gets light.
- **Neutrals** are custom and warm, not shadcn's Stone preset.
  - *Dark:* a charcoal. Page `#141413`, text `#faf9f5`, borders `#30302e`, muted text `#c8c6bc`. Cards are three named presets (`--card-subtle`, `--card-standard`, `--card-raised`) with `--card` pointing at `standard` (`#1f1e1d`); to change how cards look, edit that one line.
  - *Light:* an eggshell. Page `#f7f2e9`, cards `#fcf9f4`, text `#141413`, borders `#ddd6c8`, muted text `#5f5d55` (5.9:1 on the page, 5.3:1 on the quiet surface).
  - *Section band* (`--band`): `#efe9dd` in light, a step darker than the eggshell, and `#0e0e0d` in dark, darker than the page so the cards on it stand out.
- **Accent:** amber, with real Tailwind v4 amber OKLCH values (`--primary`, `--accent`, `--ring`). Primary is amber-600 with amber-950 text in both modes. Small amber text on the light page uses `amber-700` (4.5:1 on the eggshell; a warmer page would need `amber-800`).
- **Hover colours** are orange in both modes. Chips and menu items use a deep brown-orange (`#7b3306`) with cream text (`#fef3c6`). Outline buttons fill with a brighter burnt orange (`#973c00`, same cream text) through `--button-hover`. Anything with muted text inside a hover fill needs its text to take the fill's hover colour too (see Contact).
- **Typography:** Inter from Google Fonts, loaded as a 400–700 variable range (one file for all weights, same download as four fixed weights), which allows in-between weights such as the hero headline's 650. `--font-sans` starts with Inter.
- **Shape:** shadcn's default `--radius: 0.625rem`. No reason found to deviate.

## Home

**Hero.** A large portrait with an oversized headline overlapping it, on a dark-first design.

- **Layout:** portrait anchored to one side, giant bold headline overlapping the figure, header above.
- **Portrait:** a full photo rather than a cutout. Its own background is near-black, so it is faded into the page with gradients and an edge mask instead of being masked out. Right-anchored on desktop so the headline overlaps the arm and shoulder, not the face. The hero is forced dark in every mode: the photo is dark and warm-lit and would fade into a light page, so in light mode it ends in a clean dark edge against the eggshell.
- **Headline:** "Engineer / Builder / Technologist" in Inter 650, line height 1.12, tracking `-0.04em`, size capped at 8.5rem on large screens. Each word turns the primary orange under a mouse pointer, and the headline keeps the arrow cursor.
- **Bottom fade:** from `md` up the dark fade covers 46% of the hero height and eases out in six steps, so the photo dissolves into the page. It ends on the page colour, which is also the "What I do" background, so the two meet without a seam. The photo frame stops three pixels short of the hero's bottom edge, because its last pixel row otherwise showed as a faint line.
- **Motion:** CSS only, no animation library. Scroll-driven animations (`animation-timeline: scroll()` / `view()`) are in Chrome 115, Safari 26 and Firefox 159 by default; older Firefox doesn't animate, so it is a progressive enhancement. Content must be fully visible with no animation, the rules sit behind `@supports (animation-timeline: scroll())`, and `prefers-reduced-motion` is honoured.
- **Fallback:** a more conservative hero, a dark single-accent layout with a framed portrait at lower right and the headline beside it, is the retreat if the overlapping headline gets out of hand.

**Below the hero.** "What I do" (three cards) sits on the plain page, and "What I've built" (three projects) sits on the tinted band, so the page runs hero, page, band, footer call to action. There is no hairline border on the band, because one under the hero broke the photo's fade; the footer's call to action brings its own top border. Sections have 64px of padding above the title (80px from `sm` up), and the same inside the band.

Other pages have no bands, because each is a single short section. If a page gains additional sections, give it bands then, alternating with the page colour as on Home and using the same `--band` token.

## Build notes

Gotchas found while building, kept so they aren't rediscovered.

- **Prerendering.** `routeRules: { '/**': { prerender: true } }` does not work: it marks routes prerenderable but never seeds the queue, so the build silently emits zero HTML files. Use `nitro.prerender` with an explicit seed route (`/`) plus `crawlLinks`.
- **Active nav link.** Routes are flat, so NuxtLink's prefix matching marks `/` active on every page. `SiteHeader.vue` uses an exact `route.path === to` test instead.
- **Dark variant.** `@nuxtjs/color-mode` defaults to `classSuffix: '-mode'`, which puts `dark-mode` on `<html>`. Tailwind's `@custom-variant dark (&:is(.dark *))` needs a bare `.dark`, so `colorMode.classSuffix` is `''`; without it no dark styles apply.
- **Theme toggle icon.** It must not depend on the resolved theme, which is unknowable while prerendering (it comes from localStorage or the OS). Both icons are rendered and CSS picks one from the `.dark` class, which the module's inline script applies before paint. The markup is identical on server and client, with no hydration mismatch, no `ClientOnly` and no layout shift.
- **Browser-only values.** The footer year and the years-of-experience figure (`useYearsOfExperience`, shared by About and the résumé page, with the start year in `resume.json`) use `useState` for the server value and update in `onMounted`, so they stay right without a rebuild each January and don't cause a hydration mismatch.
- **Hover styles.** Tailwind v4 gates `hover:` behind `@media (hover: hover)`, so they don't apply under touch emulation. Test hover in a desktop-width window.
- **Page content** was built with no shadcn components: plain Tailwind for the cards and tags, a shared `ProjectCard` with the project data in one file, and a Résumé page generated from one data file.

## shadcn-nuxt

**Prefer reka-ui primitives over `shadcn-vue add`.** `reka-ui` ships compiled, so using its primitives directly sidesteps the `@vue/compiler-sfc` `extends` problem entirely: no `add`, no `fix:shadcn-extends` run, no `as`/`asChild` warnings. shadcn's components are largely styled wrappers over these same primitives, so the cost of going direct is writing the classes yourself. Reach for `add` only when a component's styling is substantial enough to be worth inheriting. The nav menu and the theme toggle were built this way.

**Cost of the workaround.** Every `shadcn-vue add` needs a follow-up `pnpm run fix:shadcn-extends` (see the [README](README.md) for the full explanation: it's an architectural limitation of `@vue/compiler-sfc`, not a bug awaiting a fix upstream). Over the life of the site that is about 4–6 more `add` calls at most; in practice none have been needed since `Button`. The friction scales with the number of shadcn components, and a personal site needs very few, since most of the work is layout, typography and Tailwind utilities. That count is the number to weigh against any future proposal to re-platform.

**Second-order cost: the ignored props become undeclared.** `/* @vue-ignore */` tells the compiler to skip `extends PrimitiveProps`, so that base type's props, `as` and `asChild`, are never declared as runtime props. `Button.vue`'s template still references them, so every render logs two dev-only Vue warnings (stripped from production builds):

```
[Vue warn]: Property "as" was accessed during render but is not defined on instance.  at <Button as-child="">
[Vue warn]: Property "asChild" was accessed during render but is not defined on instance.
```

`<Button as-child>` still renders the correct markup, but only incidentally: the attributes fall through to `Primitive`, which declares those props itself. `withDefaults(..., { as: "button" })` is silently dead, since `as` is not a prop to default. Practical consequences:

- Prefer `buttonVariants()` on the element directly over `<Button as-child>`. It is shadcn's documented pattern for a link styled as a button, and it produces identical markup with no warnings. The Home call-to-action buttons do this.
- Expect the same for every future component whose props extend a reka-ui base type, which is most interactive ones.
- If it becomes noisy enough to matter, declare `as`/`asChild` explicitly in the generated component instead of inheriting them, at which point `fix:shadcn-extends` would need to stop patching that file.

## Decisions Log

Why things are the way they are. The current values live in the sections above.

**Foundations**

- **shadcn-nuxt, not Nuxt UI.** Chosen for code ownership (components copied into the repo, not hidden in `node_modules`) and to avoid two overlapping Tailwind and Reka UI systems.
- **Staying on shadcn-nuxt despite the `extends` friction.** Re-evaluated after hitting it: upstream treats `/* @vue-ignore */` as the prescribed remedy (Vue core emits it in the error itself, and related `vuejs/core` issues have sat open since 2023), so it won't resolve on its own. The cost is bounded, and Nuxt UI would sidestep it but forfeit the code-ownership property behind the original choice.
- **Theme toggle is tri-state, and dark is the design target, not a forced theme.**
- **Custom warm neutrals instead of the Stone preset,** which was only the starting point. The amber accent was kept; the hero photo needed no extra blending layer in dark mode.
- **Inter kept from `shadcn-vue init`,** which defaulted to it, in place of the system stack originally planned. It was imported but never applied until `--font-sans` pointed at it, so for a while every visitor saw their system font.

**Home**

- **Overlapping headline over a portrait, on dark,** with a conservative layout as the fallback. A nav-versus-hero conflict raised during design is closed: the header is a bar above the hero, so the four-link nav stands.
- **Headline in Inter 650, no display face.** A condensed face and Sora were tried and dropped; the same weight, spacing and size tweaks were applied to Inter instead.
- **Scroll motion is CSS only,** checked against browser support rather than assumed.
- **The hero stays dark in light mode, and a light fade was dropped.** A fade to the eggshell was tried. It needed extra bottom padding, washed out the buttons and looked worse than the clean edge of the dark hero against the light page. The translucent header looks greyer over the photo in light mode; that was reviewed and kept on purpose.
- **One band, on Home only.** A lighter dark-mode band flattened the cards, so it is darker than the page. The other pages' content doesn't warrant bands.
- **Tighter space above the Home section titles.** They had 96 to 128px, which read as dead space.

**Content and process**

- **Résumé page at `/resume`, linked from the footer, `noindex`.** Public content follows two rules: no phone number or location, and no team or usage figures or internal tool names. The text lives in one data file and the PDF and Word downloads are generated from it.
- **The footer call to action replaced the About page's own button,** which became redundant.
- **Generators live in `scripts/`** (see `scripts/README.md`): the résumé PDF, the Word file and the link-preview image. Regenerate the résumé files together with the page, and the image when the headline's look changes.
- **The link-preview image is redrawn when the headline's look changes,** so shared links match the site. Platforms refresh their cached copy on their own schedule, and the URL is not versioned.
- **Light mode reviewed on every page,** at desktop and phone widths. It found one bug: on Contact the value text stayed muted grey on the dark hover fill (1.37:1), so it now takes the row's hover colour (8.1:1).
- **Releases are tagged milestones, not every merge.** SemVer-style tags (`v1.0.0`) on `main`: major for a redesign, minor for a new page or feature, patch only when a fixed point is wanted. Changelog dates are ISO (`YYYY-MM-DD`), and each tag gets a GitHub Release. The steps are in the README's Release Process.

## Open items

- **Masonry Projects grid:** deferred. It needs real project imagery.
- **Route focus management:** nothing moves focus on navigation, so a keyboard user who follows a link lands back at the top of the page. Revisit if focus management is added site-wide.
