# Scroll Animation — deep notes (60 effects)

Written from the real source + visuals. Fields: What you see · Tags · Stack · How it works · Key code · Tunables/gotchas · Best for. Verify exact numbers in the browser.

### scroll-animation/1 — RGB Split Distortion Document
- **What you see:** Images warp and displace with a chromatic aberration RGB split effect during page scroll.
- **Tags:** webgl, rgb-split, image-distortion, scroll-driven, displacement, shader, threejs
- **Stack:** Three.js
- **How it works:**
  - Initializes Three.js WebGL1Renderer with perspective camera mapping DOM image bounds.
  - Custom vertex and fragment shaders calculate RGB offset dynamically based on scroll velocity (`uOffset`).
  - An rAF loop calculates lerped scroll position and updates uniform values.
- **Key code:**
```js
this.scene = new THREE.Scene();
let perspective = 1000;
const fov = (180 * (2 * Math.atan(window.innerHeight / 2 / perspective))) / Math.PI;
this.camera = new THREE.PerspectiveCamera(fov, this.viewport.aspectRatio, 1, 1000);
this.camera.position.set(0, 0, perspective);
this.renderer = new THREE.WebGL1Renderer({ antialias: true, alpha: true });
```
- **Tunables / gotchas:** Adjust `uOffset` scale factor and lerp coefficient (0.1); ensure devicePixelRatio is set.
- **Best for:** Creative agency portfolios, image galleries.

### scroll-animation/2 — On-Scroll Text Animations with SVG Clip-Path
- **What you see:** Text and posters reveal dynamically using animated SVG clip-paths tied to scroll position.
- **Tags:** scroll-animation, clip-path, text-reveal, svg, gsap, scrolltrigger, lenis
- **Stack:** GSAP, ScrollTrigger, Lenis, imagesLoaded
- **How it works:**
  - Couples Lenis smooth scrolling with GSAP ScrollTrigger using `scrub: true`.
  - Animates SVG `clipPath` properties and poster inner wrappers as elements enter the viewport.
  - Sequences timelines with custom durations and easing curves (`power1`, `sine.in`).
- **Key code:**
```js
gsap.timeline({
    scrollTrigger: {
        trigger: poster[pos],
        start: 'top bottom',
        end: 'bottom top',
        scrub: true
    }
});
```
- **Tunables / gotchas:** Tune ScrollTrigger start/end markers; ensure correct SVG coordinate space.
- **Best for:** Editorial storytelling, immersive case studies.

### scroll-animation/3 — Responsive WebGL Text with Three.js and Troika
- **What you see:** 3D responsive MSDF typography rendered via Troika with real-time post-processing distortion on scroll.
- **Tags:** webgl, threejs, troika, 3d-text, scroll-driven, postprocessing, typescript
- **Stack:** Lenis, Three.js, postprocessing, Vite
- **How it works:**
  - Uses TypeScript class structure (`WebGLText.ts`, `Commons.ts`, `PostProcessing.ts`).
  - Integrates Troika MSDF text rendering with custom shader uniforms (`uProgress`, `uVelocity`, `uHeight`).
  - Lenis scroll updates geometry bounds and shader progression.
- **Key code:**
```js
this.material = new THREE.ShaderMaterial({
  fragmentShader,
  vertexShader,
  uniforms: {
    uProgress: new THREE.Uniform(0),
    uHeight: new THREE.Uniform(this.bounds.height),
  }
});
```
- **Tunables / gotchas:** MSDF font texture atlas configuration; render pass ordering.
- **Best for:** Avant-garde typography sites, experimental web designs.

### scroll-animation/4 — Fullscreen Clip-path Transitions
- **What you see:** Fullscreen slide transitions utilizing dynamic CSS clip-path shapes and split text character reveals.
- **Tags:** clip-path, fullscreen-transition, slide-show, gsap, split-text, interactive, cover
- **Stack:** GSAP, SplitType, imagesLoaded
- **How it works:**
  - GSAP timelines with `power4.inOut` easing animate CSS `clip-path` polygons.
  - Splits text into individual characters for staggered entry/exit animations.
  - Event listeners on trigger buttons execute the preview transition sequence.
- **Key code:**
```js
previewTimeline = gsap.timeline({
    defaults: { duration: 1.2, ease: 'power4.inOut' },
    onComplete: () => isAnimating = false
});
```
- **Tunables / gotchas:** Guard against rapid clicks using an `isAnimating` lock state.
- **Best for:** Immersive landing pages, high-end portfolios.

### scroll-animation/5 — On-Scroll 3D Grid Animations
- **What you see:** Grid items transform in 3D space with perspective scaling and translation driven by smooth scrolling.
- **Tags:** scroll-animation, 3d-grid, perspective, gsap, scrolltrigger, lenis, stagger
- **Stack:** GSAP, ScrollTrigger, Lenis, imagesLoaded
- **How it works:**
  - Lenis smooth scrolling instance updates ScrollTrigger on every animation frame.
  - CSS 3D perspective container wraps grid items whose transform properties scrub with scroll.
  - Utilizes smooth easing functions (`power1`, `power2`) for organic motion.
- **Key code:**
```js
lenis = new Lenis({
    lerp: 0.1,
    smoothWheel: true
});
lenis.on('scroll', () => ScrollTrigger.update());
```
- **Tunables / gotchas:** Excessive perspective depth can distort click targets; balance lerp factor.
- **Best for:** E-commerce catalogs, media galleries, agency showcases.

### scroll-animation/6 — Staggered 3D Grid & Marquee Animations
- **What you see:** Staggered 3D grid image reveals accompanied by split-character text and infinite marquee scrolling.
- **Tags:** scroll-animation, 3d-stagger, grid, splittext, marquee, scrolltrigger, lenis
- **Stack:** GSAP, ScrollTrigger, SplitText, Lenis
- **How it works:**
  - Registers GSAP plugins `ScrollTrigger` and `SplitText`.
  - Splits target text elements into individual characters for precise staggered animations.
  - Coordinates grid item wrappers and marquee tickers with scroll triggers.
- **Key code:**
```js
gsap.registerPlugin(ScrollTrigger);
gsap.registerPlugin(SplitText);
var splitTextEl = new SplitText(textElement, {type: 'chars'});
```
- **Tunables / gotchas:** Ensure web fonts are fully loaded before initializing `SplitText` to avoid layout misalignment.
- **Best for:** Promotional campaign sites, interactive brand stories.

### scroll-animation/7 — CRT Glitch & Chromatic Aberration Shader
- **What you see:** Images and text display with retro CRT scanlines, chromatic aberration, vignette, and occasional glitchy displacement.
- **Tags:** `crt-effect`, `glsl-shader`, `chromatic-aberration`, `scanlines`, `distortion`, `vignette`, `retro-screen`, `post-processing`, `glitch`, `webgl`
- **Stack:** `@vfx-js/core`
- **How it works:**
  - Uses VFX-JS library to apply custom GLSL fragment shaders to DOM elements (`img`, `h1`, `h2`, `p`).
  - Calculates radial distance and zoom to curve the image plane like a CRT monitor.
  - Applies random sine wave functions and RGB channel separation (`uvr`, `uvb`) for chromatic aberration.
  - Adds procedural scanlines, grid overlay, and dithering noise based on elapsed `time`.
- **Key code** (`script.js` L29):
  ```glsl
  void main() {
    vec2 uv = (gl_FragCoord.xy - offset) / resolution;
    vec2 p = uv * 2. - 1.;
    float l = length(p);
    uv = zoom(uv, 0.5 + pow(l, 2.) * .3);
    vec4 cr = readTex(uvr);
    vec4 cg = readTex(uvg);
    vec4 cb = readTex(uvb);
    outColor = vec4(cr.r, cg.g, cb.b, 1.);
  }
  ```
- **Tunables / gotchas:** Adjust scanline density (`res * .7`), glitch frequency (`rand > 0.8`), and chromatic offset (`0.0015`).
- **Best for:** Retro portfolios, cyberpunk aesthetics, creative branding.

### scroll-animation/8 — Video Clip Mask Scroll Effect
- **What you see:** A full-screen video background is revealed through an expanding circular mask driven by vertical scrolling.
- **Tags:** `scroll-driven`, `clip-mask`, `video-texture`, `sticky-mask`, `react-next`, `progressive-reveal`, `smooth-scroll`, `zoom-mask`
- **Stack:** `React`, `Next.js`
- **How it works:**
  - Uses a sticky container (`offsetTop`) with a video element masked via CSS `mask-size`.
  - Calculates scroll progress relative to container height minus viewport height.
  - Applies lerp smoothing (`easing = 0.15`) to the scroll progress value in an `requestAnimationFrame` loop.
  - Dynamically updates `-webkit-mask-size` from initial `0.8` to target `30` times 100%.
