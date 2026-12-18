# Grid Animations — deep notes (10 effects)

Written from the real source + visuals. Fields: What you see · Tags · Stack · How it works · Key code · Tunables/gotchas · Best for. Verify exact numbers in the browser.

### grid-animations/1 — Grid Layout Transition
- **What you see:** Images shift dynamically between grid columns and layout configurations using FLIP animations and smooth scaling.
- **Tags:** grid-layout, flip-animation, gsap-flip, gallery-transition, layout-morph, staggered-reveal, smooth-resize, responsive-grid
- **Stack:** GSAP (Flip), imagesLoaded, CSS
- **How it works:** Uses `Flip.getState()` before mutating DOM classes, then `Flip.from()` to animate positions/sizes; custom timelines orchestrate staggered reveals and grid column shifts.
- **Key code** (verbatim, `js/script.js`):
```js
      // Animate elements from the previous state to the new layout
      Flip.from(state, {
        duration: 0.8, // Animation duration in seconds
        ease: 'expo.inOut', // Smooth easing for natural motion
        onComplete: () => {
          // Unlock animation after completion
          animated = false;
        },
      });
```
- **Tunables / gotchas:** Adjust stagger duration and ease curve; ensure all images are loaded before recording initial states.
- **Best for:** Portfolio grid layout switches, ecommerce gallery view toggles, dynamic dashboard rearrangements.

### grid-animations/2 — Vite + TS (Spotify Visualiser)
- **What you see:** Interactive WebGL planes rendering textured mesh grids with dynamic distortion, mouse tracking, and vertex/fragment shaders.
- **Tags:** webgl, threejs, glsl-shaders, video-texture, mouse-displacement, particle-grid, interactive-canvas, vite-ts
- **Stack:** Three.js, GSAP, Lenis, Vite, TypeScript, GLSL
- **How it works:** Three.js scene maps image/video textures onto plane geometries; custom vertex & fragment shaders apply time-based wave deformation (`uTime`, `uMaxXdisplacement`) and drag displacement.
- **Key code** (verbatim, `src/planes.ts`):
```ts
    this.material = new THREE.ShaderMaterial({
      vertexShader: vertexShader,
      fragmentShader: fragmentShader,
      transparent: true,
      uniforms: {
        uTime: { value: 0 },
        uMaxXdisplacement: {
          value: new THREE.Vector2(
            this.shaderParameters.maxX,
            this.shaderParameters.maxY
          ),
        },
        uWrapperTexture: {
          value: new THREE.TextureLoader().load("/spt-3.png", (tex) => {
            //make the texture as sharp as possible
```
- **Tunables / gotchas:** Tune uniform values in shaders for intensity; monitor GPU memory when loading multiple high-res textures.
- **Best for:** Immersive music visualizers, creative portfolio landing pages, WebGL brand experiences.

### grid-animations/3 — Elastic Grid Scroll
- **What you see:** Multi-column image grid scrolls vertically with elastic easing and smooth momentum-based inertia.
- **Tags:** scroll-driven, elastic-scroll, scroll-trigger, smooth-scroll, parallax-grid, vertical-marquee, gsap-scroll
- **Stack:** GSAP (ScrollTrigger, ScrollSmoother), imagesLoaded, CSS
- **How it works:** Lenis or GSAP ScrollSmoother handles momentum scrolling; ScrollTrigger binds column translation speeds to scroll progress for staggered parallax depth.
- **Key code** (verbatim, `js/smoothscroll.js`):
```js
gsap.registerPlugin(ScrollTrigger, ScrollSmoother);

// Initializes smooth scrolling with GSAP ScrollSmoother.
ScrollSmoother.create({
  smooth: 1,
  effects: true,
  normalizeScroll: true,
});
```
- **Tunables / gotchas:** Lerp values affect scroll responsiveness; ensure distinct speeds per column for optimal depth illusion.
- **Best for:** Editorial showcases, lookbooks, high-end photography portfolio streams.

### grid-animations/4 — GridToFullPreview
- **What you see:** Clicking a grid product expands it into a fullscreen preview with a custom SVG clip-path transition and image carousel.
- **Tags:** clip-path-reveal, product-preview, image-carousel, grid-zoom, modal-transition, gsap-timeline, interactive-shop
- **Stack:** GSAP, SCSS, HTML
- **How it works:** Records grid item bounding box, animates SVG polygon `clip-path` points using GSAP timeline, and fades in preview details and image gallery slides.
- **Key code** (verbatim, `src/js/product-preview.js`):
```js
    this.timeline = gsap
      .timeline({ paused: true, defaults: { ease: 'power2.inOut' } })
      .addLabel('preview', 0)
      .addLabel('products', 0)
      .to(this.ui.container, { opacity: 1 }, 'preview')
      .to(this.ui.container, { scaleX: this.scaleFactor.x, scaleY: this.scaleFactor.y, transformOrigin: 'center center' }, 'preview')
      .to(
        this.ui.products,
        {
          opacity: 0,
          x: (i) => {
            return i % 2 === 0 ? '2.5vw' : '-2.5vw'
          },
          y: (i) => {
            return i < 2 ? '2.5vw' : '-2.5vw'
```
- **Tunables / gotchas:** Clip-path coordinate syntax must match exact polygon vertices; handle resize events to recalculate layout dimensions.
- **Best for:** Ecommerce product detail views, immersive portfolio case study expansions, interactive galleries.

