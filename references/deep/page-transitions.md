# Page Transitions — deep notes (17 effects)

Written from the real source + visuals. Fields: What you see · Tags · Stack · How it works · Key code · Tunables/gotchas · Best for. Verify exact numbers in the browser.

### page-transitions/1 — Asynchronous Page Transitions with SplitText & ClipPath
- **What you see:** Smooth asynchronous SPA page transitions where titles and paragraphs split into characters/lines, animating in/out with staggered reveals and clip-paths while navigating between views.
- **Tags:** `page-transition`, `spa-transition`, `clip-path-reveal`, `text-splitting`, `stagger-animation`, `timeline-sequencing`, `custom-cursor`, `gsap-animation`
- **Stack:** GSAP, SplitText, CustomEase, Vite
- **How it works:**
  - Uses a custom router (`src/router.js`) to intercept link clicks and fetch markup asynchronously.
  - `SplitText` breaks headings and paragraphs into characters/lines wrapped in spans for staggered animations.
  - GSAP timelines sequence the exit animation of the current page and enter animation of the new page.
  - CSS perspective 3D and clip-path polygon masks coordinate clean wiping transitions.
- **Key code** (`src/animations/Enter.js`):
```js
if (!t) return null;
gsap.set(t, { opacity: 1 });
const s = new SplitText(t, { type: "chars", aria: false });
const p = new SplitText(ps, { type: "lines", aria: false });
wrap_chars(s);
wrap_lines(p);
```
- **Tunables / gotchas:** Adjust `stagger` delay and `power3.out` / `expo.out` easing. Ensure SplitText instances are reverted on page teardown to prevent layout shifts.
- **Best for:** High-end agency portfolio sites, editorial blogs, and content-driven SPAs.

### page-transitions/2 — Image Repetition Transition Effect
- **What you see:** Grid items or panels reveal images with repeating pattern distortion, dynamic clip-paths, and smooth inertia scrolling via Lenis.
- **Tags:** `image-repetition`, `clip-path-reveal`, `smooth-scroll`, `scroll-driven`, `blend-modes`, `grid-layout`, `gsap-animation`
- **Stack:** GSAP, ScrollTrigger, Lenis, imagesLoaded
- **How it works:**
  - Lenis provides buttery-smooth inertia scrolling synchronized with GSAP ScrollTrigger.
  - CSS clip-path polygons define repeating rectangular slice animations across grid thumbnails.
  - Mouse interactions and scroll position trigger staggered clip-path scaling and opacity tweens.
  - `imagesLoaded` ensures layout calculations run only after all assets are fully loaded.
- **Key code** (`js/index.js`):
```js
gsap.fromTo(mover, 
  { opacity: 0.4, clipPath: clipPaths.hide },
  { opacity: 1, clipPath: clipPaths.reveal, duration: config.stepDuration, ease: config.moverEnterEase }
);
```
- **Tunables / gotchas:** Tune `stepDuration`, `moverEnterEase`, and polygon vertices. High image counts require hardware acceleration (`force3D: true`).
- **Best for:** Visual galleries, lookbooks, photography portfolios, and interactive showcases.

### page-transitions/3 — Layers Animation with Clip-Path
- **What you see:** Multi-layered content containers peel back using complex multi-point polygon clip-paths, creating a depth-layered transition effect.
- **Tags:** `clip-path-reveal`, `polygon-mask`, `layer-transition`, `depth-stack`, `stagger-animation`, `gsap-animation`
- **Stack:** GSAP, imagesLoaded
- **How it works:**
  - Multiple DOM layers (`.layers__item`) stack with absolute positioning.
  - Complex multi-point polygon clip-paths (`polygon(50% 0%, 83% 12%, ...)`) animate between collapsed center points and full expansion.
  - GSAP timelines sequence staggered delays (`delayFactor`) across layer items for cascading reveals.
  - Easing curves (`power3.inOut`, `expo`) control acceleration and deceleration of shape morphing.