- **Key code** (`page.js` L19):
  ```js
  const animate = () => {
    const maskSizeProgress = targetMaskSize * getScrollProgress();
    stickyMask.current.style.webkitMaskSize = (initialMaskSize + maskSizeProgress) * 100 + "%";
    requestAnimationFrame(animate)
  }
  ```
- **Tunables / gotchas:** `easing` factor (0.05–0.3), `targetMaskSize` multiplier, sticky container height.
- **Best for:** Immersive landing page intros, video hero reveals, storytelling sites.

### scroll-animation/9 — Vertical Blinds Image Transition
- **What you see:** Images transition sequentially as horizontal slats ("vertical blinds") split and slide open, accompanied by sliding text.
- **Tags:** `vertical-blinds`, `svg-mask`, `gsap-scrolltrigger`, `lenis`, `stagger`, `transition`, `image-reveal`, `svg-rect`
- **Stack:** `GSAP`, `ScrollTrigger`, `Lenis`
- **How it works:**
  - Generates SVG `rect` elements dynamically in 30 horizontal blind rows per slide.
  - Uses Lenis smooth scrolling synchronized with GSAP ScrollTrigger (`scrub: 2.5`).
  - Animates `top` and `bottom` rect attributes with `power3.out` ease and `stagger` (0.02s).
  - Times text appearance (`clip-path`, `y` translation) concurrently with each blind opening phase.
- **Key code** (`script4.js` L108):
  ```js
  function openBlinds(blinds) {
    return gsap.timeline().to(blinds.flatMap((b) => [b.top, b.bottom]), {
      attr: {
        y: (i) => i % 2 === 0 ? blinds[Math.floor(i/2)].y - blinds[Math.floor(i/2)].h : blinds[Math.floor(i/2)].y,
        height: (i) => blinds[Math.floor(i/2)].h + 0.01,
      },
      ease: 'power3.out',
      stagger: { each: 0.02, from: 'start' }
    });
  }
  ```
- **Tunables / gotchas:** `BLIND_COUNT` (default 30), stagger timing, scrub lag value.
- **Best for:** High-end agency portfolio sliders, editorial image showcases.

### scroll-animation/10 — Telescope Zoom Animation on Scroll
- **What you see:** Foreground media scales and unblurs while small surrounding images zoom outward in 3D space during pinned scroll.
- **Tags:** `telescope-zoom`, `gsap`, `scrolltrigger`, `scrollsmoother`, `3d-transforms`, `blur-reveal`, `pinned-scroll`, `stagger`
- **Stack:** `GSAP`, `ScrollTrigger`, `ScrollSmoother`, `Vite`
- **How it works:**
  - Pins `.section` container and uses `ScrollSmoother` for smooth inertial scrolling.
  - Animates small surrounding images along z-axis (`z: "100vh"`) with center stagger from 3D space.
  - Scales foreground images from zoomed/blurred state (`scale: 1`, `blur(0px)`) with `power1.inOut` easing.
  - Drives progress via custom CSS property `--progress` parsed through GSAP easing.
- **Key code** (`main.js` L43):
  ```js
  this.timeline.to(this.smallImages, {
    z: "100vh",
    duration: 1,
    ease: "power1.inOut",
    stagger: { amount: 0.2, from: "center" }
  })
  ```
- **Tunables / gotchas:** Z-translation distance (`100vh`), stagger amount, blur radius.
- **Best for:** Product feature highlights, interactive photo galleries, immersive storytelling.

### scroll-animation/11 — Three.js Grid Distortion & Scroll Text
- **What you see:** Images are rendered as WebGL meshes in a 3D scene that react to scroll velocity and progress with grid distortion shaders.
- **Tags:** `threejs`, `glsl-shader`, `grid-distortion`, `astro`, `typescript`, `scroll-driven`, `shader-material`, `interactive-media`
- **Stack:** `Three.js`, `GSAP`, `Astro`, `TypeScript`
- **How it works:**
  - Creates Three.js planes mapped 1:1 to DOM image positions (`getBoundingClientRect`).
  - Uses custom GLSL shaders with uniforms for `uProgress`, `uResolution`, and grid sizing.
  - Updates mesh positions on every scroll frame based on `deltaScroll` and viewport aspect ratio.
  - Triggers shader progress animation (`uProgress` from 0 to 1) via GSAP ScrollTrigger.
- **Key code** (`media.ts` L158):
  ```ts
  observe() {
    this.scrollTrigger = gsap.to(this.material.uniforms.uProgress, {
      value: 1,
      scrollTrigger: {
        trigger: this.element,
        start: "top bottom",
        end: "bottom top",
        toggleActions: "play reset restart reset",
      },
      duration: 1.6,
      ease: "linear",
    })
  }
  ```
- **Tunables / gotchas:** Grid size uniform (`20`), shader displacement amplitude, lerp smoothing.
- **Best for:** Cutting-edge design agency portfolios, immersive WebGL galleries.

### scroll-animation/12 — WebGL Progressive Blur Scroll Effect
- **What you see:** As you scroll, images undergo progressive depth-of-field blurring and subtle scaling through a custom WebGL fragment shader.
- **Tags:** `progressive-blur`, `ogl`, `webgl-shader`, `lenis`, `scroll-driven`, `depth-of-field`, `shader-material`, `subtle-scale`
- **Stack:** `OGL`, `Lenis`, `GSAP`, `Vite`
- **How it works:**
  - Uses lightweight OGL WebGL library with a subdivided plane geometry (`50x100` segments).
  - Lenis tracks scroll position and passes offset to media components.
  - Calculates hero progress and updates `blurStrength` uniform and plane scale dynamically.
  - Fragment shader samples texture across multiple UV offsets to create hardware-accelerated progressive blur.
- **Key code** (`GL.js` L96):
  ```js
  checkHeroProgress(scroll) {
    const p = this.easeInOut(Math.min(scroll / (this.screen.height * 0.57), 1));
    let height = this.medias[0].$el.offsetHeight;
    const scale = 1 + (0.05 * p);
    this.medias[0].setScale(null, height * scale);
    this.medias[0].blurStrength = 1 - 0.8 * (1 - p);
  }
  ```
- **Tunables / gotchas:** Plane segment resolution, blur kernel iterations, scroll threshold ratio (`0.57`).
- **Best for:** Minimalist editorial galleries, smooth photo showcases.

### scroll-animation/13 — Pixel Scan Effect with vfx.js
- **What you see:** Images and headers transform with a pixelated scanning/glitch distortion effect as you scroll or load.
- **Tags:** pixelation, shader, glitch, scroll-driven, vfx-js, canvas, scanline, image-effect, distortion
- **Stack:** vfx-js, vanilla JS
- **How it works:** Uses `vfx-js` library to apply fragment shader effects on DOM elements (`img`, `h2`); sets uniform parameters (`enterTime`, `leaveTime`, `mode`) based on state.
- **Key code:**
```js
const vfx = new VFX();
vfx.add(document.querySelector('img'), { shader: 'pixelScan', mode: 'variable' });
```
- **Tunables / gotchas:** Uniform time settings control scan speed; heavy shader usage can impact mobile performance.
- **Best for:** Cyberpunk portfolios, sci-fi landing pages, experimental photo galleries.

### scroll-animation/14 — VFX.js Scroll Animation
- **What you see:** Headings distort dynamically using a custom WebGL fragment shader driven by scroll position and time.
- **Tags:** webgl, fragment-shader, scroll-driven, glsl, text-effect, vfx-js, lerp, animation
- **Stack:** vanilla JS, vfx.js
- **How it works:** Custom GLSL shader (`shaderH`) defines `inside` and `readTex` functions; updates `scroll` and `time` uniforms inside a requestAnimationFrame loop with lerp smoothing.
- **Key code:**
```js
const lerp = (a, b, t) => a * (1 - t) + b * t;
const shaderH = `precision highp float; uniform vec2 resolution; uniform float scroll;`;
```
- **Tunables / gotchas:** Lerp factor (e.g. 0.1) tunes scroll lag; requires WebGL support fallback.
- **Best for:** High-end typographic headers, interactive editorial design.

