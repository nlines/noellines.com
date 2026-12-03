# Noel Lines dot Com

## Setup

This project uses [pnpm](https://pnpm.io), pinned via Corepack in [`package.json`](package.json).

If you don't have a Node.js version manager, install [fnm](https://github.com/Schniz/fnm) and hook it into your shell, then install Node:

```bash
fnm install --lts
fnm default lts-latest
```

Enable Corepack (ships with Node) so it uses the pinned pnpm version automatically:

```bash
corepack enable
```

Then install dependencies:

```bash
pnpm install
```

### UI

Components use [shadcn-nuxt](https://nuxt.com/modules/shadcn). It requires **Tailwind CSS** to be configured in the project first — shadcn-nuxt/shadcn-vue generate components as Tailwind utility classes, so there's no way to add it without Tailwind already in place.

**Adding a component:**

```bash
pnpm dlx shadcn-vue@latest add <component>
pnpm run fix:shadcn-extends
```

The second command is a required workaround, not optional cleanup: `@vue/compiler-sfc` fails to resolve `extends XxxProps` clauses in generated components with `[@vue/compiler-sfc] Failed to resolve extends base type`, because those prop types come from `reka-ui` through a large barrel re-export that its lightweight type resolver can't follow. This is a known, currently-unfixed upstream issue ([unovue/shadcn-vue#1504](https://github.com/unovue/shadcn-vue/issues/1504), [#207](https://github.com/unovue/shadcn-vue/issues/207)) — `reka-ui`, `shadcn-vue`, and `@vitejs/plugin-vue` are all already on their latest versions, so there's no version bump that resolves it. `scripts/fix-shadcn-extends.mjs` patches every generated component with the documented `/* @vue-ignore */` workaround; it's idempotent, so it's safe to run any time.

A `vue.compilerOptions.skipExtendsCheck` config option is suggested in [one comment on #1504](https://github.com/unovue/shadcn-vue/issues/1504#issuecomment-3551291421) — **tested and confirmed not to work.** It doesn't appear anywhere in `@vue/compiler-sfc`'s source/types, isn't found via GitHub code search across `vuejs/core` or any public repo, and adding it to `nuxt.config.ts` produced the identical build error, unchanged. Don't re-investigate it.

## Development Server

Start the development server on http://localhost:3000

```bash
pnpm run dev
```

## Production

Build the application for production:

```bash
pnpm run build
```

Locally preview production build:

```bash
pnpm run preview
```

Checkout the [deployment documentation](https://nuxt.com/docs/getting-started/deployment#presets) for more information.

## Scripts

Generators for files that are committed but made outside the Nuxt build (the résumé PDF and Word files, and the link-preview image) live in [`scripts/`](scripts/README.md), with instructions for re-running them.

## Design

Design decisions, the reasons behind them and the gotchas found while building are in [`ui-plan.md`](ui-plan.md).

## Commit Conventions

Commits in this project follow [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/):

```
<type>[optional scope]: <description>

[optional body]

[optional footer(s)]
```

Types: `feat` (new feature), `fix` (bug fix), `build`, `chore`, `ci`, `docs`, `style`, `refactor`, `perf`, `test`, `revert`.

A breaking change is marked one of two ways:

- Append `!` after the type/scope (e.g. `feat!:`) — the commit description itself is then used as the breaking-change description, and a `BREAKING CHANGE:` footer may be omitted.
- Add a `BREAKING CHANGE:` footer (or the synonymous `BREAKING-CHANGE:`), followed by a description.

Examples:

```
feat(auth): add magic-link login

fix: correct off-by-one error in pagination

docs: update setup instructions in README
```

Commit types hint at the size of a change, but this site is versioned at milestones rather than per commit; see the [Release Process](#release-process) below for what counts as a major, minor or patch version.

## Release Process

This project tracks changes in [CHANGELOG.md](CHANGELOG.md), following [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Changes land under `[Unreleased]` as they're made, and each release gets a git tag and a GitHub Release.

### What gets a version

Versions mark milestones, not every merge. They follow [Semantic Versioning](https://semver.org/) as a naming convention (a personal site has no API to break):

- **Major** (`v2.0.0`): a redesign or a structural overhaul of the site.
- **Minor** (`v1.1.0`): a new page, section or feature.
- **Patch** (`v1.0.1`): only when a fixed point is wanted after a round of small fixes. It's fine to skip these.

### Cutting a release

Releases go through a normal pull request, so `main` stays protected and the site builds like any other change.

1. On a branch from `main`, bump `version` in `package.json`.
2. In `CHANGELOG.md`, rename `[Unreleased]` to `[<version>] - <YYYY-MM-DD>` (ISO date) and add a fresh empty `[Unreleased]` section above it.
3. Update the links at the bottom of `CHANGELOG.md`: point `[Unreleased]` at `compare/v<version>...HEAD`, and add a `[<version>]` link to `releases/tag/v<version>` (or a `compare/v<previous>...v<version>` link once there is a previous tag).
4. Open the pull request as `chore(release): v<version>` and merge it.
5. Sync `main`, then tag **the merge commit** with an annotated tag and push it:
   ```bash
   git checkout main && git pull --ff-only
   git tag -a v<version> -m "v<version>"
   git push origin v<version>
   ```
6. Publish a GitHub Release from the tag, with that version's changelog section as the notes. Use the GitHub web UI (**Releases > Draft a new release**, choose the tag, paste the notes, **Publish release**) or the CLI:
   ```bash
   gh release create v<version> --title "v<version>" --notes-file <file-with-the-changelog-section>
   ```

### Going back to a release

`git checkout v<version>` rebuilds the site as it was at that tag. To compare milestones, use `git diff v1.0.0..v2.0.0` or GitHub's compare view.