### grid-animations/5 — Image Repetition Transition Effect
- **What you see:** Hovering or scrolling triggers multi-layered image repetitions and clip-path wipes that ripple across the viewport.
- **Tags:** image-repetition, clip-path-wipe, blend-modes, scroll-driven, transition-effect, gsap-timeline, hover-reveal
- **Stack:** GSAP, ScrollTrigger, Lenis, imagesLoaded, CSS
- **How it works:** Stacks multiple duplicate image elements per item with staggered opacity and `clip-path` polygon transitions driven by scroll progress or mouse events.
- **Key code:**
```js
gsap.fromTo(mover, 
  { opacity: 0.4, clipPath: clipPaths.hide }, 
  { opacity: 1, clipPath: clipPaths.reveal, duration: 0.5, ease: 'sine.inOut' }
);
```
- **Tunables / gotchas:** Complex polygon clip-paths can impact paint performance on mobile devices if overused.
- **Best for:** Avant-garde editorial sites, design agency showcases, striking hero section transitions.

### grid-animations/6 — Shopping Cart Animation
- **What you see:** Sliding cart drawer panel opens with elastic easing, staggered cart item reveals, and smooth badge counter updates.
- **Tags:** cart-animation, sliding-drawer, elastic-ease, e-commerce-ui, staggered-reveal, gsap-timeline, ui-interaction
- **Stack:** GSAP, SCSS, HTML
- **How it works:** GSAP timeline translates background panels (`xPercent: 110` to `0`), staggers `.cart-item` slide-ins with elastic easing, and scales the total price counter.
- **Key code** (verbatim, `src/js/cart.js`):
```js
  cartAnimationEnter() {
    this.animatingElements.items = [...this.cart.querySelectorAll('.cart-item')];
    if (this.animatingElements.items.length > 0) gsap.set(this.animatingElements.items, { x: 30, autoAlpha: 0 });

    const tl = gsap.timeline({
      onStart: () => gsap.set(this.cart, { xPercent: 0 })
    });
    tl.addLabel('start');

    tl.to([this.animatingElements.bg, this.animatingElements.innerBg], {
      xPercent: 0, stagger: 0.1, duration: 2.2, ease: 'expo.inOut',
    }, 'start');
```
- **Tunables / gotchas:** Ensure hidden container overflow is managed correctly during slide transitions to prevent horizontal scrollbars.
- **Best for:** E-commerce store drawers, slide-out navigation panels, interactive shopping cart flows.

### grid-animations/7 — Layout Formation on Scroll
- **What you see:** A multi-section grid layout where page headers slide and dim on scroll, followed by pinned image grids that assemble from scattered random vertical offsets into aligned masonry/grid formations.
- **Tags:** scroll-driven, scroll-trigger, pin-scroll, lenis-smooth-scroll, stagger-reveal, 3d-transform, grid-layout, image-grid
- **Stack:** gsap, ScrollTrigger, Lenis, imagesLoaded
- **How it works:**
  - Initializes Lenis smooth scrolling (`lerp: 0.15`) synced with GSAP's `ScrollTrigger.update` and ticker.
  - Applies a scrubbing timeline to `.frame` headers (`yPercent: 35`, `scale: 0.95`, `filter: brightness(30%)`) as the user scrolls.
  - Pins parent containers (`pin: grid.parentNode`) for 250% scroll distance while scrubbing grid images from random viewport heights (`gsap.utils.random(window.innerHeight, window.innerHeight * 1.8)`).
  - Triggers title slide-ups (`yPercent: 180`, `autoAlpha: 0`) synchronized with the grid assembly timeline.
- **Key code:**
```js
  gsap.timeline({
    defaults: { ease: 'sine' },
    scrollTrigger: {
      trigger: grid,
      start: 'center center',
      end: '+=250%',
      pin: grid.parentNode,
      scrub: 0.5,
    }
  })
  .from(gridImages, {
    stagger: 0.07,
    y: () => gsap.utils.random(window.innerHeight, window.innerHeight * 1.8)
  })
```
- **Tunables / gotchas:** Pin scroll range (`+=250%`), stagger interval (`0.07`), random height multiplier, brightness dropoff curve.
- **Best for:** Editorial storytelling, immersive portfolio showcases, agency landing pages.