### scroll-animation/15 — Container Animation with SplitText
- **What you see:** Horizontal text scrolling inside a vertically pinned container where individual characters animate with GSAP SplitText.
- **Tags:** horizontal-scroll, pinned-scroll, split-text, gsap, scrolltrigger, characters, typography
- **Stack:** GSAP, ScrollTrigger, SplitText
- **How it works:** Pins `.Horizontal` wrapper for `+=5000px`; applies `xPercent: -100` via scrub timeline; splits text into characters and animates them relative to container animation.
- **Key code:**
```js
let split = SplitText.create(".Horizontal__text", { type: "chars, words" });
const scrollTween = gsap.to(text, { xPercent: -100, scrollTrigger: { trigger: wrapper, pin: true, end: "+=5000px", scrub: true } });
```
- **Tunables / gotchas:** Scroll distance (`+=5000px`) controls scroll speed; ensure container overflow is hidden.
- **Best for:** Storytelling landing pages, horizontal product showcases.

### scroll-animation/16 — Sticky Grid Scroll
- **What you see:** A grid layout pins to the viewport while multiple image and text cards scale and transition smoothly during scroll.
- **Tags:** sticky-grid, gsap, scrolltrigger, lenis, smooth-scroll, image-gallery, pinned-layout, stagger
- **Stack:** GSAP, ScrollTrigger, Lenis, Vite, imagesLoaded
- **How it works:** Initialises Lenis smooth scrolling synchronized with ScrollTrigger updates; uses staggered timelines to scale and reveal grid items.
- **Key code** (verbatim, `src/scripts/index.js`):
```js
        const timeline = gsap.timeline({
            scrollTrigger: {
                trigger: this.block,
                start: "top 25%", // Start when top of block hits 25% of viewport
                end: "bottom bottom", // End when bottom of block hits bottom of viewport
                scrub: true, // Smooth animation based on scroll position
            },
        })
```
- **Tunables / gotchas:** Lenis `lerp` value (0.08) balances scroll inertia; ensure images are preloaded to prevent layout jumps.
- **Best for:** Agency portfolios, editorial showcases, interactive masonry grids.

### scroll-animation/17 — Expanding Image Animation within Typography
- **What you see:** Images expand and morph within inline text block spans as the user scrolls through the typographic layout.
- **Tags:** expanding-image, typography-inline, gsap, scrolltrigger, lenis, smooth-scroll, mask-reveal
- **Stack:** GSAP, ScrollTrigger, Lenis, Flip, imagesLoaded
- **How it works:** Combines Lenis smooth scrolling with ScrollTrigger scrub timelines; uses CSS layout transformations to expand small inline image placeholders into large cards.
- **Key code** (verbatim, `js/effect-1/expandImageEffect.js`):
```js
    Flip.to(flipstate, {
      ease: 'power1.inOut',
      scrollTrigger: {
        trigger: this.wrapElement,
        start: 'clamp(top bottom)',
			  end: '+=135%',
        scrub: true
      }
    })
```
- **Tunables / gotchas:** Trigger boundaries (`top bottom` to `bottom top`) determine when image expansion triggers; keep asset aspect ratios consistent.
- **Best for:** Editorial articles, typographically driven brand statements, digital magazines.

### scroll-animation/18 — 3D Stack Motion Effect
- **What you see:** Multiple cards stack in 3D perspective space and animate sequentially with depth scaling as the user scrolls.
- **Tags:** 3d-stack, motion-effect, perspective, gsap, scrolltrigger, lenis, card-stack, depth
- **Stack:** GSAP, ScrollTrigger, Lenis, imagesLoaded
- **How it works:** Utilises `perspective` CSS and GSAP timelines with `scrub: true` over `+=150%` scroll distance; toggles content visibility on enter/leave callbacks.
- **Key code** (verbatim, `js/effect-1/stackMotionEffect.js`):
```js
    this.tl = gsap.timeline({
      defaults: {
        ease: 'power1',
      },
      scrollTrigger: {
        trigger: this.wrapElement,
        start: 'top center',
        end: '+=150%',
        scrub: true,
        // Sets opacity to 1 when the element comes into view.
        onEnter: () => gsap.set(this.contentElement, {opacity: 1}),
        onEnterBack: () => gsap.set(this.contentElement, {opacity: 1}),
        // Hides the element when it leaves the view.
        onLeave: () => gsap.set(this.contentElement, {opacity: 0}),
        onLeaveBack: () => gsap.set(this.contentElement, {opacity: 0})
      },
    })
```
- **Tunables / gotchas:** Pinning/scrubbing range (`+=150%`) affects transition pacing; ensure proper z-index layering for 3D depth perception.
- **Best for:** Feature highlight sections, interactive pricing cards, layered portfolio showcases.

### scroll-animation/19 — Connected Grid Layout Animation
- **What you see:** Grid of interior design cards with connecting lines and smooth image zoom on scroll.
- **Tags:** connected-grid, scroll-animation, lenis, gsap, image-zoom, layout-animation, grid-layout, smooth-scroll
- **Stack:** GSAP, ScrollTrigger, Lenis, imagesLoaded
- **How it works:** Lenis syncs with ScrollTrigger (`ScrollTrigger.update()`); grid items animate via ScrollTrigger with `scrub: true` and viewport triggers; CSS flex/grid layout with image inner wrappers; rAF loop.
- **Key code:**
  ```js
  lenis = new Lenis({ lerp: 0.15, smoothWheel: true });
  lenis.on('scroll', () => ScrollTrigger.update());
  const scrollFn = (time) => { lenis.raf(time); requestAnimationFrame(scrollFn); };
  requestAnimationFrame(scrollFn);
  ```
- **Tunables / gotchas:** Lerp value (0.15), ScrollTrigger start/end offsets; gotcha: ensure image container overflow hidden.
- **Best for:** Architectural portfolios, editorial galleries, agency showcases.

### scroll-animation/20 — Infinite Loop Scrolling
- **What you see:** Seamless vertical infinite loop scrolling with text marquee ("SLANT") and product images scrolling infinitely.
- **Tags:** infinite-scroll, loop-scrolling, marquee, gsap, scroll-animation, text-marquee, vertical-scroll, seamless-loop
- **Stack:** GSAP, ScrollTrigger, Lenis, imagesLoaded
- **How it works:** ScrollTrigger monitors item position with `transformOrigin` toggling on enter/leave; GSAP timeline scrubs infinite scroll offsets; CSS flex column layout.
- **Key code:**
  ```js
  scrollTrigger: {
      trigger: middleItem,
      start: 'top bottom',
      end: 'center center',
      scrub: true,
      onEnter: () => gsap.set(middleItem, {transformOrigin: '50% 0%'})
  }
  ```
- **Tunables / gotchas:** Transform origin switching (`50% 0%` vs `50% 100%`), scrub smoothness; gotcha: handle loop boundaries carefully.
- **Best for:** Typography landing pages, fashion lookbooks, brand hero sections.

### scroll-animation/21 — On-Scroll Image Layout Animations
- **What you see:** Gallery items shifting layouts dynamically using FLIP animations and pinned scroll containers as you scroll.
- **Tags:** layout-animation, flip-animation, pinned-scroll, gallery-layout, scroll-trigger, lenis, gsap, image-gallery
- **Stack:** GSAP, ScrollTrigger, Flip, Lenis, imagesLoaded
- **How it works:** Gallery container pinned via ScrollTrigger over `+=300%`; FLIP plugin records and transitions element state changes across scroll progress; Lenis smooth scroll integration.
- **Key code:**
  ```js
  const initSmoothScrolling = () => {
      lenis = new Lenis({ lerp: 0.1, smoothWheel: true });
      lenis.on('scroll', () => ScrollTrigger.update());
      gsap.ticker.add((time) => lenis.raf(time * 1000));
  };
  ```
- **Tunables / gotchas:** Pinned distance (`+=300%`), FLIP state capture timing; gotcha: refresh ScrollTrigger on window resize.
- **Best for:** Design portfolios, case study showcases, interactive editorial galleries.

### scroll-animation/22 — On-Scroll Pixelated Image Loading Effect
- **What you see:** Images load on scroll with a progressive pixelation/mosaic canvas effect that resolves into high resolution.
- **Tags:** pixelation, image-loading, canvas-effect, mosaic, scroll-trigger, gsap, lenis, canvas-2d, progressive-load
- **Stack:** GSAP, ScrollTrigger, Lenis, Canvas2D, imagesLoaded
- **How it works:** ScrollTrigger fires pixel animation method when element enters viewport (`top+=20% bottom`); HTML5 Canvas 2D context draws downsampled pixel blocks interpolating to full resolution.
- **Key code:**
  ```js
  ScrollTrigger.create({
      trigger: this.DOM.el,
      start: 'top+=20% bottom',
      onEnter: () => { this.animatePixels(); }
  });
  ```
- **Tunables / gotchas:** Pixel block size, interpolation duration; gotcha: adjust canvas for high-DPI (Retina) screens.
- **Best for:** Art galleries, photography portfolios, teaser reveals.

