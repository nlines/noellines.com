// https://nuxt.com/docs/api/configuration/nuxt-config
import tailwindcss from '@tailwindcss/vite'

export default defineNuxtConfig({
  css: ['~/assets/css/tailwind.css'],
  devtools: { enabled: true },

  app: {
    head: {
      titleTemplate: '%s · Noel Lines',
      link: [
        { rel: 'icon', type: 'image/svg+xml', href: '/favicon.svg' },
        // Fallback for browsers without SVG favicon support (and for tools
        // that request /favicon.ico directly).
        { rel: 'icon', href: '/favicon.ico', sizes: '48x48' },
        { rel: 'apple-touch-icon', href: '/apple-touch-icon.png' },
      ],
    },
  },

  nitro: {
    prerender: {
      // '/' seeds the crawl and the pages link to each other, so every route is
      // found. A wildcard route rule doesn't work: it marks routes prerenderable
      // but never seeds the queue, so nothing is built.
      routes: ['/'],
      crawlLinks: true,
    },
  },

  routeRules: {
    // Keep the résumé downloads out of search results. Files have no HTML head
    // for a robots meta tag, so use a header. The /resume page uses a meta tag.
    '/downloads/**': { headers: { 'X-Robots-Tag': 'noindex, nofollow' } },
  },

  vite: {
    plugins: [tailwindcss()],
  },

  modules: ['shadcn-nuxt', '@nuxtjs/color-mode'],

  colorMode: {
    // The module defaults to classSuffix '-mode', which would put `dark-mode` on
    // <html>. Tailwind's dark variant needs a bare `.dark`.
    classSuffix: '',
    preference: 'system',
    fallback: 'dark',
  },

  shadcn: {
    prefix: '',
    componentDir: '@/components/ui',
  },
});