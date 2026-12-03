<script setup lang="ts">
import { buttonVariants } from '@/components/ui/button'
</script>

<template>
  <!-- The hero is always dark, whichever mode the rest of the site is in.
       Putting `.dark` on the section re-resolves every colour token inside it
       to the dark palette (the tokens are CSS variables defined on `.dark`),
       and `dark:` utilities match because they are keyed off an ancestor
       `.dark`. This is a scaffold-time assumption: the portrait is a dark,
       warm-lit photo, so forcing the hero dark avoids it fading into a white
       page in light mode. Revisit once light mode has a considered treatment. -->
  <section
    class="dark relative isolate flex min-h-[calc(100svh-4rem)] flex-col justify-end overflow-hidden bg-background text-foreground"
  >
    <!-- Portrait. Not a cutout: the photo's own background is already near
         the page background, so it is faded into it with gradients rather
         than masked. Right-anchored on desktop so the headline can overlap
         the figure's arm and shoulder without covering the face. -->
    <div class="absolute inset-0 -z-10">
      <!-- Only the <img> moves with scroll. The gradients below stay put, so
           the bottom fade always sits at the section edge; if they travelled
           with the photo, the section's overflow clip would cut the fade
           short and leave a hard edge. The edge masks live on this static
           wrapper, not the moving <img>: a mask on a transformed element left
           a faint line at the section's bottom edge while scrolling. From `md`
           up the frame also stops three pixels short of the section's bottom:
           the photo's own last pixel row otherwise showed as a faint line
           under the strip below. -->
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

      <!-- Below `md` the photo stops short of the section bottom, so a section
           level gradient cannot hide its edge; it is masked to transparent
           instead (see the wrapper classes). From `md` up it runs the full height
           and the gradients below do the work. The photo covers the right 78%,
           so a section-wide gradient can't hide its left edge: from `md` up
           the wrapper is masked to fade in from that edge, in several soft steps.

           The photo is anchored left (`object-[0%_...]`) so the lit PC case at
           its bottom-left stays in frame. To keep that case visible, the left
           gradient is light and the bottom fade is held back on the left. The
           left gradient still keeps the headline legible, and the bottom one
           hands the hero off to the next section. -->
      <div class="absolute inset-0 bg-gradient-to-r from-background via-background/15 via-25% to-transparent to-48% max-md:hidden" />
      <div class="absolute inset-x-0 bottom-0 h-2/5 bg-gradient-to-t from-background via-background/80 to-transparent md:h-[46%] md:bg-[linear-gradient(to_top,var(--background)_0%,color-mix(in_oklab,var(--background)_92%,transparent)_14%,color-mix(in_oklab,var(--background)_72%,transparent)_32%,color-mix(in_oklab,var(--background)_42%,transparent)_52%,color-mix(in_oklab,var(--background)_16%,transparent)_76%,transparent_100%)] md:[mask-image:linear-gradient(to_right,transparent_10%,black_50%)]" />

      <!-- A solid strip over the last few pixels. The photo is transformed on
           scroll, and where a transformed layer meets the section's overflow
           clip the browser can leave a one-pixel line of it showing through
           even under a fully opaque gradient stop. -->
      <div class="absolute inset-x-0 bottom-0 h-[3px] bg-background" />
    </div>

    <div class="mx-auto flex w-full max-w-6xl flex-col gap-6 px-6 pt-[52svh] pb-12 md:pt-24 md:pb-20">
      <p class="text-sm font-medium tracking-widest text-primary uppercase">
        Hello, I'm Noel Lines
      </p>

      <!-- Sized to overlap the portrait on desktop; each role breaks onto its
           own line. Each word turns the primary orange under a mouse pointer.
           `w-fit` keeps the hover area to the word itself rather than the full
           line, and the `hover:` variant only applies on devices that hover.
           `cursor-default` keeps the arrow pointer over the words instead of the
           text I-beam. -->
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
/* Scroll motion is pure CSS and a progressive enhancement: with no support, or
   with reduced motion requested, none of this applies and the hero is simply
   static. Nothing is hidden or faded to zero, so content never depends on it.
   Browsers without scroll-driven animations (Firefox before 159) skip it. */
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

/* From `md` up the photo is height-bound: it is scaled to the section's
   height and cropped to its box, so how much of the face survives depends on
   the viewport's aspect ratio. A fixed object-position cuts the face off
   on tall narrow screens (a portrait tablet), so the offset is computed from
   the box instead: aim the face (about 53% across the photo) at 62% across
   the box, never leaving a gap at either edge. The wide case clamps back to 0,
   which is the left anchor the desktop layout wants. The `object-[0%_20%]`
   utility stays as the fallback where container query units are missing. */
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

/* The photo drifts down and eases in slowly while the headline lifts away
   faster, so the overlap shifts as you scroll. */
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