### scroll-animation/23 — Text Repetition Scroll Effect | Demo 3
- **What you see:** Massive repeating typography ("OZRA", "BABO") duplicated in stacked rows shifting horizontally/vertically on scroll.
- **Tags:** text-repetition, scroll-effect, typography, marquee, gsap, text-parallax, repeat-text, scroll-trigger
- **Stack:** GSAP
- **How it works:** Word elements duplicated and stacked; JS calculates dynamic `marginTop` and `paddingBottom` based on word count and increment; GSAP timeline translates text spans.
- **Key code:**
  ```js
  const paddingBottomMarginTop = getHeight(this.DOM.el) * Math.floor(this.totalWords/2) * this.tyIncrement/100;
  gsap.set(this.DOM.el, {
      marginTop: paddingBottomMarginTop,
      paddingBottom: paddingBottomMarginTop
  });
  ```
- **Tunables / gotchas:** `tyIncrement`, word repetition count, translation speed; gotcha: manage container overflow.
- **Best for:** Bold typographic hero sections, editorial headings, kinetic branding.

### scroll-animation/24 — Animated Continuous Sections with GSAP Observer
- **What you see:** Fullscreen sections transitioning vertically with staggered text/image reveals and smooth container sliding.
- **Tags:** fullscreen-sections, section-transition, gsap-observer, stagger, text-splitting, page-transition, scroll-observer
- **Stack:** GSAP, SplitText
- **How it works:** GSAP timeline controls section visibility (`autoAlpha`), outer/inner wrapper `yPercent` translations (`-100%` vs `100%`), and image parallax (`yPercent: -15`); active index tracking.
- **Key code:**
  ```js
  tl = gsap.timeline({
      defaults: { duration: 1.25, ease: "power1.inOut" },
      onComplete: () => animating = false
  });
  ```
- **Tunables / gotchas:** Transition duration (1.25s), easing (`power1.inOut`), parallax factor (`dFactor`); gotcha: debounce triggers during animation.
- **Best for:** Presentation decks, immersive product landing pages, portfolio section switchers.

### scroll-animation/25 — Background Shift with CSS Blend Modes | Demo 3
- **What you see:** A scrolling section where background images and colors dynamically shift and invert using CSS blend modes as elements pass through.
- **Tags:** background-shift, blend-modes, mix-blend-mode, scrolling, parallax, color-inversion, sticky-section
- **Stack:** GSAP, Locomotive Scroll, imagesLoaded
- **How it works:** CSS `mix-blend-mode` (difference/overlay) on layered elements over scrolling imagery; Locomotive Scroll drives inertia; GSAP triggers state changes and parallax offsets on scroll progress.
- **Key code:**
```css
.shift__layer-inner {
  mix-blend-mode: difference;
}
```
- **Tunables / gotchas:** Blend mode performance varies on mobile GPUs; provide fallback background colors.
- **Best for:** Editorial landing pages, high-end creative portfolios.

### scroll-animation/26 — 3D Folded Layout | Demo 3
- **What you see:** Multi-panel layout with 3D folding origami-like transitions and perspective transforms responsive to mouse movement and scroll.
- **Tags:** 3d-fold, origami-layout, perspective, css-3d, mouse-follow, scroll-driven, transform-style
- **Stack:** imagesLoaded (Vanilla JS)
- **How it works:** Containers use `transform-style: preserve-3d`; custom lerp engine in `follow.js` tracks mouse/scroll coordinates; rAF updates CSS 3D `rotateX`/`rotateY` matrices dynamically.
- **Key code** (verbatim, `js/follow.js`):
```js
    state.targetScroll = -(
      document.documentElement.scrollTop || document.body.scrollTop
    );

    state.scroll += lerp(state.scroll, state.targetScroll, 0.1, 0.0001);

    insideFold.updateScrollStyles(state.scroll);
    insideFold.updateFoldTransforms();

    requestAnimationFrame(tick);
```
- **Tunables / gotchas:** Heavy GPU utilization with deep 3D nesting; limit nesting on mobile devices.
- **Best for:** Product showcases, art galleries, immersive agency headers.

### scroll-animation/27 — Animating SVG Text on a Path
- **What you see:** SVG text flows dynamically along curved paths, shifting offsets and distorting via SVG filters based on page scroll.
- **Tags:** svg-text, text-on-path, svg-filter, scroll-driven, path-animation, displacement
- **Stack:** imagesLoaded
- **How it works:** SVG `<textPath>` bound to curved `<path>`; rAF loop tracks `pageYOffset` with lerp smoothing to update `startOffset`; SVG displacement filters tied to scroll velocity.
- **Key code:**
```js
const currentOffset = this.computeOffset();
this.startOffset.value = !this.entered ? currentOffset : lerp(this.startOffset.value, currentOffset, this.startOffset.amt);
this.DOM.textPath.setAttribute('startOffset', this.startOffset.value);
```
- **Tunables / gotchas:** Complex SVG filters cause paint overhead; keep filter primitives streamlined.
- **Best for:** Typographic branding, editorial headers, scroll storytelling.

### scroll-animation/28 — Fullscreen Scrolling Slideshow
- **What you see:** Immersive full-screen slide transitions with split-text character animations, image scale/translate effects, and custom cursor feedback.
- **Tags:** fullscreen-slideshow, split-text, gsap-timeline, image-reveal, cursor-follow, stagger
- **Stack:** GSAP, SplitType, imagesLoaded
- **How it works:** Slides stacked with image wrappers and text split into `.char`; GSAP timeline sequences entrance/exit with `yPercent`, scaleY, and clip-path; custom cursor tracks mouse.
- **Key code:**
```js
tl.addLabel('start', 0)
  .to(slide.DOM.img, { yPercent: 0 }, 'start')
  .to(slide.DOM.imgInner, { yPercent: 0, scaleY: 1 }, 'start');
```
- **Tunables / gotchas:** Recalculate SplitType on window resize to prevent broken line wrapping.
- **Best for:** Photography portfolios, fashion lookbooks, showcases.

### scroll-animation/29 — Pinned Image Mask Reveal on Scroll
- **What you see:** Multi-column layout where image panels are pinned with ScrollTrigger and reveal through smooth clip-path mask expansions on scroll.
- **Tags:** pinned-scroll, clip-path-mask, gsap-scrolltrigger, image-reveal, scroll-driven, sticky-sidebar
- **Stack:** GSAP, ScrollTrigger, Lenis
- **How it works:** ScrollTrigger pins right column (`.arch__right`) during section scroll; `clip-path: inset(...)` animates from initial box to full reveal; scrub-enabled timeline binds progress.
- **Key code:**
```js
const mainTimeline = gsap.timeline({
  scrollTrigger: {
    trigger: ".arch", start: "top top", end: "bottom bottom", pin: ".arch__right", scrub: true
  }
});
```
- **Tunables / gotchas:** Requires correct container height and avoiding layout shifts from dynamic images.
- **Best for:** Case study showcases, feature breakdowns, editorial pages.

### scroll-animation/30 — One Element Scroll
- **What you see:** Streamlined scroll choreography where a single focal element morphs, scales, and repositions across distinct viewport steps.
- **Tags:** one-element-scroll, gsap-scrolltrigger, element-morphing, scroll-driven, lenis-smooth-scroll
- **Stack:** GSAP, ScrollTrigger, Flip, Lenis, imagesLoaded
- **How it works:** Lenis smooth scrolling synced with GSAP ticker (`lenis.raf`); ScrollTrigger instances track `[data-step]` attributes across viewport triggers with scrub timelines.
- **Key code:**
```js
const lenis = new Lenis({ lerp: 0.1 });
lenis.on('scroll', ScrollTrigger.update);
gsap.ticker.add(time => { lenis.raf(time * 1000); });
```
- **Tunables / gotchas:** Adjust Lenis lerp (`0.1`) based on mouse vs touch input devices.
- **Best for:** Scrollytelling presentations, interactive product guides.

### scroll-animation/31 — Dual Wave Text Animation
- **What you see:** Dual text columns wave vertically across the screen following sine wave scroll math, revealing matching image thumbnails.
- **Tags:** text-animation, scroll-driven, dual-wave, marquee, sine-wave, image-preview, gsap, scrolltrigger
- **Stack:** GSAP, ScrollTrigger, Lenis, Vite
- **How it works:** ScrollTrigger monitors scroll progress; custom math calculates horizontal offsets using sine waves; synchronizes image thumbnail display.
- **Key code:**
```js
this.scrollTrigger = ScrollTrigger.create({
  trigger: this.wrapper,
  start: "top bottom",
  end: "bottom top",
  onUpdate: (self) => this.handleScroll(self),
});
```
- **Tunables / gotchas:** Wave amplitude, frequency, scroll multiplier.
- **Best for:** Typography showcases, portfolio hero sections.

