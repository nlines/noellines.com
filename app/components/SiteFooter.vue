<script setup lang="ts">
import { buttonVariants } from '@/components/ui/button'

// The page is prerendered, so the HTML carries the year of the build. `useState`
// hands that same value to the browser, so hydration sees no difference, and
// `onMounted` then swaps in the visitor's current year. A build from last year
// therefore shows the right year from 1 January, with no hydration mismatch.
// This is the same pattern as the years-of-experience figure on the About page.
const currentYear = () => new Date().getFullYear()
const year = useState('footer-year', currentYear)
onMounted(() => {
  year.value = currentYear()
})

// `contacts` comes from app/utils/contacts.ts.
const email = contacts.find(c => c.label === 'Email')
const linkedin = contacts.find(c => c.label === 'LinkedIn')
</script>

<template>
  <footer>
    <!-- A closing call to action on every page. Text and buttons sit side by
         side only from `lg`: with three buttons, `md` is too narrow to hold
         them on one row beside the text, so they wrapped onto a second row. -->
    <div class="border-t border-border bg-card/50">
      <div class="mx-auto flex w-full max-w-6xl flex-col gap-8 px-6 py-16 sm:py-20 lg:flex-row lg:items-center lg:justify-between">
        <div>
          <h2 class="text-2xl font-bold tracking-tight sm:text-3xl">
            Get in touch
          </h2>
          <p class="mt-2 text-muted-foreground">
            Reach me by email or on LinkedIn, or take a look at my résumé.
          </p>
        </div>

        <div class="flex flex-wrap gap-3 lg:shrink-0">
          <a v-if="email" :href="email.href" :class="buttonVariants()">
            Email me
          </a>
          <a
            v-if="linkedin"
            :href="linkedin.href"
            target="_blank"
            rel="noopener noreferrer"
            :class="buttonVariants({ variant: 'outline' })"
          >
            LinkedIn
            <span class="sr-only">(opens in a new tab)</span>
          </a>
          <NuxtLink to="/resume" :class="buttonVariants({ variant: 'outline' })">
            Résumé
          </NuxtLink>
        </div>
      </div>
    </div>

    <div class="border-t border-border">
      <div class="mx-auto flex w-full max-w-6xl flex-col gap-2 px-6 py-8 text-sm text-muted-foreground sm:flex-row sm:items-center sm:justify-between">
        <p>&copy; {{ year }} Noel Lines</p>
        <p>Built with Nuxt and Tailwind CSS.</p>
      </div>
    </div>
  </footer>
</template>
