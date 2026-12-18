# SVG Animations — deep notes (11 effects)

Written from the real source + visuals. Fields: What you see · Tags · Stack · How it works · Key code · Tunables/gotchas · Best for. Verify exact numbers in the browser.

### svg-animations/1 — svg-shape-overlays
- **What you see:** Smooth full-screen shape transition overlay expanding across the viewport with layered SVG paths driven by custom GSAP bezier curves and timelines.
- **Tags:** svg-overlay, shape-morph, page-transition, full-screen-overlay, bezier-curves, gsap-timeline, interactive-overlay
- **Stack:** GSAP
- **How it works:** Uses multiple `.shape-overlays__path` elements with 10 control points; `gsap.timeline` with `onUpdate: render` updates path string using bezier math; click toggles overlay state with random point delays.
- **Key code:** (`src/script.js`)
```js
let tl = gsap.timeline({ 
  onUpdate: render,
  defaults: { ease: "power2.inOut", duration: 0.9 }
});
```
- **Tunables / gotchas:** numPoints (10), delayPointsMax (0.3), duration (0.9). Pitfall: ensure viewBox proportions match aspect ratio.
- **Best for:** Page load transitions, menu overlays, immersive state switches.

### svg-animations/2 — morphsvgcomplex-paths
- **What you see:** Continuous complex SVG path morphing sequence looping through speech bubble, rocket, lightning, square, grid, bulb, and thumb silhouettes with gradient fill.
- **Tags:** svg-morph, morphsvg, path-animation, icon-morph, vector-transition, gsap-morphsvg, looping-animation
- **Stack:** GSAP, MorphSVGPlugin
- **How it works:** Registers `MorphSVGPlugin` and chains `.to()` tweens on `#morph` targeting IDs (`#speech`, `#rocket`, etc.); uses expo.inOut easing over 2s duration.
- **Key code:** (`src/script.js`)
```js
let tl = gsap.timeline({ defaults: { duration: 2, ease: "expo.inOut" }, repeat: -1 })
  .to("#morph", { morphSVG: "#speech" })
  .to("#morph", { morphSVG: "#rocket" });
```
- **Tunables / gotchas:** Path point count compatibility across source/target paths is handled by MorphSVG. Pitfall: complex shapes require equal segment ordering for clean morphs.
- **Best for:** Loading icons, brand logo transformations, interactive feature illustrations.

### svg-animations/3 — On-Scroll SVG Filter Animations on Text
- **What you see:** Typography and image elements react to page scroll with dynamic SVG displacement filters, smooth Lenis inertia, and staggered headline reveals.
- **Tags:** scroll-driven, svg-filter, lenis-smooth-scroll, text-animation, displacement-map, scrolltrigger, image-distortion
- **Stack:** GSAP, ScrollTrigger, Lenis, imagesLoaded
- **How it works:** Initializes Lenis for smooth scroll synced with GSAP ticker/ScrollTrigger; applies SVG filters with `feDisplacementMap` triggered by viewport entry.
- **Key code:** (`js/main.js`)
```js
const lenis = new Lenis({ lerp: 0.2 });
lenis.on('scroll', ScrollTrigger.update);
gsap.ticker.add(time => lenis.raf(time * 1000));
```
- **Tunables / gotchas:** Lerp factor (0.2), displacement scale numbers. Pitfall: heavy SVG filters can impact mobile GPU performance during scroll.
- **Best for:** Editorial showcases, immersive landing pages, art portfolios.

### svg-animations/4 — On-Scroll Filter Effects
- **What you see:** Split-screen layout featuring editorial portrait images and large headings with scroll-linked filter transitions and fluid scrolling momentum.
- **Tags:** scroll-trigger, editorial-layout, filter-effects, image-mask, parallax-scroll, gsap-scrolltrigger, smooth-scrolling
- **Stack:** GSAP, ScrollTrigger, Lenis, Flip
- **How it works:** Uses Lenis inertia scrolling combined with ScrollTrigger scrub bindings; animates clip masks and filter scales as elements cross the viewport.
- **Key code:** (`js/index.js`)
```js
lenis = new Lenis({ lerp: 0.1, smoothWheel: true });
lenis.on('scroll', () => ScrollTrigger.update());
```
- **Tunables / gotchas:** Lerp (0.1) for scroll smoothness. Pitfall: ensure images are preloaded before ScrollTrigger calculates start/end markers.
- **Best for:** Lookbooks, fashion magazines, agency portfolios.