### scroll-animation/32 — Horizontal Scroll Marquee Demo
- **What you see:** Pinned horizontal image scroll paired with infinite marquee rows and smooth card scaling on scroll.
- **Tags:** horizontal-scroll, pinned-section, marquee, image-pin, gsap, scrolltrigger, flip, infinite-scroll
- **Stack:** GSAP, ScrollTrigger, Flip
- **How it works:** Pins wrapper during vertical scroll; translates inner tracks horizontally via GSAP set; handles image clone pinning and Flip plugin transitions.
- **Key code:**
```js
gsap.set(".horizontal-scroll-wrapper", {
  x: `${-66.67 * horizontalProgress}%`,
})
```
- **Tunables / gotchas:** Scroll length multiplier (`window.innerHeight * 5`), speed ratios.
- **Best for:** Agency portfolios, gallery showcases.

### scroll-animation/33 — SVG Path Draw Spotlight Demo
- **What you see:** An organic orange curved path draws itself smoothly across the screen on scroll, linking interactive sections and illustrations.
- **Tags:** svg-path-draw, line-animation, scroll-driven, stroke-dasharray, scrub, gsap, scrolltrigger, spotlight
- **Stack:** GSAP, ScrollTrigger
- **How it works:** Measures SVG path length (`getTotalLength()`); sets `strokeDasharray` and `strokeDashoffset`; scrubs `strokeDashoffset` from length to 0 via ScrollTrigger.
- **Key code** (verbatim, `script.js`):
```js
	gsap.to(path, {
		strokeDashoffset: 0,
		ease: 'none',
		scrollTrigger: {
			trigger: '.spotlight',
			start: 'top top',
			end: 'bottom bottom',
			scrub: true,
		},
	})
```
- **Tunables / gotchas:** Path length, scrub sensitivity, trigger bounds.
- **Best for:** Storytelling pages, product feature explanations.

### scroll-animation/34 — Animmaster Sky Window Parallax
- **What you see:** A 3D airplane window frame pinned while clouds and sky parallax through it during scroll, creating a window-into-the-clouds effect.
- **Tags:** perspective-3d, pinned-section, cloud-parallax, window-effect, scroll-driven, gsap, scrolltrigger, lenis
- **Stack:** GSAP, ScrollTrigger, Lenis
- **How it works:** Pins hero section for multiple viewport heights (`window.innerHeight * 3`); scales and translates sky container inside window container on scroll progress.
- **Key code:**
```js
ScrollTrigger.create({
  trigger: ".hero",
  start: "top top",
  end: () => `+=${window.innerHeight * 3}`,
  pin: true
})
```
- **Tunables / gotchas:** Pin duration (`* 3`), parallax translation offsets.
- **Best for:** Immersive intro sections, narrative landing pages.

### scroll-animation/35 — Pinned Multi-Icon Hero Sequence
- **What you see:** Floating colored app icons transform and scale in a pinned container while header copy fades and shifts upward on scroll.
- **Tags:** pinned-section, icon-transform, scroll-driven, sticky-header, stagger, gsap, scrolltrigger, hero-animation
- **Stack:** GSAP, ScrollTrigger
- **How it works:** Pins hero section for `window.innerHeight * 8`; calculates progress fractions to move headers, scale and cluster animated icons.
- **Key code:**
```js
const headerMoveY = -50 * headerProgress;
gsap.set(heroHeader, {
  transform: `translate(-50%, calc(-50% + ${headerMoveY}px))`
})
```
- **Tunables / gotchas:** Pin length multiplier, progress checkpoints.
- **Best for:** SaaS feature introductions, product landing hero sections.

### scroll-animation/36 — Next.js Multi-Row Project Grid
- **What you see:** Multiple image/project rows scrolling and translating across the screen in opposite directions in a Next.js app.
- **Tags:** react-scroll, grid-scroll, multi-row, marquee, nextjs, gsap, lenis, image-grid
- **Stack:** GSAP, Lenis, React
- **How it works:** React component references rows via `useRef`; hooks into Lenis / scroll events to update row translation transforms on render loop.
- **Key code:**
```js
ref={(el) => {
  if (el) rowsRef.current[rowIndex] = el;
}}
```
- **Tunables / gotchas:** Translation speeds, row direction vectors.
- **Best for:** Agency work grids, portfolio archives.

### scroll-animation/37 — ASCII Image Reveal Effect
- **What you see:** Images sample into ASCII character grids (`........:::=+xX#0369`), scrambling temporarily into noise blocks before settling into high-contrast ASCII art portraits as you scroll.
- **Tags:** ascii, canvas, image-reveal, text-art, procedural, sampling, scramble, retro
- **Stack:** Canvas2D
- **How it works:** 
  - Measures monospace font width/height to compute exact aspect-correct grid dimensions (`ASPECT_WIDTH`/`ASPECT_HEIGHT`).
  - Samples image pixel data using an offscreen canvas `getImageData` to compute brightness values per cell.
  - Maps luminance to an ASCII character ramp, animating random character scrambling via `setTimeout` intervals per cell.
  - Triggers the final settled ASCII render once all cells finish their scramble count.
- **Key code:** (`script.js` L156)
```js
          scrambleState[cellIndex] = 0;
          settledCount++;
          if (settledCount === totalCells) scheduleImageReveal(canvas);
        } else {
          drawCharacter(
            ctx,
            col,
            row,
            denseChars[Math.floor(Math.random() * denseChars.length)],
          );
          scrambleState[cellIndex] = SCRAMBLE_COUNT;
        }
      },
      staggerDelay + i * CELL_APPEAR_MS,
```
- **Tunables / gotchas:** Grid density (`ASCII_COLUMNS`), font size (`FONT_SIZE`), character ramp string, and scramble count/speed.
- **Best for:** Retro-futuristic portfolios, tech art pieces, and creative image preloading screens.

### scroll-animation/38 — MaximaTherapy Sticky Cards
- **What you see:** Pinned section where cards scale up and slide into view, followed by a dramatic 3D card flip with elastic easing revealing reverse-side details tilted at varying angles.
- **Tags:** scroll-triggered, pinned, 3d-flip, elastic, sticky-cards, gsap, lenis, perspective
- **Stack:** GSAP, ScrollTrigger, Lenis
- **How it works:** 
  - Initializes smooth scrolling via Lenis, synchronized with GSAP's ticker and `ScrollTrigger.update`.
  - Pins the `.hero` section across a computed scroll distance (`TOTAL_SCROLL_SVH`).
  - Maps scroll progress to vertical card translation and headline movement during entry.
  - Triggers a staggered 3D card flip (`rotationY: 180` to `0`) with custom elastic easing and individual tilt angles (`rotationZ`).
- **Key code:** (`script.js` L46)
```js
const revealBackCards = () => {
  gsap.to(frontStickyCard, {
    rotationY: 180,
    duration: 1,
    ease: "elastic.out(1,0.5)",
  });
  backStickyCards.forEach((card, i) => {
    gsap.to(card, {
      rotationY: 0,
      rotationZ: cardFlipTiltAngles[i],
      duration: 1,
      ease: "elastic.out(1,0.5)",
    });
  });
};
```
- **Tunables / gotchas:** Elastic bounce parameters (`elastic.out(1,0.5)`), tilt angle arrays, and scroll length multipliers (`window.innerHeight`).
- **Best for:** Interactive service showcases, feature card presentations, and immersive landing pages.

### scroll-animation/39 — Component Demo
- **What you see:** A spotlight container pins to the viewport while scattered floating feature badges coalesce towards the center into a unified search bar UI layout as the user scrolls.
- **Tags:** scroll-driven, pinned, layout-transition, morphing, spotlight, gsap, sticky
- **Stack:** GSAP, ScrollTrigger
- **How it works:** 
  - Pins `.spotlight` for `3 * window.innerHeight` using a scrubbed `ScrollTrigger` instance.
  - Dynamically calculates percentage-based start coordinates and dimensions for floating badges (`.feature` and `.feature-bg`).
  - Interpolates positions, border radiuses, and border widths toward central search bar coordinates based on scroll progress.
  - Fades out secondary feature content during the initial scroll threshold (`progress <= 0.1`).
