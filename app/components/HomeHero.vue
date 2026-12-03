<script setup lang="ts">
import { buttonVariants } from '@/components/ui/button'
</script>

<template>
  <!-- Always dark, in either theme: `.dark` on the section re-resolves the
       colour tokens inside it to the dark palette. The portrait is dark and
       would fade into a light page. -->
  <section
    class="dark relative isolate flex min-h-[calc(100svh-4rem)] flex-col justify-end overflow-hidden bg-background text-foreground"
  >
    <!-- Portrait. Its own background is near the page colour, so gradients fade
         it in rather than masking it out. Right-anchored on desktop so the
         headline overlaps the arm and shoulder, not the face. -->
    <div class="absolute inset-0 -z-10">
      <!-- Only the <img> moves on scroll. The gradients below stay put so the
           bottom fade stays at the section edge. The edge masks sit on this
           static wrapper, because a mask on a transformed element leaves a
           faint line. From `md` the frame stops 3px short of the bottom so the
           photo's last pixel row can't show as a line under the strip below. -->
      <div
        class="hero-frame absolute top-0 right-0 h-[80%] w-full max-md:[mask-image:linear-gradient(to_bottom,black_55%,transparent)] md:h-[calc(100%-3px)] md:w-[78%] md:[mask-image:linear-gradient(to_right,transparent,rgb(0_0_0/.5)_9%,rgb(0_0_0/.8)_22%,black_42%)]"
      >
        <img
          src="/images/hero-portrait-1200.jpg"
          srcset="
            /images/hero-portrait-800.jpg   800w,
            /images/hero-portrait-1200.jpg 1200w,
            /images/hero-portrait-2000.jpg 2000w
          "
          sizes="(min-width: 768px) 78vw, 100vw"
          width="2000"
          height="1333"
          alt="Portrait of Noel Lines smiling, one arm stretched out to the side, in a dimly lit workshop with warm orange lighting."
          fetchpriority="high"
          decoding="async"
          class="hero-photo size-full object-cover object-[50%_18%] md:object-[0%_20%]"
        >
      </div>

      <!-- Below `md` the photo stops short of the bottom, so it is masked to
           transparent (wrapper classes) instead of relying on a section
           gradient. From `md` it covers the right 78% and the wrapper mask fades
           it in from its left edge. The left gradient keeps the headline
           legible. The bottom fade hands off to the next section and is held
           back on the left, so the lit PC case at the photo's bottom-left stays
           in frame (the photo is anchored left for the same reason). -->
      <div class="absolute inset-0 bg-gradient-to-r from-background via-background/15 via-25% to-transparent to-48% max-md:hidden" />
      <div class="absolute inset-x-0 bottom-0 h-2/5 bg-gradient-to-t from-background via-background/80 to-transparent md:h-[46%] md:bg-[linear-gradient(to_top,var(--background)_0%,color-mix(in_oklab,var(--background)_92%,transparent)_14%,color-mix(in_oklab,var(--background)_72%,transparent)_32%,color-mix(in_oklab,var(--background)_42%,transparent)_52%,color-mix(in_oklab,var(--background)_16%,transparent)_76%,transparent_100%)] md:[mask-image:linear-gradient(to_right,transparent_10%,black_50%)]" />

      <!-- Solid strip over the last pixels: where the transformed photo meets
           the section's overflow clip, a one-pixel line can show through even
           an opaque gradient. -->
      <div class="absolute inset-x-0 bottom-0 h-[3px] bg-background" />
    </div>

    <div class="mx-auto flex w-full max-w-6xl flex-col gap-6 px-6 pt-[52svh] pb-12 md:pt-24 md:pb-20">
      <p class="text-sm font-medium tracking-widest text-primary uppercase">
        Hello, I'm Noel Lines
      </p>

      <!-- Each role on its own line. `w-fit` limits the hover area to the word,
           and `cursor-default` keeps the arrow instead of the text I-beam. -->
      <h1 class="hero-headline cursor-default text-[clamp(3.25rem,11.5vw,8.5rem)] leading-[1.12] font-[650] tracking-[-0.04em] text-balance">
        <span class="block w-fit transition-colors duration-200 hover:text-primary">Engineer</span>
        <span class="block w-fit transition-colors duration-200 hover:text-primary">Builder</span>
        <span class="block w-fit transition-colors duration-200 hover:text-primary">Technologist</span>
      </h1>

      <div class="flex flex-wrap gap-3 pt-2">
        <NuxtLink to="/projects" :class="buttonVariants()">
          View projects
        </NuxtLink>
        <NuxtLink to="/contact" :class="buttonVariants({ variant: 'outline' })">
          Get in touch
        </NuxtLink>
      </div>
    </div>
  </section>
</template>

<style scoped>
/* Scroll motion is a progressive enhancement: without support, or with reduced
   motion, none of it applies. Nothing is hidden, so content never depends on it. */
@media (prefers-reduced-motion: no-preference) {
  @supports (animation-timeline: scroll()) {
    .hero-photo {
      animation: hero-photo-drift linear both;
      /* shorthand resets animation-timeline, so it has to come after */
      animation-timeline: scroll(root);
      animation-range: 0 100svh;
    }

    .hero-headline {
      animation: hero-headline-lift linear both;
      animation-timeline: scroll(root);
      animation-range: 0 100svh;
    }
  }
}

/* From `md` the photo is height-bound, so how much of the face survives
   depends on the aspect ratio, and a fixed object-position cuts it off on tall
   narrow screens. Compute the offset from the box instead: aim the face (about
   53% across the photo) at 62% across the box, leaving no gap at either edge.
   Wide screens clamp back to 0, the left anchor. The `object-[0%_20%]` utility
   is the fallback without container query units. */
@media (min-width: 768px) {
  @supports (width: 1cqw) {
    .hero-frame {
      container-type: size;
    }

    .hero-photo {
      object-position:
        clamp(
          min(0px, 100cqw - 150cqh),
          62cqw - 0.53 * max(100cqw, 150cqh),
          0px
        )
        20%;
    }
  }
}

/* The photo drifts down slowly while the headline lifts faster, so the overlap
   shifts on scroll. */
@keyframes hero-photo-drift {
  to {
    transform: translateY(9%) scale(1.07);
  }
}

@keyframes hero-headline-lift {
  to {
    transform: translateY(-16%);
  }
}
</style>