### grid-animations/8 — Grid Item Reveal Animation on Hover
- **What you see:** A minimal navigation list where hovering over work links smoothly reveals background images or looping videos using directional clip-path masks and subtle zoom/brightness effects.
- **Tags:** hover-effect, clip-path-reveal, directional-mask, video-texture, interactive-menu, image-reveal, gsap-timeline
- **Stack:** gsap, imagesLoaded
- **How it works:**
  - Extracts hover direction (`dataset.dir`: right, left, top, bottom) to determine dynamic `clip-path` polygon entry masks.
  - Tracks link hover events, killing previous entry/leave timelines (`tlEnter.kill()`, `tlLeave.kill()`) to prevent conflict during rapid cursor movement.
  - Sets active background layers (`opacity: 1`) and animates content items with randomized `xPercent`/`yPercent`, brightness correction (`300%` -> `100%`), and inner image scale (`1.5` -> `1`).
  - Cleans up active states and visibility classes upon animation completion (`onComplete`).
- **Key code:**
```js
    event.target.tlEnter = gsap.timeline({
      defaults: { duration: 0.95, ease: 'power4' }
    })
    .set(bgElement, {opacity: 1})
    .fromTo(contentImages, {
      xPercent: () => gsap.utils.random(-10, 10),
      yPercent: () => gsap.utils.random(-10, 10),
      filter: 'brightness(300%)',
      clipPath: (index, target) => getClipPath(target)['from']
    }, {
      xPercent: 0, yPercent: 0,
      filter: 'brightness(100%)',
      clipPath: (index, target) => getClipPath(target)['to']
    }, 0);
```
- **Tunables / gotchas:** Duration (`0.95s`), ease (`power4`), initial scale (`1.5`), random offset range (`[-10, 10]`).
- **Best for:** Creative agency directories, portfolio case study lists, high-end lookbooks.

### grid-animations/9 — Make Way Grid Effect
- **What you see:** A dense interactive grid of thumbnail items where clicking an item scales it up to center stage while neighboring items smoothly scatter or make way based on distance calculations.
- **Tags:** grid-expansion, interactive-grid, click-to-zoom, distance-mapping, layout-shift, skew-transform, gsap
- **Stack:** gsap, imagesLoaded
- **How it works:**
  - Parses grid options from data attributes (`duration`, `ease`, `scale`, `skew`, `maxRotation`, `spread`, `maxDistance`).
  - Instantiates individual item wrapper controllers (`Item`) for coordinate tracking and DOM manipulation.
  - Binds click events to trigger the expansion timeline, elevating the active item's `zIndex` (`999`) and resetting coordinates (`x: 0, y: 0`).
  - Applies staggered skew and scale transformations to surrounding items proportional to their calculated distance from the clicked center.
- **Key code:**
```js
        this.tl = gsap.timeline({
            defaults: { duration: this.options.duration, ease: this.options.ease }
        })
        .addLabel('start', 0)
        .set(item.DOM.el, { zIndex: this.expanded === -1 ? 1 : 999 }, 'start')
        .to(item.DOM.el, {
            scale: this.expanded === -1 ? 1 : this.options.scale,
            x: 0, y: 0, rotation: 0
        }, 'start');
```
- **Tunables / gotchas:** Scale factor (`2`), max distance cutoff (`500px`), rotation angles, skew intensity.
- **Best for:** Image galleries, moodboards, portfolio project pickers.

### grid-animations/10 — Grid Flow Effect
- **What you see:** A dynamic gallery grid where selecting an item triggers a GSAP Flip animation, zooming the thumbnail into a full-screen view while seamlessly updating navigation items and page headers.
- **Tags:** flip-animation, grid-flow, layout-transition, fullscreen-zoom, navigation-sync, interactive-gallery, gsap-flip
- **Stack:** gsap, Flip, imagesLoaded
- **How it works:**
  - Computes scale factor (`winsize.height / galleryItem.offsetHeight`) and captures DOM layout state using `Flip.getState(galleryItem, {simple: true})`.
  - Coordinates child timelines that register new gallery items into navigation slots (`navigation.addGalleryItems('next', galleryItem)`).
  - Executes `Flip.from(flipstate)` with custom duration and `power4.inOut` easing to morph elements smoothly.
  - Manages loader states and asynchronous image preloading before settling transition frames.
- **Key code:**
```js
		const flipstate = Flip.getState(galleryItem, {simple: true});
		const childTimeline = gsap.timeline()
		.add(() => {
			navigation.addGalleryItems('next', galleryItem);
			Flip.from(flipstate, {
				duration: animationSettings.duration,
				ease: 'power4.inOut',
				absolute: true
			});
		});
```
- **Tunables / gotchas:** Flip duration (`1s`), ease curve (`power4.inOut`), image preload completeness.
- **Best for:** Immersive portfolio case studies, ecommerce product inspectors, editorial feature showcases.