- **Key code** (verbatim, `js/demo3/index.js`):
```js
    tl = gsap.timeline({
        paused: true, // Create the timeline in a paused state
        defaults: { // Default settings applied to all animations within this timeline
            duration: animationSettings.duration,
            ease: animationSettings.ease,
        }
    })
    .fromTo(DOMlayers, {
        scale: 0.9
    }, {
        duration: animationSettings.duration + animationSettings.delayFactor*(items.length-1) ,
        ease: 'linear',
        scale: 1.1
    }, 0)
```
- **Tunables / gotchas:** Complex SVG/CSS polygon coordinate arrays must match vertex count across from/to states to avoid rendering artifacts.
- **Best for:** Immersive landing pages, hero section reveals, and section transitions.

### page-transitions/4 — Pixel Transition Effect
- **What you see:** Screen or image overlays transition using grid-based pixel cells scaling up or down with staggered delays.
- **Tags:** `pixel-transition`, `grid-cells`, `stagger-grid`, `overlay-effect`, `image-transition`, `gsap-animation`
- **Stack:** GSAP, imagesLoaded
- **How it works:**
  - Generates a dynamic grid of DOM cells (`rows` × `columns`) inside an overlay container.
  - GSAP staggered animations target individual grid cells using 2D grid positioning (`grid: [rows, columns]`).
  - `scaleY` and `opacity` properties animate from 0 to 1 with configurable origins (`transformOrigin`).
  - Event listeners trigger overlay opening and closing sequences upon navigation or thumbnail clicks.
- **Key code** (`js/demo5/overlay.js`):
```js
gsap.fromTo(this.cells.flat().map(cell => cell.DOM.el), {
    scaleY: 0,
    opacity: 0,
    transformOrigin: config.transformOrigin
}, {
    scaleY: 1,
    opacity: 1,
    stagger: { grid: [this.options.rows, this.options.columns], from: 0, each: 0.05 }
});
```
- **Tunables / gotchas:** High column/row counts can impact DOM performance; keep grid density optimized (e.g., 10×10 max).
- **Best for:** Dramatic page transitions, lightbox popups, and image gallery switches.

### page-transitions/5 — Cover Page Transition & Preview
- **What you see:** Full-screen cover pages and items expand with smooth text lines reveal, row animations, and image scaling on hover.
- **Tags:** `cover-transition`, `text-lines-reveal`, `image-scale-hover`, `preview-overlay`, `gsap-animation`
- **Stack:** GSAP, SplitText, imagesLoaded
- **How it works:**
  - Text lines are split and revealed sequentially using vertical translation masks.
  - Thumbnail items scale their inner images smoothly on `mouseenter` and reset on `mouseleave`.
  - Overlay rows stagger in from screen edges to form a full-cover transition screen.
  - Kill tweens (`gsap.killTweensOf`) prevent animation conflicts during rapid hover interactions.
- **Key code** (`js/item.js`):
```js
this.DOM.link.addEventListener('mouseenter', () => {
    gsap.killTweensOf(this.DOM.imageInner);
    gsap.to(this.DOM.imageInner, { duration: 2, ease: 'power4', scale: 1.2 });
});
```
- **Tunables / gotchas:** Always kill active tweens before starting new hover animations to maintain snappy responsiveness.
- **Best for:** E-commerce product lists, creative studio portfolios, and editorial indexes.

### page-transitions/6 — Slice Revealer Transition
- **What you see:** Slides or images uncover via horizontal/vertical slice animations coordinated with pagination controls and smooth easing.
- **Tags:** `slice-revealer`, `slide-transition`, `uncover-effect`, `pagination-sync`, `anime-js`
- **Stack:** Anime.js, imagesLoaded
- **How it works:**
  - DOM slide elements are split into slices or columns.
  - Anime.js coordinates staggered slice translations and opacity reveals when switching slides.
  - Pagination items track current state and trigger corresponding slide uncover animations.
  - Loading spinner (`loaderAnim`) indicates asset loading status before initialization.
