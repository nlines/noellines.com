# AGENTS.md

Project guide for coding agents (and people). `CLAUDE.md` imports this file, so this is the one place to edit.

noellines.com is a personal portfolio: Home, About, Projects, Contact and Résumé pages, prerendered as a static site and deployed on Vercel. This repository is public.

## Stack

- Nuxt 4, with app code under `app/` (not the repo root).
- Tailwind CSS v4 and [shadcn-nuxt](https://nuxt.com/modules/shadcn). Only `Button` is in use. Component source lives in `app/components/ui`.
- `@nuxtjs/color-mode` for the light, dark and system theme. Dark is the primary design target.
- Inter from Google Fonts, as a 400–700 variable range.
- pnpm, pinned through Corepack in `package.json`. Don't use npm or yarn.

## Commands

```bash
pnpm install          # also runs `nuxt prepare`
pnpm run dev          # http://localhost:3000
pnpm run build        # production build; run it before opening a PR
pnpm run preview      # serve the production build
```

There is no test suite or linter. `pnpm run build` is the check, plus looking at the pages in light and dark.

Adding a shadcn component is a two-step job, and the second step is required:

```bash
pnpm dlx shadcn-vue@latest add <component>
pnpm run fix:shadcn-extends
```

The README explains why. Don't re-investigate the `skipExtendsCheck` option, which was tested and does not work.

## Where things live

- `app/pages`, `app/components`, `app/layouts`, `app/composables`: the usual Nuxt layout.
- `app/utils/projects.ts`: the project list, shared by the Projects page and the Home teaser.
- `app/utils/contacts.ts`: the contact links.
- `app/data/resume.json`: the résumé text. The `/resume` page renders it, and the PDF and Word downloads are generated from it.
- `app/assets/css/tailwind.css`: all colour tokens, light and dark, including the card presets and `--button-hover`. Change colours here, not in components.
- `ui-plan.md`: design decisions and build notes (theme, hero, Home layout, shadcn trade-offs), with a Decisions Log. Update it when a design decision is made.
- `scripts/`: generators for the résumé PDF and Word files and the link-preview image. See `scripts/README.md`.

## Conventions

- **Commits** follow [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/). See the README for types and breaking changes.
- **Don't add `Co-Authored-By` trailers** or any other AI attribution to commits or PR text.
- **Ask before committing.** Show what will be committed and get a yes first. Pushing and opening a PR are separate asks.
- **Branches and PRs**: work on a branch off `main`, open a PR, and squash-merge. Never commit straight to `main`.
- **Changelog**: user-visible changes go under `[Unreleased]` in `CHANGELOG.md`, in plain language for a visitor or reader, not a diary of how the work went. It is one end-state list grouped by bold labels, so describe how the site is, not each step. Dates are ISO (`YYYY-MM-DD`).
- **Hover styles**: Tailwind gates `hover:` behind `@media (hover: hover)`, so they don't apply under touch emulation. Test hover in a desktop-width window.
- **Browser-only values** (a year, an age figure) must not differ between server render and hydration. Use `useState` with an `onMounted` update, as `SiteFooter.vue` and `useYearsOfExperience.ts` do.
- **Contrast**: check text and background contrast in both themes when changing a colour. Light-mode hover states are the usual place for a miss.

## Public content

The repository and the site are public, so keep these out of code, comments, docs, commit messages and PR text:

- Employer product names and client names. Projects are described generically.
- Credentials, tokens and personal contact details beyond what the Contact page already shows. The public email is the `contact@noellines.com` alias, never a personal address.
- Names of other sites used for design inspiration.

## Generated files

These are committed but not made by the Nuxt build, and they go stale if their source changes:

- `public/downloads/noel-lines-resume.pdf` and `.docx`: regenerate with the scripts whenever `app/data/resume.json` or the résumé page's print styles change, and regenerate all three together. The summary's years-of-experience figure is fixed when they are generated, so regenerate them each January too.
- `public/images/og-image.jpg`: regenerate when the hero headline's look changes.

## Releases

Versions mark milestones, not every merge: major for a redesign, minor for a new page or feature, patch only when a fixed point is wanted. A release goes through its own PR (`chore(release): v<version>`) that bumps `package.json` and turns `[Unreleased]` into a dated version. Then the merge commit gets an annotated `v<version>` tag, and a GitHub Release is published from it. Pushing a tag and publishing a release are outward-facing, so wait for an explicit go-ahead. The full steps are in the README's Release Process section.