### svg-animations/5 — On-Scroll Path Animations
- **What you see:** Images clipped inside complex SVG paths (`clipPath`) that morph and distort dynamically as the user scrolls down the page alongside typography.
- **Tags:** clip-path-reveal, svg-path-morph, scroll-scrub, image-clipping, scrolltrigger, editorial-scroll, path-animation
- **Stack:** GSAP, ScrollTrigger, Lenis, imagesLoaded
- **How it works:** Defines SVG `<clipPath>` elements with `data-path-to` attributes; GSAP ScrollTrigger scrubs path coordinates (`d` attribute) between start and end states.
- **Key code:** (`js/index.js`)
```js
scrollTrigger: { trigger: svgEl, start: "top bottom", end: "bottom top", scrub: true }
```
- **Tunables / gotchas:** Scrub smoothness and path coordinate matching. Pitfall: path string point counts must match between initial `d` and `data-path-to`.
- **Best for:** Storytelling layouts, visual narrative blocks, creative product reveals.

### svg-animations/6 — Sketch 019: Image Motion Effect with SVG Filter Demo
- **What you see:** Floating image cards that tilt and distort via mouse movement, applying real-time SVG displacement maps scaled by cursor velocity.
- **Tags:** mouse-tracking, image-distortion, svg-displacement, cursor-follow, parallax-tilt, rAF-loop, interactive-card
- **Stack:** GSAP
- **How it works:** Tracks mouse coordinates in an rAF loop; lerps image transforms (x, y, rotateZ) and updates `feDisplacementMap.scale` based on cursor travel distance.
- **Key code:** (`js/index.js`)
```js
this.imgValues.displacementScale = lerp(this.imgValues.displacementScale, map(cursorTravelledDistance, 0, 200, this.options.valuesFromTo.displacementScale[0], this.options.valuesFromTo.displacementScale[1]), this.options.amt.displacementScale);
this.DOM.feDisplacementMapEl.scale.baseVal = this.imgValues.displacementScale;
```
- **Tunables / gotchas:** Lerp amounts (`amt.transform`, `amt.displacementScale`), displacement max/min limits. Pitfall: excessive filter scaling causes severe blur/artifacting.
- **Best for:** Interactive galleries, mouse-driven landing pages, creative portfolios.

### svg-animations/7 — Component Demo
- **What you see:** A card container with SVG stroke paths and a title where hovering triggers the SVG outline to draw (`stroke-dashoffset`) and thicken (`stroke-width`) while the title words slide up with a mask.
- **Tags:** svg-stroke, path-animation, hover-effect, text-reveal, mask, gsap, split-text
- **Stack:** GSAP, SplitText
- **How it works:** 
  - Uses GSAP `SplitText` to split card titles into masked words (`yPercent: 100`).
  - Computes total path length (`path.getTotalLength()`) and sets `strokeDasharray` and `strokeDashoffset` to hide the SVG strokes initially.
  - On `mouseenter`, animates `strokeDashoffset` to `0`, increases `stroke-width` to `700`, and slides title words into view (`yPercent: 0`).
  - On `mouseleave`, reverses the timeline, resetting stroke offset and sliding words back down (`yPercent: 100`).
- **Key code:**
```js
const onEnter = () => {
  tl?.kill()
  tl = gsap.timeline()
  cardPaths.forEach(path => {
    tl.to(path, {
      strokeDashoffset: 0,
      attr: { 'stroke-width': 700 },
      duration: 1.5,
      ease: 'power2.out',
    }, 0)
  })
}
```
- **Tunables / gotchas:** Adjust `stroke-width` peak and duration for heavier/lighter stroke effect; ensure `SplitText` license/plugin is loaded.
- **Best for:** Interactive portfolio cards, feature highlights, and creative menu items.

### svg-animations/8 — Morphing Background Shapes | Demo 3 |
- **What you see:** Interactive sections where background shapes morph, tile, or tilt with mouse movement and scroll interaction, backed by anime.js and scroll monitoring.
- **Tags:** morphing, svg-shapes, mouse-tilt, animejs, scroll-monitor, background-animation
- **Stack:** anime.js, scrollMonitor.js
- **How it works:**
  - Instantiates `TiltObj` classes that bind `mousemove` and `mouseleave` events on grid items.
  - Calculates mouse offset relative to center and applies 2D/3D translations to images and titles.
  - Uses `anime` with `easeOutElastic` for spring-back effects on mouse leave.
  - Coordinates scroll visibility and trigger states via `scrollMonitor`.
- **Key code:**
```js
this.mouseleaveFn = (ev) => {
  requestAnimationFrame(() => {
    anime({
      targets: [this.DOM.img, this.DOM.title],
      duration: 1500,
      easing: 'easeOutElastic',
      elasticity: 400,
      translateX: 0,
      translateY: 0
    });
  });
};
```
- **Tunables / gotchas:** Elasticity and duration knobs in `anime` configurations; performance overhead if too many DOM nodes have listeners.
- **Best for:** Immersive agency landing pages, creative portfolios, and hero sections.