- **Key code** (verbatim, `js/uncover.js`):
```js
let settings = {
    slices: {
        targets: this.DOM.slices,
        duration: 800,
        delay: (_,i) => i*80,
        easing: 'easeInOutQuart',
        translateX: this.options.orientation === 'vertical' ? '0%' : 
                            !this.isCovered ? 
                                this.options.slicesOrigin.show === 'right' ? '100%' : '-100%' : 
                                this.options.slicesOrigin.hide === 'right' ? ['100%','0%'] : ['-100%','0%'],
                              
        translateY: this.options.orientation === 'vertical' ? 
                            !this.isCovered ? 
                                this.options.slicesOrigin.show === 'bottom' ? '100%' : '-100%' :
                                this.options.slicesOrigin.hide === 'bottom' ? ['100%','0%'] : ['-100%','0%']
                            : '0%'
    },
    image: {
        targets: this.DOM.img
    }
};
```
- **Tunables / gotchas:** Ensure slide indices map correctly between navigation arrows and pagination dots to prevent out-of-sync states.
- **Best for:** Full-screen sliders, storytelling hero sections, and featured project carousels.

### page-transitions/7 — Kaelon Page Transition & SplitType Text Reveal
- **What you see:** A clean minimal portfolio landing page with header nav links and a large kinetic typography hero title ("Kaelon") that staggers in smoothly from below, transitioning into content/about pages with smooth DOM animations.
- **Tags:** `text-split`, `char-reveal`, `stagger-animation`, `minimal-portfolio`, `gsap-animation`, `spa-transition`, `line-reveal`
- **Stack:** GSAP, SplitType, Lenis
- **How it works:** 
  - Uses `SplitType` to split hero headings into individual character spans and paragraph text into line wrappers.
  - Initialized via `initializeAnimations()` setting `y: 400` on chars and animating to `y: 0` with `power4.out`.
  - Staggered navigation links fade and slide up on page load with a 1-second delay.
  - Cleans up existing line elements during transitions to prevent DOM duplication.
- **Key code:**
```js
	if (document.querySelector('.hero h1')) {
		const heroText = new SplitType('.hero h1', { types: 'chars' })
		gsap.set(heroText.chars, { y: 400 })
		gsap.to(heroText.chars, {
			y: 0, duration: 1, stagger: 0.075, ease: 'power4.out', delay: 1,
		})
	}
```
- **Tunables / gotchas:** Ensure SplitType is cleaned up or reset on page changes to avoid nested `.line` or `.char` spans. Adjust stagger values (e.g. `0.05` to `0.1`) for typing weight.
- **Best for:** Minimalist designer portfolios, typography-focused landing pages, and editorial agency sites.

### page-transitions/8 — Barba.js WebGL Shader Transition
- **What you see:** Smooth fullscreen GLSL shader transition effect during Barba.js page navigations.
- **Tags:** webgl, threejs, shaders, glsl, page-transition, barbajs, fullscreen-quad
- **Stack:** Three.js, Barba.js, GSAP, Astro
- **How it works:**
  - Initializes Three.js Scene, PerspectiveCamera, and WebGLRenderer with alpha and antialias.
  - Creates a fullscreen `PlaneGeometry(1, 1)` scaled to window dimensions.
  - Applies a custom `ShaderMaterial` with uniforms (`uColor`, `uProgress`) for fragment distortion.
  - Handles window resize by updating camera projection matrix and renderer size.
- **Key code:**
```js
this.material = new THREE.ShaderMaterial({
  uniforms: { uColor: { value: new THREE.Vector3(...) }, uProgress: { value: 1.5 } },
  vertexShader, fragmentShader, transparent: true
});
```
- **Tunables / gotchas:** Camera Z distance (`100`), pixel ratio capping (`Math.min(devicePixelRatio, 1)`).
- **Best for:** Immersive WebGL site transitions.