- **Key code:** (`script.js` L70)
```js
			if (progress <= 0.5) {
				const featureProgress = progress / 0.5

				features.forEach((feature, index) => {
					const original = featureStartPositions[index]
					gsap.set(feature, {
						top: `${original.top + (50 - original.top) * featureProgress}%`,
						left: `${original.left + (50 - original.left) * featureProgress}%`,
					})
				})
```
- **Tunables / gotchas:** Spotlight scroll multiplier (`3`), starting coordinate array, and interpolation speed thresholds.
- **Best for:** Feature discovery sections, interactive hero sections, and product capability showcases.

### scroll-animation/40 — Component Demo
- **What you see:** A pinned container presents three joined cards that dynamically adjust their width, expand their container gaps, and round their border radiuses as scroll progress advances.
- **Tags:** scroll-driven, pinned, card-expansion, layout-morph, sticky, gsap, scrolltrigger
- **Stack:** GSAP, ScrollTrigger, Flip
- **How it works:** 
  - Pins `.sticky` container across `4 * window.innerHeight` with scrubbed progression.
  - Maps scroll progress between `0.1` and `0.25` to animate sticky header translateY and opacity.
  - Anims container width from `75%` down to `60%` using `gsap.utils.mapRange`.
  - Triggers gap and border-radius transitions (`gap: 20px`, `borderRadius: 20px`) past the `0.35` scroll threshold using boolean flags to prevent redundant tweens.
- **Key code:** (`script.js` L67)
```js
					if (progress >= 0.35 && !isGapAnimationCompleted) {
						gsap.to(cardContainer, {
							gap: '20px',
							duration: 0.5,
							ease: 'power3.out',
						})

						gsap.to(['#card-1', '#card-2', '#card-3'], {
							borderRadius: '20px',
							duration: 0.5,
							ease: 'power3.out',
						})

						isGapAnimationCompleted = true
					}
```
- **Tunables / gotchas:** MatchMedia breakpoints (`min-width: 1000px`), threshold constants (`0.35`), and container width percentages.
- **Best for:** Bento grid showcases, responsive card decks, and interactive pricing tables.

### scroll-animation/41 — ScrollTrigger Clip-mask Animation
- **What you see:** A striking editorial intro where a masked central image (clipped via polygon with a tilted rotation) expands to full screen while giant background title letters scale and separate horizontally on scroll, revealing subsequent image rows and narrative history text below.
- **Tags:** clip-path-reveal, scroll-pinned, letter-scaling, scrub-animation, editorial-layout, image-mask, gsap-scrolltrigger, split-heading
- **Stack:** GSAP (3.12.2), ScrollTrigger, HTML5, CSS3
- **How it works:** 
  - Dynamic body height calculation combining content height, viewport height, and extra scroll buffer.
  - Pinned/absolute layout switching via custom ScrollTrigger lifecycle hooks (`onEnter` and `onLeaveBack`).
  - Dual header letter elements moving in opposite horizontal directions (`innerWidth * 3`) while scaling up 10x.
  - Simultaneous polygon `clip-path` reset from inset box to full rectangle and rotation flattening from `30deg` to `0deg`.
  - Image scaling down from `scale(2)` to `scale(1)` mapped to the same scrub timeline.
- **Key code:**
```javascript
ScrollTrigger.create({
    trigger: ".website-content",
    start: "-0.1% top",
    end: "bottom bottom",
    onEnter: () => {
        gsap.set(".website-content", { position: 'absolute', top: '195%' });
    },
    onLeaveBack: () => {
        gsap.set(".website-content", { position: 'fixed', top: '0' });
    }
});
```
- **Tunables / gotchas:** Body height calculation must account for dynamic container sizes; clipping coordinates (`clip-path`) need precise initial polygon alignment.
- **Best for:** Luxury brand sites, portfolio landing pages, immersive editorial stories.

### scroll-animation/42 — Orchestra 3D Scroll Animation
- **What you see:** An immersive 3D scene where multiple textured cubes fly, rotate, and reorient across the viewport during a pinned scroll sequence, accompanied by smooth scaling headers and blur transitions powered by Lenis smooth scrolling.
- **Tags:** 3d-cubes, scroll-pinned, lenis-smooth-scroll, transform-3d, scroll-interpolation, blur-transition, css-3d-transforms, parallax-cubes
- **Stack:** GSAP (3.12.5), ScrollTrigger, Lenis (1.1.19), Vanilla JS, CSS 3D
- **How it works:**
  - Integrates Lenis smooth scrolling synced with `gsap.ticker` and `ScrollTrigger.update`.
  - Pin-zones spanning 4x viewport height with custom `onUpdate` scrub calculations computing linear interpolations (`interpolate()`) across progress fractions.
  - Six CSS 3D cubes dynamically populated with image textures on all 6 faces using data imported from `cubesData.js`.
  - Phase-based transforms updating top/left positions, depth (`z`), and 3D rotations (`rotateX`, `rotateY`, `rotateZ`) plus secondary rotations for specific cubes.
  - Dynamic blur and scale transitions on headers (`header-1` fading out, `header-2` fading in) synchronized via scroll progress checkpoints.
- **Key code:**
```javascript
const interpolate = (start, end, progress) => {
  return start + (end - start) * progress;
};
// Inside ScrollTrigger onUpdate:
const currentTop = interpolate(initial.top, final.top, firstPhaseProgress);
const currentRotateX = interpolate(initial.rotateX, final.rotateX, firstPhaseProgress);
cube.style.transform = `
    translate3d(-50%, -50%, ${currentZ}px)
    rotateX(${currentRotateX}deg)
    rotateY(${currentRotateY + additionalRotation}deg)
    rotateZ(${currentRotateZ}deg)
`;
```
- **Tunables / gotchas:** Requires hardware acceleration (`transform-style: preserve-3d`) and careful performance tuning during intensive `onUpdate` recalculations.
- **Best for:** Immersive agency websites, product showcases, interactive storytelling experiences.

### scroll-animation/43 — OrkenWorld Scroll Animation
- **What you see:** A pinned section where scrolling triggers a randomized triangular grid fill on dual canvas layers with orange accent tones.
- **Tags:** canvas-grid, randomized-reveal, sticky-pin, scroll-driven, triangle-morph, gsap, lenis, geometric-animation, 2d-canvas
- **Stack:** GSAP, ScrollTrigger, Lenis, HTML5 Canvas 2D
- **How it works:** Dual stacked canvases (`.outline-layer`, `.fill-layer`) initialized with DPR scaling; triangles generated in a staggered grid randomized via Fisher-Yates shuffle; ScrollTrigger progress maps threshold >0.65 to scale triangles up via `requestAnimationFrame`.
- **Key code:**
```js
const animationProgress = scrollProgress <= 0.65 ? 0 : (scrollProgress - 0.65) / 0.35;
triangleStates.forEach((state, key) => {
  const shouldBeVisible = state.order <= animationProgress;
  state.scale += ((shouldBeVisible ? 1 : 0) - state.scale) * 0.15;
});
```
- **Tunables / gotchas:** `triangleSize` (150px), `animationSpeed` (0.15), canvas DPR scaling required for crisp rendering.
- **Best for:** Brand intros, storytelling hero sections, geometric transitions.

### scroll-animation/44 — Lusion 3D Cards
- **What you see:** Playing cards spread out horizontally on scroll, then independently rotate and 3D flip to reveal back details.
- **Tags:** 3d-cards, card-spread, card-flip, scroll-driven, sticky-pin, perspective, gsap, lenis, interactive-cards
- **Stack:** GSAP, ScrollTrigger, Lenis
- **How it works:** Section pinned for 3x window height; horizontal spread triggered in first window height; individual card 3D rotations calculated via progress ranges (`startOffset` to `endOffset`) applying `rotateY` transforms.
- **Key code:**
```js
const frontRotation = -180 * animationProgress;
const backRotation = 180 - 180 * animationProgress;
frontEl.style.transform = `rotateY(${frontRotation}deg)`;
backEl.style.transform = `rotateY(${backRotation}deg)`;
```
- **Tunables / gotchas:** `totalScrollHeight` (window.innerHeight * 3), rotation arrays `[-15, -7.5, 7.5, 15]`, stagger offsets.
- **Best for:** Portfolio card grids, interactive product showcases, feature highlights.

