# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [1.0.0] - 2027-01-01

### Added

**Pages and navigation**

- Home, About, Projects, Contact and Résumé pages, prerendered as a static site, each with its own title in the browser tab and in link previews.
- A sticky header with four links (Home, Projects, About, Contact) that collapses into a menu on small screens, where Escape closes it and returns focus to the menu button.
- A closing "Get in touch" call to action in the footer of every page, with Email, LinkedIn and Résumé buttons. The © year in the footer corrects itself in the visitor's browser, so it is right from 1 January even before the next deploy.

**Home**

- A full-bleed dark hero: the portrait with a large "Engineer / Builder / Technologist" headline overlapping it. Each word turns the primary orange under a mouse pointer. The portrait ships in three sizes and keeps the face in view across screen sizes, and its scroll motion is CSS only, skipped under reduced motion and in browsers without support.
- A "What I do" section of three cards, and a "What I've built" teaser of three projects on a tinted band. The hero's photo fades into the page over a longer, smoother gradient.

**About**

- A short bio, a five-step career timeline, and a list of core tools whose chips show a description on hover or keyboard focus. The years-of-experience figure is calculated from a start year and corrects itself in the visitor's browser each January.

**Projects**

- A list of projects, most recent first, each with a period, a short summary and tech tags, described generically with no employer product names. The data lives in one file, shared by this page and the Home teaser.

**Contact**

- Email, GitHub and LinkedIn links. Web links open in a new tab with a screen-reader note.

**Résumé**

- A readable résumé at `/resume`, linked from the footer, with PDF and Word downloads. The text lives in one data file and both downloads are generated from it. The years of experience in its summary match the About page. The page and the downloads are kept out of search results, and the page prints on white even from dark mode.

**Look and feel**

- A light, dark or system theme, chosen with a toggle in the header. The choice persists and is applied before first paint, so there is no flash. Dark is the primary design target.
- Warm neutrals in both themes: a charcoal for dark and an eggshell for light, with an amber accent and orange hover colours. Card backgrounds in dark mode are three named presets in `tailwind.css`, so changing how cards look is a one-line edit.
- Inter as the site font, loaded as a 400–700 variable range.
- An "NL" site icon as an SVG favicon, with `.ico` and Apple touch icon fallbacks.

**Sharing**

- Open Graph and Twitter card tags with a 1200×627 portrait card, a description of about 150 characters and an author tag, so shared links on LinkedIn, Slack and X show an image, title and description.

**Project setup**

- Nuxt 4 (app code under `app/`), Tailwind CSS v4 and [shadcn-nuxt](https://nuxt.com/modules/shadcn) with `Button` as the first component, plus a `fix:shadcn-extends` script that works around a `@vue/compiler-sfc` limitation.
- pnpm pinned through Corepack, and a README with setup, commit conventions and the release process.
- Generators in `scripts/` for the résumé PDF and Word files and the link-preview image, so they can be re-run from the repo.
- `AGENTS.md`, a project guide for coding agents and people (stack, commands, conventions, what stays out of a public repo), with a `CLAUDE.md` that imports it.
- `ui-plan.md`, recording the design decisions and build notes.

[Unreleased]: https://github.com/nlines/noellines.com/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/nlines/noellines.com/releases/tag/v1.0.0
