/**
 * Sets a page's title for the browser tab and for link previews.
 *
 * `title` goes through the site-wide `%s · Noel Lines` template for the tab.
 * Preview tags don't apply the template, so the full text is written out for
 * them. Home sets its own title in pages/index.vue.
 */
export function usePageTitle(title: string) {
  const full = `${title} · Noel Lines`

  useSeoMeta({
    title,
    ogTitle: full,
    twitterTitle: full,
  })
}