### scroll-animation/45 — KVS Studio Scroll-Powered Image Reveal
- **What you see:** Stacked editorial images dissolve and reveal through a scrolling ASCII/character scatter band matrix overlay.
- **Tags:** text-dissolve, character-scatter, image-reveal, sticky-pin, scroll-driven, clip-path, ascii-effect, gsap, lenis
- **Stack:** GSAP, ScrollTrigger, Lenis
- **How it works:** Grid of DOM div cells populated with random ASCII characters; scroll progress calculates a vertical dissolve band center with hash-based scatter offsets; image clip-paths adjust sequentially.
- **Key code:**
```js
const rawDistance = Math.abs(cell.normalizedY - bandCenterY);
const scatterStrength = gsap.utils.clamp(0.3, 1, rawDistance / 0.025);
const isVisible = (1 - normalizedDistance)**2 > cellVisibilityRandom[i] * 0.65;
dissolveCellElements[i].style.visibility = isVisible ? "visible" : "hidden";
```
- **Tunables / gotchas:** `dissolveCellSize` (16px), scatter intensity, high DOM element count per cell grid.
- **Best for:** High-end design studios, immersive portfolios, artistic image transitions.

### scroll-animation/46 — Scroll Wave Image Gallery
- **What you see:** Vertical image gallery where items oscillate horizontally in sine waves and clip horizontally based on viewport center distance.
- **Tags:** scroll-wave, sine-wave, image-gallery, clip-path-inset, scroll-driven, trigonometric-motion, gsap, lenis
- **Stack:** GSAP, ScrollTrigger, Lenis
- **How it works:** Dynamic generation of image items with varying aspect ratios; `ScrollTrigger.create` tracks each item's viewport progress, computing combined sine wave offsets (`base`, `flow`, `detail`) and inset clip amounts.
- **Key code** (verbatim, `script.js`):
```js
  ScrollTrigger.create({
    trigger: imageItem,
    start: "top bottom",
    end: "bottom top",
    onUpdate: ({ progress }) => {
      const { base, flow, detail } = CONFIG.waves;
      const vw = window.innerWidth;

      const baseWave = Math.sin(
        normalizedIndex * base.freq + (1 - progress) * base.speed + base.phase,
      );
```
- **Tunables / gotchas:** Wave frequencies, amplitudes, `clipMax` (20), responsive resize handling.
- **Best for:** Dynamic photo streams, mood boards, editorial feeds.

### scroll-animation/47 — SenseiTech Scroll Animation
- **What you see:** Pinned spotlight section where four images animate upwards from below into stacked positions with cubic easing.
- **Tags:** image-stack, staged-reveal, sticky-pin, scroll-driven, cubic-easing, gsap, lenis, hero-animation
- **Stack:** GSAP, ScrollTrigger, Lenis
- **How it works:** Container pinned for 6x window height; progress mapped into distinct phases where images transition from initial offset Y to final staggered layout coordinates using cubic ease-out formulas.
- **Key code:**
```js
const linearProgress = (progress - phase1Start) / (phase1End - phase1Start);
phase1Progress = 1 - Math.pow(1 - linearProgress, 3);
y = 200 - phase1Progress * 250;
gsap.set(img, { transform: `translate(${x}%, ${y}%) rotate(${rotation}deg)` });
```
- **Tunables / gotchas:** `phaseOneStartOffsets`, final position coordinate arrays, pin spacing synchronization.
- **Best for:** Agency landing pages, multi-feature breakdowns, hero showcases.

### scroll-animation/48 — Lottie Scroll Animation
- **What you see:** Hero image scales down on scroll while a Lottie animation scrubs frames and shifts vertically with direction-aware 3D rotation.
- **Tags:** lottie-scroll, frame-scrubbing, image-scale, 3d-rotation, direction-aware, gsap, lenis, lottie-web
- **Stack:** GSAP, ScrollTrigger, Lenis, Lottie-web
- **How it works:** Lenis tracks scroll direction; Lottie animation frames are scrubbed directly based on scroll distance offset; image width scales down, and container translates/rotates on Y axis.
- **Key code:**
```js
const scrollDistance = self.scroll() - self.start;
const frame = Math.floor(scrollDistance / 3) % lottieAnimation.totalFrames;
lottieAnimation.goToAndStop(frame, true);
gsap.set(lottieContainer, { rotateY: scrollDirection === "up" ? -180 : 0 });
```
- **Tunables / gotchas:** `pixelsPerFrame` (3), Lottie JSON asset loading path, animation pause flags during scroll transitions.
- **Best for:** Interactive storytelling, vector animation integration, product explainers.

### scroll-animation/49 — Seamless Infinite Scroll with Parallax & Marquee
- **What you see:** Infinite scrolling page sections with vertical parallax images and scaling SVG marquees driven by Lenis and GSAP ScrollTrigger.
- **Tags:** infinite-scroll, smooth-scroll, parallax, marquee, scaling, vertical-scroll, gsap-scrolltrigger, lenis
- **Stack:** GSAP, ScrollTrigger, Lenis
- **How it works:** Sets up Lenis with `infinite: true`, maps scroll via `ScrollTrigger.scrollerProxy` with transform pin type; attaches mandatory scroll snapping; animates image `yPercent` and SVG marquee scale from before to after values on scroll scrub.
- **Key code** (verbatim, `scripts.js`):
```js
    ScrollTrigger.scrollerProxy(wrapper, {
        scrollTop(value) {
            // setter: ScrollTrigger wants to set scrollTop (for snapping, etc.)
            if (arguments.length) {
                lenis.scrollTo(value, { immediate: true });
            } else {
                // getter: ScrollTrigger wants current scrollTop
                // Lenis versions vary, this is the most compatible pattern:
                return lenis.scroll;
            }
        },
```
- **Tunables / gotchas:** Lenis infinite wrapper height sync; scrollerProxy setup for virtual scrolling.
- **Best for:** Infinite portfolio feeds, storytelling landing pages.

### scroll-animation/50 — Hypnotic Image Gallery Layout Transitions
- **What you see:** Gallery images morphing between layout structures using GSAP Flip while side previews and minimaps translate on scroll.
- **Tags:** image-gallery, layout-transition, gsap-flip, minimap, scroll-translate, custom-ease, interactive
- **Stack:** GSAP, Flip, CustomEase, ScrollToPlugin, Lenis
- **How it works:** Captures element states with `Flip.getState()`, updates CSS layout classes, and animates with a custom "hop" ease; listens to window scroll when in layout-2 to proportionally translate gallery and minimap containers.
- **Key code** (verbatim, `script.js`):
```js
  Flip.from(state, {
    duration: 1.5,
    ease: "hop",
    stagger: staggerValue,
  });

  activeLayout = newLayout;

  if (newLayout === "layout-2-gallery") {
    gsap.to([imgPreviews, minimap], {
      autoAlpha: 1,
```
- **Tunables / gotchas:** Flip layout DOM structure stability; scroll listener cleanup when switching away from layout-2.
- **Best for:** Creative agency portfolios, image showcase switchers.

### scroll-animation/51 — Clayboan Text Split & Image Mask Scroll
- **What you see:** Character-by-character staggered text reveal with `SplitText` paired with dynamic polygon clip-path image masking on scroll.
- **Tags:** text-split, char-reveal, clip-path-mask, polygon-clip, scrub-animation, gsap-scrolltrigger, lenis
- **Stack:** GSAP, ScrollTrigger, SplitText, Lenis
- **How it works:** Splits headings into characters using `SplitText` and animates `y` per character via staggered ScrollTriggers; applies polygon `clip-path` animations to item images entering and leaving the viewport.
- **Key code:**
```js
split.chars.forEach((char, index) => {
  ScrollTrigger.create({ trigger: item, start: `top+=${index * 25 - 250} top`, scrub: 1, animation: gsap.fromTo(char, { y: "125%" }, { y: "0%", ease: "none" }) });
});
```
- **Tunables / gotchas:** Character index offset calculations; clip-path polygon coordinate interpolation.
- **Best for:** Typography-heavy landing pages, editorial showcases.

### scroll-animation/52 — HeureBleue Zooming Grid Scroll
- **What you see:** A central gallery wrapper scaling up dramatically with side columns translating vertically and a main image scaling down on scroll.
- **Tags:** zooming-grid, scale-effect, column-parallax, center-zoom, scroll-scrub, grid-animation, lenis
- **Stack:** GSAP, ScrollTrigger, Lenis
- **How it works:** Uses a global `ScrollTrigger` tied to `.ws`, calculates progress from 0 to 1, applies dynamic transform scaling to `.gallery-wrapper`, vertical translation to side columns, and inverse scaling to the main image.
- **Key code:**
```js
ScrollTrigger.create({
  trigger: ".ws", start: "top bottom", end: "bottom bottom", scrub: 1,
  onUpdate: (self) => {
    galleryWrapper.style.transform = `translate(-50%, -50%) scale(${1 + self.progress * 2.65})`;
  }
});
```
- **Tunables / gotchas:** Responsive maxScale factor adjustment for mobile vs desktop screen widths.
- **Best for:** Immersive product reveals, zoom transition galleries.

