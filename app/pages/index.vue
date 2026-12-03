<script setup lang="ts">
// Home gets the full tagline as its whole title; the site-wide
// `%s · Noel Lines` template would turn it into "…· Noel Lines".
useHead({
  title: 'Noel Lines - Engineer, Builder, Technologist',
  titleTemplate: '%s',
})

// Each title is a verb phrase that completes the "What I do" heading, followed
// by a short assertive statement and one line of proof. Kept general, with no
// internal tool names and no team or usage figures.
const highlights = [
  {
    title: 'Build the foundations.',
    body: 'Applications and platforms that engineering teams rely on. Infrastructure as code, shared pipelines and developer tooling, secure by design.',
  },
  {
    title: 'Put AI to work.',
    body: 'Agentic AI that does real engineering work. Review, remediation and repository readiness, built into the pipelines engineers already use.',
  },
  {
    title: 'Modernize without the drama.',
    body: 'Legacy applications, modernized in steps. The business keeps running the whole way.',
  },
]

// The three projects marked `featured` in app/utils/projects.ts, most recent first.
const featuredProjects = projects.filter(project => project.featured)
</script>

<template>
  <HomeHero />

  <!-- Below the hero: three outcome cards on the page, then a teaser of three
       projects on a tinted band. The closing call to action lives in the site
       footer. The page also needs this height for the hero's scroll-driven
       motion. -->
  <section class="mx-auto w-full max-w-6xl px-6 pt-16 pb-20 sm:pt-20 sm:pb-24">
    <div class="flex items-baseline justify-between gap-4">
      <h2 class="text-sm font-medium tracking-widest text-muted-foreground uppercase">
        What I do
      </h2>
      <!-- About comes after Projects in the nav, and nothing else on Home links
           to it, so point to it from here. -->
      <NuxtLink
        to="/about"
        class="rounded-sm text-sm font-medium text-amber-700 underline-offset-4 hover:underline focus-visible:ring-2 focus-visible:ring-ring focus-visible:outline-none dark:text-primary"
      >
        More about me
      </NuxtLink>
    </div>

    <!-- From `md` up each card spans two rows of the list's grid (title, then
         body) and inherits them as a subgrid, so the bodies line up across
         cards even when one title wraps onto two lines. -->
    <ul class="mt-8 grid gap-4 md:grid-cols-3 md:gap-y-0">
      <li
        v-for="item in highlights"
        :key="item.title"
        class="rounded-lg border border-border bg-card p-6 md:row-span-2 md:grid md:grid-rows-subgrid"
      >
        <h3 class="text-2xl leading-tight font-bold tracking-tight text-balance text-amber-700 dark:text-primary">
          {{ item.title }}
        </h3>
        <p class="mt-3 text-muted-foreground">
          {{ item.body }}
        </p>
      </li>
    </ul>
  </section>

  <section class="bg-band">
    <div class="mx-auto w-full max-w-6xl px-6 py-16 sm:py-20">
      <div class="flex items-baseline justify-between gap-4">
        <h2 class="text-sm font-medium tracking-widest text-muted-foreground uppercase">
          What I've built
        </h2>
        <NuxtLink
          to="/projects"
          class="rounded-sm text-sm font-medium text-amber-700 underline-offset-4 hover:underline focus-visible:ring-2 focus-visible:ring-ring focus-visible:outline-none dark:text-primary"
        >
          See all projects
        </NuxtLink>
      </div>

      <ul class="mt-8 grid gap-4 md:grid-cols-3">
        <li v-for="project in featuredProjects" :key="project.title">
          <ProjectCard :project="project" />
        </li>
      </ul>
    </div>
  </section>
</template>