### svg-animations/9 — Component Demo
- **What you see:** Particles rendered on an HTML5 canvas arranged in a circular formation that animate inward/outward with scale and rotation, toggleable via pointer click.
- **Tags:** canvas-particles, radial-animation, gsap, interactive, generative, sprite-flair
- **Stack:** GSAP, HTML5 Canvas
- **How it works:**
  - Initializes an HTML5 canvas covering the window and creates an array of 99 particle objects with external image textures (`flair-*.png`).
  - Uses a GSAP timeline with `onUpdate: draw` to animate polar-to-cartesian coordinates (`x`, `y`), scale, and rotation.
  - Sorts particles by scale before rendering to correctly handle z-indexing depth.
  - Toggles timeline `timeScale` between `0` and `1` on pointer up.
- **Key code:**
```js
const tl = gsap.timeline({onUpdate:draw})
  .fromTo(particles, {
    x:(i)=> Math.cos((i/particles.length * Math.PI *2)- Math.PI/2 * 10) * radius,
    y:(i)=> Math.sin((i/particles.length * Math.PI *2)- Math.PI/2 * 10) * radius,
    scale: 1.1, rotate: 0
  },{
    duration: 5, ease: "sine", x: 0, y: 0, scale: 0, rotate: -3,
    stagger:{each:-0.05, repeat:-1}
  }, 0)
```
- **Tunables / gotchas:** Number of particles and image asset load latency; canvas resize handling via `tl.invalidate()`.
- **Best for:** Fullscreen background flourishes, interactive hero intros, and ambient UI effects.

### svg-animations/10 — Underwater Navigation |
- **What you see:** Multi-step navigation flows with liquid/underwater distortion filters and step transitions using WebGL/Pixi filters.
- **Tags:** pixijs, webgl-filter, underwater-navigation, step-transition, screen-distortion, shader
- **Stack:** PixiJS, WebGL
- **How it works:**
  - Implements a custom `ScreenFilter` extending `PIXI.Filter` with custom fragment shaders.
  - Manages uniforms (`time`, `mouse`, `u_resolution`, `ratio`) updated on frame ticks and resize events.
  - Applies radial distortion, bloomed blur, and noisy waves centered around the cursor.
  - Orchestrates multi-step DOM/canvas views (`step-1.html`, `step-2.html`).
- **Key code:**
```js
class ScreenFilter extends PIXI.Filter {
  constructor(resolution) {
    super(PIXI.Filter.defaultVertexSrc, ScreenFilter.fragmentSrc);
    this.resolution = resolution;
    this.uniforms.time = 0;
    this.uniforms.mouse = [0,0];
    this.uniforms.u_resolution = [window.innerWidth*this.resolution, window.innerHeight*this.resolution];
  }
}
```
- **Tunables / gotchas:** Filter resolution scaling for performance vs. fidelity; shader precision declarations (`precision highp float`).
- **Best for:** Experiential website navigation, themed product flows, and portfolio showcases.

### svg-animations/11 — Ashleybrookecs Smudge Revealer
- **What you see:** A cursor-following smudge or ink-bleed effect that stamps white circles onto an SVG mask container, expanding and dissolving over time to reveal underlying content.
- **Tags:** smudge-revealer, ink-bleed, svg-mask, cursor-follow, gsaptimeline, interactive
- **Stack:** GSAP
- **How it works:**
  - Tracks mouse/touch movement over the hero section and creates SVG `<circle>` elements dynamically at pointer coordinates.
  - Prepends circles into a `.smudge-blobs` container within an SVG mask/revealer.
  - Runs a GSAP timeline for each circle: scales up radius to simulate expansion (`expandMultiplier`), then shrinks back to zero (`dissolveTime`) before removing the DOM node.
  - Matches SVG dimensions to viewport on resize.
- **Key code:**
```js
function stampSmudgeAt(x, y, radius) {
  const circle = document.createElementNS("http://www.w3.org/2000/svg", "circle");
  circle.setAttribute("cx", x);
  circle.setAttribute("cy", y);
  circle.setAttribute("r", radius);
  circle.setAttribute("fill", "#fff");
  smudgeContainer.prepend(circle);
  // GSAP animation expanding & dissolving radius
}
```
- **Tunables / gotchas:** `expandMultiplier`, `expandTime`, `dissolveTime`, and movement thresholds to prevent DOM overload during rapid cursor movement.
- **Best for:** Creative hero reveals, portfolio hover interactions, and artistic image teasers.
