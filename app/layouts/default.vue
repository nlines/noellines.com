<template>
  <div class="flex min-h-svh flex-col bg-background text-foreground">
    <SiteHeader />

    <!-- No width constraint: each page owns its container, so a page can go
         full-bleed, as the hero does. -->
    <main class="flex-1">
      <slot />
    </main>

    <SiteFooter />
  </div>
</template>