### page-transitions/9 — Unreveal Effects for Content Previews (Demo 3)
- **What you see:** Circular clip-path reveals and thumbnail zooming effects when clicking content previews, expanding smoothly into full-screen overlay layouts.
- **Tags:** `clip-path`, `circle-reveal`, `content-preview`, `gsap-flip`, `overlay-transition`, `image-zoom`, `smooth-navigation`
- **Stack:** GSAP, imagesLoaded
- **How it works:**
  - Sets initial `clip-path` using `circle(0vmax at x y)` centered on the clicked element or viewport coordinates.
  - Animates the clip-path radius outward (`circle(150vmax ...)`), revealing the underlying content overlay.
  - Scales and repositions accompanying titles and preview box items simultaneously with stagger.
  - Adds `.preview-open` class to `body` to lock scrolling and manage overlay state.
- **Key code:**
```js
            onStart: () => {
                bodyEl.classList.add('preview-open');
                gsap.set(previewItem.DOM.el, {
                    clipPath: `circle(0vmax at ${winsize.width/2}px ${winsize.height/2}px)`
                });
                gsap.set(previewItem.DOM.img, {scale: 0.8});
            }
```
- **Tunables / gotchas:** Coordinate calculations depend on accurate window sizing (`winsize.width`, `winsize.height`). Resize handlers must update stored dimensions.
- **Best for:** Editorial article previews, case study galleries, and immersive portfolio item expansions.

### page-transitions/10 — Kinetic Typography Page Transition
- **What you see:** Kinetic typography text blocks sliding and scaling dynamically across the screen during page and article navigation transitions.
- **Tags:** `kinetic-typography`, `type-transition`, `text-animation`, `gsap`, `editorial-layout`, `smooth-navigation`, `stagger-text`
- **Stack:** GSAP, imagesLoaded
- **How it works:**
  - Manages items, articles, and typography transition controllers (`typeTransition.js`, `item.js`, `article.js`).
  - Coordinates fade-out of current frame elements (`pointerEvents: 'none'`) while triggering kinetic text sequences.
  - Uses GSAP timelines to sequence text line slides (`.type__line`) with `power3` and `expo` eases.
  - Activates target article classes (`article--current`) upon completion.
- **Key code:**
```js
    .add(typeT.in().play(), 'typeTransition')
    .add(() => {
        gsap.set(backCtrl, {pointerEvents: 'auto'})
        gsap.set(itemsWrap, { pointerEvents: 'none' });
        itemsInstanceArr[currentItem].DOM.article.classList.add('article--current');
    }, 'typeTransition')
```
- **Tunables / gotchas:** Timing between fade-out and kinetic text entry must be precisely synchronized on the master timeline.
- **Best for:** Typography-driven magazines, bold editorial portfolios, and typographic design showcases.

### page-transitions/11 — Clean Vanilla JS Page Transition Grid / Reveal
- **What you see:** Vertical transition overlay blocks sliding and scaling (`scaleY`) to mask the viewport during page switches in a multi-page setup.
- **Tags:** `vanilla-js`, `page-transition`, `scaleY-reveal`, `block-reveal`, `multi-page`, `gsap-stagger`, `transition-overlay`
- **Stack:** GSAP
- **How it works:**
  - Intercepts link clicks or page navigation to trigger `revealTransition()`.
  - Anims a grid/set of `.block` elements from `scaleY: 1` down to `scaleY: 0` with `power4.inOut` easing.
  - Returns a Promise resolving when the reveal animation completes, hiding blocks (`visibility: hidden`) afterward.
  - Works across multiple static HTML pages (`index.html`, `about.html`, `contact.html`).
