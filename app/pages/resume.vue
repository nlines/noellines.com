<script setup lang="ts">
import data from '~/data/resume.json'
import { buttonVariants } from '@/components/ui/button'

// The résumé text lives in app/data/resume.json. This page renders it, and the
// PDF and Word downloads in public/downloads/ are generated from the same file, so
// the three stay in step as long as they are regenerated together.
interface Job {
  role: string
  company: string
  period: string
  bullets?: string[]
  groups?: { heading: string, bullets: string[] }[]
}

const resume = data as typeof data & { experience: Job[] }

usePageTitle('Résumé')

// Kept out of search results: the page and its downloads are for people who
// are sent the link (the downloads are also marked noindex in nuxt.config.ts).
useHead({ meta: [{ name: 'robots', content: 'noindex' }] })

const pdfUrl = '/downloads/noel-lines-resume.pdf'
const docxUrl = '/downloads/noel-lines-resume.docx'
</script>

<template>
  <section class="resume-doc mx-auto w-full max-w-3xl px-6 py-16 sm:py-24">
    <header>
      <h1 class="text-3xl font-bold tracking-tight sm:text-4xl">
        {{ resume.name }}
      </h1>
      <p class="mt-2 text-lg text-muted-foreground">
        {{ resume.headline }}
      </p>
      <p class="mt-3 flex flex-wrap gap-x-2 text-sm text-muted-foreground">
        <template v-for="(item, i) in resume.contact" :key="item.label">
          <span v-if="i > 0" aria-hidden="true">·</span>
          <a
            :href="item.href"
            class="underline underline-offset-4 hover:text-foreground"
            :target="isExternal(item.href) ? '_blank' : undefined"
            :rel="isExternal(item.href) ? 'noopener noreferrer' : undefined"
          >{{ item.value }}</a>
        </template>
      </p>

      <div class="mt-8 flex flex-wrap gap-3 print:hidden">
        <a :href="pdfUrl" download :class="buttonVariants()">
          Download PDF
        </a>
        <a :href="docxUrl" download :class="buttonVariants({ variant: 'outline' })">
          Download Word (.docx)
        </a>
      </div>
    </header>

    <h2 class="resume-heading">
      Summary
    </h2>
    <p class="mt-4 text-muted-foreground">
      {{ resume.summary }}
    </p>

    <h2 class="resume-heading">
      Experience
    </h2>
    <div class="mt-4 flex flex-col gap-8">
      <article v-for="job in resume.experience" :key="job.company">
        <h3 class="text-lg font-semibold tracking-tight">
          {{ job.role }} — {{ job.company }}
        </h3>
        <p class="text-sm text-muted-foreground">
          {{ job.period }}
        </p>

        <ul v-if="job.bullets" class="resume-list">
          <li v-for="bullet in job.bullets" :key="bullet">
            {{ bullet }}
          </li>
        </ul>

        <div v-for="group in job.groups" :key="group.heading" class="mt-4">
          <h4 class="font-medium">
            {{ group.heading }}
          </h4>
          <ul class="resume-list">
            <li v-for="bullet in group.bullets" :key="bullet">
              {{ bullet }}
            </li>
          </ul>
        </div>
      </article>
    </div>

    <h2 class="resume-heading">
      Skills
    </h2>
    <ul class="mt-4 flex flex-col gap-2 text-muted-foreground">
      <li v-for="skill in resume.skills" :key="skill.label">
        <span class="font-medium text-foreground">{{ skill.label }}:</span>
        {{ skill.items }}
      </li>
    </ul>

    <h2 class="resume-heading">
      Education
    </h2>
    <ul class="mt-4 flex flex-col gap-2 text-muted-foreground">
      <li v-for="item in resume.education" :key="item.degree">
        <span class="font-medium text-foreground">{{ item.degree }}</span>
        {{ item.detail }}
      </li>
    </ul>
  </section>
</template>

<style>
.resume-heading {
  margin-top: 3rem;
  font-size: 0.875rem;
  font-weight: 500;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--muted-foreground);
}

.resume-list {
  margin-top: 0.75rem;
  padding-left: 1.25rem;
  list-style: disc;
  color: var(--muted-foreground);
}

.resume-list li + li {
  margin-top: 0.5rem;
}

/* Printing (and the PDF, which is printed from this page): drop the site
   header and footer, and use dark text on white whichever theme is showing,
   since dark mode's light text would vanish on paper. */
@media print {
  @page {
    margin: 14mm 16mm;
  }

  header.sticky,
  footer {
    display: none !important;
  }

  /* The page behind the résumé is dark when the site is in dark mode, so make
     it white too, or the dark text would print on a dark sheet. */
  html,
  body,
  #__nuxt,
  #__nuxt > div {
    background: #fff !important;
  }

  .resume-doc {
    padding: 0 !important;
    max-width: none !important;
  }

  .resume-doc,
  .resume-doc * {
    color: #111 !important;
    background: transparent !important;
  }

  .resume-doc a {
    text-decoration: none !important;
  }

  .resume-heading {
    margin-top: 1.5rem;
    border-bottom: 1px solid #999;
    padding-bottom: 0.25rem;
  }

  /* Paper size: compact enough for about two pages. */
  .resume-doc {
    font-size: 9.5pt !important;
    line-height: 1.35 !important;
  }

  .resume-doc h1 {
    font-size: 20pt !important;
  }

  .resume-doc h3 {
    font-size: 11pt !important;
    margin-top: 0.5rem;
  }

  .resume-doc .resume-list {
    margin-top: 0.3rem;
  }

  .resume-doc .resume-list li + li {
    margin-top: 0.2rem;
  }

  .resume-heading {
    font-size: 8.5pt !important;
  }

  /* Keep a heading with the text that follows it, and don't split a bullet. */
  .resume-doc h2,
  .resume-doc h3,
  .resume-doc h4 {
    break-after: avoid;
  }

  .resume-doc li {
    break-inside: avoid;
  }
}
</style>
