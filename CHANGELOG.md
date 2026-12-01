# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- `version` field in `package.json`, starting at `0.1.0`.
- `packageManager` field in `package.json`, pinning pnpm via Corepack.
- This changelog.
- Tailwind CSS v4, wired in via `@tailwindcss/vite`.
- [shadcn-nuxt](https://nuxt.com/modules/shadcn) component library, initialised with the Stone base colour and an Amber accent; `Button` added as the first component.
- `fix:shadcn-extends` script, working around a `@vue/compiler-sfc` limitation that stops generated shadcn components from compiling.
- `ui-plan.md`, recording UI framework, theme and navigation decisions alongside a phased build-out plan.
- Home, About, Projects and Contact pages, with placeholder content and a shared default layout.
- Site header with a sticky four-link nav that collapses to a hamburger menu on small screens, plus a site footer.
- Per-page titles via a `%s · Noel Lines` template.
- Escape now closes the small-screen nav menu, returning focus to the menu button.
- Tri-state theme toggle (light / dark / system) in the site header, backed by [`@nuxtjs/color-mode`](https://github.com/nuxt-modules/color-mode). The chosen preference persists, and the theme is applied before first paint so there is no flash.
- Home hero: a full-bleed portrait with a large "Engineer / Builder / Technologist" headline overlapping it, always dark. The portrait ships in three responsive sizes, and its scroll motion is CSS only (scroll-driven animations), skipped under `prefers-reduced-motion` and in browsers that lack support.
- Site icon: a black square with "NL" in the site's amber accent, as an SVG favicon with `.ico` and Apple touch icon fallbacks, replacing the default Nuxt icon.
- Home page tab title reads "Noel Lines - Engineer, Builder, Technologist"; the other pages keep the `%s · Noel Lines` template.
- Open Graph and Twitter card tags with a 1200×627 portrait card, so shared links (LinkedIn, Slack, X) unfurl with an image, title and description.
- Per-page titles in link previews: About, Projects and Contact now share as "About · Noel Lines" and so on, matching their browser tabs, through a `usePageTitle` composable.
- About page: first real content, a short bio, a five-step career timeline, a core-tools list and a contact link, replacing the placeholder copy.
- Contact page: real email, GitHub and LinkedIn links in place of the placeholders. Web links open in a new tab, with a screen-reader note, while the email link does not.
- Home: a "What I do" section of three cards and a closing "Get in touch" band with email and LinkedIn buttons, replacing the placeholder section.
- Projects page: ten projects, most recent first, each with a period, a short summary and tech tags, described generically with no employer product names. The project data lives in one file and a shared card draws both this page and a three-project "What I've built" teaser on Home.
- About page core tools: fourteen tools in alphabetical order, each with a tooltip describing the tool. The chips are focusable, so keyboard and screen-reader users get the descriptions too.
- Résumé page at `/resume`, linked from the site footer rather than the header nav: the résumé as a readable page with "Download PDF" and "Word (.docx)" buttons, trimmed to the same rules as the rest of the site (no phone number, location, team or usage figures, or internal tool names). The text lives in one data file; the PDF and Word files in `public/downloads/` (lower-case names) are generated from it. The page carries a robots `noindex` tag, and the downloads a `noindex` header, so they stay out of search results.
- The closing "Get in touch" band moved from Home into the site footer, so it appears on every page, and gained a "Résumé" button beside Email and LinkedIn.

### Changed

- `README.md` setup instructions to reflect the project's actual toolchain (fnm for Node, Corepack-pinned pnpm) instead of generic yarn/npm/pnpm boilerplate.
- Upgraded Nuxt 3 to Nuxt 4; app code now lives under `app/`.
- Bumped `@nuxt/devtools` off a stale `^1.0.3` pin that pulled a second major version of Vite into the dependency tree.
- All four routes are now prerendered, via a seeded `nitro.prerender` crawl rather than a single route rule.
- Dark mode uses the same amber accent as light mode. It previously used a lighter shade from further up Tailwind's amber ramp, which also reads noticeably more yellow, since the ramp shifts hue as it lightens.
- About page: the years-of-experience figure is calculated from a start year instead of being typed in, and it corrects itself in the visitor's browser each January, even before the site is rebuilt. The last career-path step is now dated 2026.
- Home "What I do" cards reworded to be punchier: the first now covers applications as well as platforms, the AI card is widened from security to agentic AI in general, and the third says "legacy applications".
- Link previews: a fuller site description of about 150 characters, up from 60, and an author tag, after LinkedIn's Post Inspector flagged the short description and the missing author.
- Header nav order is now Home, Projects, About, Contact, putting the work ahead of the story. About stays reachable from Home through a new "More about me" link beside the "What I do" heading.
- Dark theme neutrals moved from the Stone preset to a warmer charcoal: a lighter page background, firmer borders and lighter muted text, with the amber accent unchanged. Card backgrounds are three named presets (`--card-subtle`, `--card-standard`, `--card-raised`) in `tailwind.css`, and `--card` points at one of them, so changing how cards look is a one-line edit.
- Light theme neutrals moved from the Stone preset to a warm eggshell: a cream page background with slightly lighter cards, warm greys for surfaces and borders, and darker body text for better contrast. The hover colour on the About chips and menu items is now the same deep brown-orange in both themes instead of yellow, and the outline buttons (LinkedIn, Résumé, Get in touch) fill with a burnt orange on hover in both themes. Header nav links turn orange on hover.
- Résumé headline now includes Application Development, and the Word download button reads "Download Word (.docx)". The PDF and Word downloads are regenerated to match.
- Home hero headline: each word (Engineer, Builder, Technologist) turns the primary orange under a mouse pointer. The headline is set in a lighter weight (650) with more line spacing, so the descender of the "g" has room. The headline keeps the arrow cursor rather than the text I-beam. On large screens it is capped a little smaller.
- About page: removed the "Get in touch" button at the bottom, since the site footer now carries the same call to action on every page.
- Link-preview image (`og-image.jpg`) redrawn with the headline in Inter at the new weight and spacing, so shared links match the site.

### Fixed

- Home hero portrait no longer crops out the face at the narrow end of the tablet breakpoint (about 768px wide); its horizontal position is now computed from the hero's size instead of being fixed.
- Header and footer content now line up with the hero and the Home sections on wide screens. They used a narrower width, so the logo sat about 64px in from the headline.
- Printing or saving the résumé as a PDF from dark mode no longer produces a dark page: the page behind the résumé is now white in print.
- The site now renders in Inter, as intended. The font was imported but never applied, so visitors saw their system font instead. The résumé PDF is regenerated to match.

[Unreleased]: https://github.com/nlines/noellines.com/compare/main...HEAD