- **Key code:**
```js
  function revealTransition() {
    return new Promise((resolve) => {
      gsap.set(".block", { scaleY: 1 });
      gsap.to(".block", {
        scaleY: 0, duration: 1, stagger: { each: 0.1, from: "start", grid: "auto", axis: "x" },
        ease, onComplete: resolve
      });
    });
  }
```
- **Tunables / gotchas:** Stagger direction (`from: "start"` vs `"center"` or `"random"`) changes the wiping dynamic significantly.
- **Best for:** Multi-page HTML/CSS sites wanting custom transitions without heavy SPA frameworks.

### page-transitions/12 — Next.js Block Reveal Page Transition (next-transition-router)
- **What you see:** A grid of random opacity/fade blocks (`transition-block`) covering the screen during Next.js route transitions, creating a digital grid wipe effect.
- **Tags:** `nextjs`, `react`, `next-transition-router`, `grid-wipe`, `block-reveal`, `gsap`, `spa-router`
- **Stack:** React, Next.js, next-transition-router, GSAP
- **How it works:**
  - Uses `TransitionProvider` wrapping children with `next-transition-router` and a dynamic DOM grid of blocks (`BLOCK_SIZE = 60px`).
  - Calculates column and row count dynamically based on `window.innerWidth` and `window.innerHeight`.
  - On route leave/enter, staggers block opacity with `stagger: { amount: 0.5, from: "random" }`.
  - Cleans up GSAP tweens on unmount to prevent memory leaks.
- **Key code:**
```js
      leave: (next) => {
        gsap.set(blocksRef.current, { opacity: 0 });
        const tween = gsap.to(blocksRef.current, {
          opacity: 1, duration: 0.05, ease: "power2.inOut",
          stagger: { amount: 0.5, from: "random" }, onComplete: next,
        });
        return () => tween.kill();
      }
```
- **Tunables / gotchas:** `BLOCK_SIZE` controls grid density; smaller blocks increase DOM node count. Ensure responsive recalculation on window resize.
- **Best for:** Next.js applications requiring custom exit/enter animations and grid-based route wiping.

### page-transitions/13 — Line & SplitText Transition
- **What you see:** Vertical vector lines sweep across the viewport revealing incoming page content with split-text typography animations.
- **Tags:** page-transition, svg-line-reveal, split-text, nextjs, gsap, scroll-trigger, typography, smooth-scroll, web-animation
- **Stack:** React, Next.js, GSAP, Lenis, ScrollTrigger
- **How it works:** Uses Next.js app router with custom `PageTransition` wrapper, GSAP timeline for SVG line sweeps, and `SplitText` for staggered header animations.
- **Key code** (verbatim, `src/components/PageTransition.jsx`):
```js
gsap.set(blocksRef.current, { scaleX: 0, transformOrigin: "left" });

if (logoRef.current) {
  const path = logoRef.current.querySelector("path");
  if (path) {
    pathLengthRef.current = path.getTotalLength();
    gsap.set(path, {
      strokeDasharray: pathLengthRef.current,
      strokeDashoffset: pathLengthRef.current,
      fill: "transparent",
    });
  }
}
```
- **Tunables / gotchas:** Stagger speed and easing curves control the weight of the reveal; ensure `SplitText` is cleaned up on unmount.
- **Best for:** High-end agency portfolios and editorial websites.

### page-transitions/14 — Organic SVG Blob Transition
- **What you see:** A fluid, organic SVG shape morphs and sweeps across the screen to transition between pages in a Next.js application.
- **Tags:** page-transition, svg-morph, blob-transition, nextjs, gsap, smooth-transition, vector-animation, app-router
- **Stack:** React, Next.js, GSAP, Tailwind CSS
- **How it works:** `TransitionWrapper` component intercepts route changes, animating an SVG path via `drawSVG` and custom GSAP timelines with `power2.inOut` easing.
- **Key code** (verbatim, `src/components/pagetransition/TransitionWrapper.jsx`):
```js
leave={(next)=>{
    const tl = gsap.timeline({onComplete: next})

    tl.to(transitionOverlayRef.current,{
        opacity: 1,
        duration: .5,
        ease: "power2.inOut",
    })
    .to(svgPathRef.current,{
        drawSVG: "100%",
        strokeWidth: 300,
        duration: 1.5,
        ease: "power2.inOut",
    },0)

    return ()=> tl.kill()
}}
```
- **Tunables / gotchas:** Path complexity affects performance; tune SVG coordinate box for responsive scaling across viewports.
- **Best for:** Creative branding, storytelling, and immersive web apps.