### scroll-animation/53 — 3D Grid Multi-Mask Scroll Reveal
- **What you see:** Grid images revealing themselves through a sequential 3x3 grid of polygon clip-path animated mask blocks on scroll.
- **Tags:** grid-reveal, multi-mask, clip-path-grid, sequential-animation, staggered-reveal, gsap-scrolltrigger
- **Stack:** GSAP, ScrollTrigger, Lenis
- **How it works:** Programmatically appends 9 `.mask` divs to each image container, sets initial zero clip-paths, and runs a GSAP timeline triggered by row position with staggered animations across mask groups.
- **Key code:**
```js
animationOrder.forEach((targets, index) => {
  tl.to(targets.map(cls => img.querySelector(cls)), {
    clipPath: (i, el) => finalClipPaths[Array.from(masks).indexOf(el)],
    duration: 0.5, ease: "power2.out", stagger: 0.1
  }, index * 0.125);
});
```
- **Tunables / gotchas:** Dynamic mask DOM generation count; precise polygon coordinates for 3x3 grid alignment.
- **Best for:** Image gallery grid reveals, portfolio item entrances.

### scroll-animation/54 — Physics Footer Particle Explosion
- **What you see:** Floating thumbnail images bursting outward like an explosion of particles when scrolling down to the footer.
- **Tags:** particle-explosion, physics-simulation, footer-trigger, image-particles, custom-physics, react-hooks
- **Stack:** React, Next.js
- **How it works:** Monitors footer bounding rect on window scroll; triggers particle creation and a `requestAnimationFrame` loop updating velocity, gravity, friction, and rotation for each particle element.
- **Key code:**
```js
const animate = () => {
  particlesRef.current.forEach((particle) => particle.update());
  if (particlesRef.current.every((p) => p.y > container.offsetHeight / 2)) { cancelAnimationFrame(animationId); return; }
  animationId = requestAnimationFrame(animate);
};
```
- **Tunables / gotchas:** Gravity and friction tuning; resetting explosion trigger state after completion delay.
- **Best for:** Playful footers, celebratory micro-interactions.

### scroll-animation/56 — Fall Text Reveal
- **What you see:** As the user scrolls, headline words drop down and scatter from top to bottom with colored accent boxes attached.
- **Tags:** text-reveal, scroll-animation, split-text, word-fall, stagger, gsap-scrolltrigger, motion, typography
- **Stack:** React, Next.js, GSAP, ScrollTrigger, SplitText, Tailwind
- **How it works:** Splits headline into words via SplitText, creates dynamic DOM color boxes per word, and animates `y`/`x`/`rotation` via GSAP timeline.
- **Key code:**
```js
const tl = gsap.timeline({
    scrollTrigger: { trigger: element, start: "top 80%", end: "bottom 30%" },
    delay: delay,
    onComplete: () => colorBoxes.forEach(b => b.style.display = "none")
}).to(colorBoxes, {
    y: () => gsap.utils.random(1200, 1600),
    x: () => gsap.utils.random(-150, 150),
    rotation: () => gsap.utils.random(-360, 360),
    duration: 1, ease: "power2.in", stagger: 0.02
})
```
- **Tunables / gotchas:** Random offset range, stagger timing, container padding to prevent layout clipping.
- **Best for:** Hero sections, impactful headlines, creative landing pages.

### scroll-animation/57 — Pixelated Image Scroll Reveal
- **What you see:** Images load initially pixelated and progressively resolve into sharp clarity as they scroll into view.
- **Tags:** pixel-art, canvas-rendering, image-reveal, scroll-animation, progressive-load, pixelate, texture, gsap
- **Stack:** React, Next.js, GSAP, ScrollTrigger, Canvas2D, Tailwind
- **How it works:** Draws image onto an HTML5 canvas scaled down using stepped pixel sizes (`pxSteps`), triggering step progression via ScrollTrigger `onEnter`.
- **Key code:**
```js
const animatePixels = () => {
  if (state.pxIndex < pxSteps.length) {
    setTimeout(() => {
      render()
      state.pxIndex++
      animatePixels()
    }, state.pxIndex === 0 ? initialDelay : speed)
  }
}
```
- **Tunables / gotchas:** Step array values, step interval speed, crossOrigin handling for images.
- **Best for:** Art portfolios, photography sites, retro aesthetics.

### scroll-animation/58 — Abstract Floating Cards Assembly
- **What you see:** Scattered floating abstract cards with randomized rotations converge from viewport corners and assemble into a cohesive grid on scroll.
- **Tags:** scroll-animation, card-assembly, parallax, float-in, gsap-scrub, grid-reveal, layout-transition
- **Stack:** React, Next.js, GSAP, ScrollTrigger, Tailwind
- **How it works:** Measures center offset for each wrapper relative to container, animates inner elements from calculated offsets to zero with scrubbed GSAP timeline.
- **Key code** (verbatim, `src/components/AbstractCards.jsx`):
```ts
			tl.fromTo(
				inner,
				{
					x: () => measureOffset().x,
					y: () => measureOffset().y,
					scale: initial[idx].scale,
					rotate: initial[idx].rotation,
				},
				{
					x: 0,
					y: 0,
					scale: 1,
					rotate: 0,
					ease: 'back.inOut(2)',
				},
				0,
			)
```
- **Tunables / gotchas:** Scrub smoothness (`scrub: 1.3`), initial random rotation range, responsive positioning classes.
- **Best for:** Feature showcases, creative agency landing pages, gallery grids.

### scroll-animation/59 — Lemon Bureau Studio Fluid & 3D WebGL
- **What you see:** Complex fluid particle simulations, interactive shaders, multi-layered smooth scroll transitions, and dynamic custom cursors.
- **Tags:** webgl, fluid-simulation, shaders, threejs, matter-js, lenis, custom-cursor, scroll-driven, advanced-portfolio
- **Stack:** Three.js, GSAP, ScrollTrigger, Lenis, Matter.js, Vite, Canvas2D
- **How it works:** Coordinates multiple animation loops (Lenis scroll, Three.js GLSL shaders, physics simulations) driven by scroll progress and mouse coordinates.
- **Key code:**
```js
gsap.set(".studio-hero-img", {
  rotation: 30 * (1 - p),
  clipPath: `polygon(${lerp(startClip.tl, endClip.tl)}% ${lerp(startClip.tt, endClip.tt)}%, ...)`
})
```
- **Tunables / gotchas:** Grid resolution for fluid sim, particle density, mobile performance throttling.
- **Best for:** High-end award-winning agency websites, immersive portfolio showcases.

### scroll-animation/60 — Deadspace Sci-Fi Transitions & Shaders
- **What you see:** Sci-fi glitch effects, custom WebGL particle visualizations, joystick menu navigation, and grid-based page transitions.
- **Tags:** scifi, glitch-effect, webgl-shaders, threejs, menu-transition, particle-visual, scroll-pinning, interactive
- **Stack:** Three.js, GSAP, ScrollTrigger, SplitText, Lenis, Vite
- **How it works:** Combines custom fragment shaders with GSAP ScrollTrigger pinned sections and SplitText animated copy for immersive industrial UI.
- **Key code:**
```js
ScrollTrigger.create({
  trigger: ".pie-transition",
  start: "top top",
  end: () => `+=${window.innerHeight * 5}`,
  pin: true,
  scrub: true
})
```
- **Tunables / gotchas:** Shader uniform time updates, pinning duration, font load readiness.
- **Best for:** Gaming microsites, conceptual portfolios, cinematic branding.

### scroll-animation/61 — Pinned Multi-Header Split Scaling
- **What you see:** Multiple large text headers slide horizontally in opposite directions upon entering view, then pin and scale down together.
- **Tags:** text-sliding, pinned-scroll, header-scale, gsap-scrolltrigger, horizontal-scroll, clip-path, sticky-section
- **Stack:** Vanilla JS, GSAP, ScrollTrigger, CSS
- **How it works:** Uses `ScrollTrigger` with `pin: true` over a height range, updating `x` offsets and `scale` dynamically in `onUpdate`.
- **Key code:**
```js
ScrollTrigger.create({
  trigger: '.services',
  start: 'top top',
  end: `+=${window.innerHeight * 2}`,
  pin: true,
  scrub: 1,
  onUpdate: self => {
    const scale = 1 - ((self.progress - 0.5) / 0.5) * 0.9
    headers.forEach(h => gsap.set(h, { scale }))
  }
})
```
- **Tunables / gotchas:** Scale minimum bounds, pin spacing configuration, viewport height multiplier.
- **Best for:** Agency landing pages, section transitions, editorial storytelling.