### page-transitions/15 — Center Inset Clip-Path Transition
- **What you see:** The incoming page scales down and unmasks outward from a centered rounded rectangle clip-path inset.
- **Tags:** page-transition, clip-path-reveal, inset-transition, nextjs, css-animations, smooth-navigation, view-transitions
- **Stack:** React, Next.js, Tailwind CSS, PostCSS
- **How it works:** Driven by CSS keyframe animations utilizing `clip-path: inset(...)` combined with 2D transform scaling for smooth page transitions.
- **Key code:**
```css
@keyframes center-clip-reveal {
  0% { clip-path: inset(50% 50% 50% 50% round 2vw); transform: scale(1.4); }
  78% { clip-path: inset(0% 0% 0% 0% round 2vw); transform: scale(1); }
  100% { clip-path: inset(0% 0% 0% 0% round 0); transform: scale(1); }
}
```
- **Tunables / gotchas:** Border radius values (`round 2vw`) require matching container aspect ratios to prevent clipping artifacts.
- **Best for:** Minimalist portfolios, architectural showcases, and product showcases.

### page-transitions/16 — SVG Stroke Path Transition
- **What you see:** A prominent SVG stroke expands across the screen, masking out the old page and revealing the new one during navigation.
- **Tags:** page-transition, svg-stroke, path-draw, vanilla-js, gsap, spa-router, dashoffset, line-animation
- **Stack:** GSAP, Vanilla JavaScript, HTML5/CSS3
- **How it works:** Calculates SVG path length (`getTotalLength()`), animates `strokeDashoffset` and `stroke-width` via GSAP on anchor click and `popstate` events.
- **Key code:**
```js
gsap.to(path, {
  strokeDashoffset: -length,
  attr: { "stroke-width": 200 },
  duration: 1,
  ease: "power1.inOut",
  onComplete: () => gsap.set(path, { strokeDashoffset: length })
});
```
- **Tunables / gotchas:** Path stroke width must be wide enough to fully cover viewport dimensions during the transition peak.
- **Best for:** Interactive landing pages, documentation sites, and creative SPAs.

### page-transitions/17 — DetroitParis Infinite Slider
- **What you see:** A smooth horizontal momentum slider where items scale and grow dynamically based on distance from center.
- **Tags:** infinite-slider, horizontal-scroll, lerp-smoothing, codegrid, gsap, lenis, mouse-tracking, touch-drag
- **Stack:** GSAP, Lenis, Vanilla JavaScript
- **How it works:** Custom rAF loop calculates slide scaling using exponential growth ratios (`Math.exp`), lerped positions, and wheel/pointer event handlers.
- **Key code** (verbatim, `script.js`):
```js
const left = Math.round(edgeX(streamIndex + scroll, sliderWidth));
const right = Math.round(edgeX(streamIndex + scroll + 1, sliderWidth));
const width = right - left;
const height = width / config.aspect;

setSlideImage(slide, wrap(streamIndex, config.totalSlides) + 1);

slide.style.width = `${width}px`;
slide.style.height = `${height}px`;
slide.style.zIndex = Math.round(right);
slide.style.transform = `translate(${left}px, ${-baselineOffset}px)`;
```
- **Tunables / gotchas:** Lerp factor controls momentum feel; touch/pointer event delta calculations must handle momentum inertia.
- **Best for:** Image galleries, lookbooks, and horizontal storytelling showcases.
