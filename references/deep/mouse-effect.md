# Mouse Effect — deep notes (20 effects)

Written from the real source + visuals. Fields: What you see · Tags · Stack · How it works · Key code · Tunables/gotchas · Best for. Verify exact numbers in the browser.

### mouse-effect/1 — Mouse Image Distortion
- **What you see:** Hovering over project links causes a smooth WebGL image distortion effect with a custom trailing cursor and fluid wave displacement.
- **Tags:** mouse-effect, image-distortion, webgl, threejs, gsap, lenis, cursor-follow, shader, displacement, interactive
- **Stack:** Three.js, GSAP, Lenis
- **How it works:** 
  - DOM structure features `.js-scene` container for Three.js canvas and `.js-projects` holding project items.
  - CSS sets up full-screen fixed canvases with `pointer-events: none`.
  - JS initializes a Three.js scene with a PlaneGeometry, calculating mouse delta velocity in `script.js` to feed into shader uniforms (`uDelta`, `uAmplitude`).
  - GSAP handles smooth lerp tracking for mouse position and hover state transitions.
- **Key code:**
```js
const geometry = new THREE.PlaneGeometry(1, 1, 15, 15)
const uniforms = {
   uDelta:     { value: new THREE.Vector2(0, 0) },
   uAmplitude: { value: 0.0005 },
   uTexture:   { value: textures[0] },
   uAlpha:     { value: 0 },
}
```
- **Tunables / gotchas:** Adjust `uAmplitude` for intensity; ensure textures are loaded via CORS-safe loader.
- **Best for:** Portfolio showcases, creative agency websites, image galleries.

### mouse-effect/2 — Split Vignette
- **What you see:** A split section layout where scrolling or moving the mouse reveals content through a masked vignette frame.
- **Tags:** mouse-effect, split-vignette, clip-path, gsap, scroll-trigger, layout, interactive, scroll
- **Stack:** GSAP, Lenis
- **How it works:**
  - DOM structured with `.gallery` sections containing descriptive lists and vignette image wrappers.
  - CSS uses `clip-path: polygon(...)` to constrain fixed vignette layers within section bounds during scroll.
  - JS tracks mouse movement and scroll offset to update clips and transforms.
  - GSAP powers smooth element reveals and stagger animations.
- **Key code:**
```css
.gallery {
   position: relative;
   width: 100%;
   height: 120vh;
   clip-path: polygon(0 0, 0 100%, 100% 100%, 100% 0);
}
```
- **Tunables / gotchas:** Ensure section heights match scroll timelines to avoid clipping artifacts.
- **Best for:** Editorial layouts, storytelling landing pages, immersive portfolios.

### mouse-effect/3 — Cursor Hover Mask — HTML CSS JS GSAP
- **What you see:** A dynamic circular mask follows the cursor, revealing underlying text or images underneath a styled overlay.
- **Tags:** mouse-effect, cursor-mask, css-mask, gsap, mouse-tracking, custom-cursor, interactive, reveal
- **Stack:** GSAP
- **How it works:**
  - DOM consists of a `#mask` container layered over `#mask-target`.
  - CSS utilizes `webkit-mask-image` and `mask-image` properties.
  - JS tracks mouse coordinates in an rAF loop and updates mask position and size via `gsap.set`.
  - Easing curves applied to smooth out cursor lagging.
- **Key code:**
```js
const renderMask = () => {
  gsap.set(mask, {
    webkitMaskPosition: `${mouse.x - size / 2}px ${mouse.y - size / 2}px`,
    maskPosition: `${mouse.x - size / 2}px ${mouse.y - size / 2}px`,
    webkitMaskSize: `${size}px`,
    maskSize: `${size}px`
  });
};
```
- **Tunables / gotchas:** `pointer-events: none` must be set on overlay elements to allow underlying interaction.
- **Best for:** Hero sections, interactive headings, spotlight effects.

### mouse-effect/4 — Skeleton Fluid Reveal
- **What you see:** A 3D skull model responds to mouse movement with fluid post-processing simulations and trailing particle effects.
- **Tags:** mouse-effect, skeleton, fluid-simulation, threejs, postprocessing, webgl, 3d-model, interactive, mouse-trail
- **Stack:** Three.js, Vite, postprocessing
- **How it works:**
  - Modular architecture with separate classes for `FluidSim`, `MouseTrail`, `Scene`, `CameraRig`, and `PostProcessing`.
  - Three.js scene initialized with environment maps (`RoomEnvironment`) and custom fog.
  - Render-to-texture and custom shaders handle fluid dynamics and mouse trails.
- **Key code:**
```js
const scene = new THREE.Scene();
scene.fog = new THREE.Fog(0x000000, 1, 3);
scene.background = new THREE.Color(0x000000);
scene.environment = this.envMap;
```
- **Tunables / gotchas:** High GPU load; ensure fallback for lower-end devices or mobile viewports.
- **Best for:** Immersive 3D experiences, dark mode hero sections, high-end product sites.

### mouse-effect/5 — Home Page
- **What you see:** A clean minimal homepage layout featuring smooth typography and subtle SVG filter interactions.
- **Tags:** mouse-effect, home-page, minimal, svg-filter, custom-cursor, css, typography
- **Stack:** Vanilla HTML/CSS/JS
- **How it works:**
  - Lightweight DOM structure with CSS variable definitions and fluid typography using `clamp()`.
  - CSS handles smooth scrolling and font smoothing properties.
  - Minimal JS initializes page interactivity and layout adjustments.
- **Key code:**
```css
body {
	line-height: 1;
	scrollbar-gutter: stable;
	-webkit-font-smoothing: antialiased;
	-moz-osx-font-smoothing: grayscale;
}
```
- **Tunables / gotchas:** Ensure font assets load correctly and use system font fallbacks.
- **Best for:** Agency homepages, minimal portfolios, startup landing pages.

### mouse-effect/6 — Paint Reveal — HTML CSS JS GSAP
- **What you see:** Moving the cursor across the canvas "paints" and reveals the content underneath through smooth interpolated brush strokes.
- **Tags:** mouse-effect, paint-reveal, canvas2d, gsap, mouse-tracking, touch-drag, interactive, brush
- **Stack:** GSAP, Canvas2D
- **How it works:**
  - HTML2D canvas layered over hidden text/image content.
  - JS calculates movement vectors between mouse/touch events and interpolates points using a `lerp` function.
  - Draws multiple circles along the path per frame to create continuous brush strokes.
- **Key code:**
```js
const numberOfCircles = Math.max(Math.abs(movementX), Math.abs(movementY)) / 10;
if (previousPosition && numberOfCircles > 0) {
  for (let i = 0; i < numberOfCircles; i += 1) {
    const targetX = lerp(x, clientX, (1 / numberOfCircles) * i);
    const targetY = lerp(y, clientY, (1 / numberOfCircles) * i);
    draw(targetX, targetY, 50);
  }
}
```
- **Tunables / gotchas:** Canvas scaling for high-DPI (Retina) displays required for crisp brush edges.
- **Best for:** Interactive hero sections, teaser reveals, creative portfolios.

### mouse-effect/7 — Rainbow Brush
- **What you see:** Interactive HTML5 canvas where dragging paints smooth rainbow-colored strokes with variable width. Typography uses `mix-blend-mode: difference`.
- **Tags:** canvas-drawing, rainbow-brush, mouse-tracking, custom-cursor, color-cycling, interactive-drawing
- **Stack:** Canvas2D
- **How it works:**
  - Tracks mousedown/mousemove/mouseup to draw lines on canvas.
  - Cycles HSL hue (0–360) per movement increment.
  - Applies Retina/DPR scaling (`window.devicePixelRatio`) for crisp rendering.
  - Dynamic stroke width driven by `90 + sin(hue) * 15`.
- **Key code** (verbatim, `script.js`):
```js
      const { x, y } = pointerXY(e)

      /* Width breathes along the hue cycle for a
         hand-drawn vibe (90 ± 15). */
      ctx.lineWidth = 90 + Math.sin(hue * (Math.PI / 180)) * 15

      ctx.strokeStyle = `hsl(${hue}, 100%, 50%)`
      ctx.beginPath()
      ctx.moveTo(lastX, lastY)
      ctx.lineTo(x, y)
      ctx.stroke()
```
- **Tunables / gotchas:** DPR scaling is mandatory for retina displays; high velocity can leave stroke gaps.
- **Best for:** Interactive landing pages, creative canvas toys, easter eggs.

### mouse-effect/8 — Cursor Pixel Trailing — HTML CSS JS GSAP
- **What you see:** A CSS grid of square cells that flash black and fade out via GSAP when crossed by the cursor, creating a matrix pixel trail.
- **Tags:** cursor-trail, grid-animation, gsap-animation, matrix-effect, pixel-art, interactive-grid
- **Stack:** GSAP
- **How it works:**
  - Dynamically builds column/row grid cells based on window width (`cellSize = 5%` of viewport width).
  - Mouse hover/movement triggers `colorize()` on target cell.
  - `gsap.killTweensOf(cell)` resets tweens, flashes black (`opacity: 1`), then tweens opacity to 0 over 0.3s.
  - Restores cell background to transparent on completion.
- **Key code:**
```js
const colorize = (cell) => {
  if (!cell) return;
  gsap.killTweensOf(cell);
  gsap.set(cell, { backgroundColor: '#000000', opacity: 1 });
  gsap.to(cell, { opacity: 0, duration: 0.3, ease: 'none', onComplete: () => gsap.set(cell, { backgroundColor: 'transparent', opacity: 1 }) });
};
```
- **Tunables / gotchas:** Cell size vs performance; `killTweensOf` prevents overlapping animation glitch.
- **Best for:** Brutalist portfolios, dark mode interactive backgrounds, tech landing pages.

### mouse-effect/9 — Image Trail Effect
- **What you see:** Moving the cursor spawns a trailing sequence of thumbnail images that scale, rotate, and fade out smoothly.
- **Tags:** image-trail, cursor-follow, gsap-animation, lerp-smoothing, z-index-stacking, interactive-gallery
- **Stack:** GSAP
- **How it works:**
  - Tracks mouse position with lerp smoothing (`MathUtils.lerp`).
  - Computes distance from cached position (`Math.hypot`).
  - Spawns next image from DOM cache when distance exceeds threshold (100px).
  - Animates scale, rotation, and opacity using GSAP timelines (`expo.out`).
- **Key code** (verbatim, `script.2.js`):
```js
      gsap.timeline()
        .set(img.DOM.el, {
          opacity: 1,
          scale: 1,
          zIndex: this.zIndexVal,
          x: cacheMousePos.x - img.rect.width / 2,
          y: cacheMousePos.y - img.rect.height / 2,
        }, 0)
        .to(img.DOM.el, {
          duration: 0.9,
          ease: 'expo.out',
          x: mousePos.x - img.rect.width / 2,
          y: mousePos.y - img.rect.height / 2,
        }, 0)
```
- **Tunables / gotchas:** Threshold distance controls spawn rate; preloading images prevents stutter.
- **Best for:** Fashion portfolios, photography sites, editorial showcases.

### mouse-effect/10 — Sketch 007: Image Motion Trail (Rotation)
- **What you see:** Images follow the cursor with smooth 3D rotation (`rz`), translation offset, and perspective damping.
- **Tags:** image-trail, 3d-rotation, perspective-transform, cursor-follow, gsap-animation, lerp-smoothing
- **Stack:** GSAP
- **How it works:**
  - Maps cursor coordinates to translation and rotation ranges (`valuesFromTo`).
  - Maintains trail elements array updated inside an rAF loop.
  - Applies lerp smoothing (`amt = 0.02 * pos + 0.05`) to x, y, and rotation (`rz`).
  - Applies CSS 3D transforms to DOM elements.
- **Key code:**
```js
this.imgTransforms[i].x = lerp(
  this.imgTransforms[i].x,
  map(cursor.x, 0, winsize.width, this.options.valuesFromTo.x[0], this.options.valuesFromTo.x[1]),
  amt
);
```
- **Tunables / gotchas:** Lerp smoothing factor (`amt`); high element counts affect composite layer performance.
- **Best for:** Design agency portfolios, interactive hero sections, image showcases.

### mouse-effect/11 — Vite App
- **What you see:** A fluid WebGL background shader trail responds to pointer movement with glowing distortion, velocity damping, and time-based color evolution.
- **Tags:** webgl-trail, threejs, glsl-shader, fbo-simulation, cursor-follow, interactive-shaders, vite-app
- **Stack:** Three.js, Vite, Tweakpane
- **How it works:**
  - Sets up Three.js scene with custom vertex and fragment shaders (`trailFragment`, `trailVertex`).
  - Updates shader uniforms (`uResolution`, `uPointer`, `uDt`, `uSpeed`, `uTime`) on pointer move.
  - Renders full-screen quad with trail simulation loop.
  - Integrates Tweakpane for real-time parameter tweaking.
- **Key code:**
```js
const trailMaterial = new THREE.ShaderMaterial({
    vertexShader: trailVertex,
    fragmentShader: trailFragment,
    uniforms: {
        uResolution: new THREE.Uniform(new THREE.Vector2(sizes.width * 0.25, sizes.height * 0.25)),
        uPointer: new THREE.Uniform(new THREE.Vector2(0, 0)),
        uTime: new THREE.Uniform(0),
    }
});
```
- **Tunables / gotchas:** Framebuffer resolution downscaling for performance; shader precision.
- **Best for:** Immersive WebGL landing pages, generative background art, interactive product sites.

### mouse-effect/12 — The Spirit
- **What you see:** Complex 3D particle simulation scene featuring orbital camera controls, post-processing motion blur, bloom lighting, and smooth physics.
- **Tags:** threejs-particles, particle-simulation, 3d-orbit-controls, postprocessing, motion-blur, bloom-effect
- **Stack:** Three.js, OrbitControls, postprocessing
- **How it works:**
  - Modular architecture organizing simulator, particles, post-processing passes, and lighting.
  - Custom OrbitControls for 3D camera rotation, panning, and zooming.
  - Advanced post-processing pipeline integrating FXAA, Bloom, and custom motion blur shader passes.
  - Animation and physics loop driven by requestAnimationFrame and simulation buffers.
- **Key code:**
```js
var THREE = require('three');
var OrbitControls = require('./controls/OrbitControls');
var simulator = require('./3d/simulator');
var particles = require('./3d/particles');
var motionBlur = require('./3d/postprocessing/motionBlur/motionBlur');
```
- **Tunables / gotchas:** Heavy GPU requirements; particle counts and postprocessing passes need mobile fallbacks.
- **Best for:** High-end 3D brand experiences, digital art installations, award-winning web showcases.

### mouse-effect/13 — Canvas Cursor Ring Scale
- **What you see:** A smooth white canvas cursor circle that scales up smoothly when hovering over interactive elements with `[data-hover]`.
- **Tags:** cursor-follower, canvas-2d, lerp-smoothing, interactive-cursor, hover-scale, minimal, animation, pointer
- **Stack:** Vanilla JS, TweenMax (GSAP)
- **How it works:** Canvas full-screen 2D context with rAF loop (`render()`), interpolating position via `lerp()`, scaling radius via `TweenMax.to` on mouseenter/mouseleave.
- **Key code:**
```js
function render () {
  circle.lastX = lerp(circle.lastX, mouseX, 0.25)
  circle.lastY = lerp(circle.lastY, mouseY, 0.25)
  ctx.clearRect(0, 0, width, height)
  ctx.beginPath()
  ctx.arc(circle.lastX, circle.lastY, circle.radius, 0, Math.PI * 2, false)
  ctx.fill()
  requestAnimationFrame(render)
}
```
- **Tunables / gotchas:** lerp factor (`0.25`), initial radius (`10`), scale multiplier (`3x`).
- **Best for:** Sleek portfolio custom cursors with hover feedback.

### mouse-effect/14 — Satisfying Curly Cursor Trail
- **What you see:** A trailing ribbon of connected curved segments following the cursor with spring physics and smooth quadratic curves.
- **Tags:** cursor-trail, canvas-2d, spring-physics, ribbon, curve-interpolation, fluid-trail, interactive, minimal
- **Stack:** Vanilla JS, Canvas2D
- **How it works:** Array of point objects updated via spring/friction physics in rAF loop; draws smooth quadratic curves between points using `ctx.quadraticCurveTo`.
- **Key code:**
```js
trail.forEach((p, pIdx) => {
    const prev = pIdx === 0 ? pointer : trail[pIdx - 1];
    p.dx += (prev.x - p.x) * spring;
    p.dy += (prev.y - p.y) * spring;
    p.dx *= params.friction; p.dy *= params.friction;
    p.x += p.dx; p.y += p.dy;
});
```
- **Tunables / gotchas:** `pointsNumber` (40), `spring` (0.4), `friction` (0.5), width factor gradient.
- **Best for:** Playful portfolio cursors and interactive backgrounds.

### mouse-effect/15 — Shooting Star WebGL Particle Simulation
- **What you see:** A high-performance WebGL particle simulation with shooting stars and interactive mouse pointer attraction.
- **Tags:** particle-system, three-js, webgl, shaders, shooting-star, gpu-simulation, mouse-interactive, animation
- **Stack:** Three.js, RawShaderMaterial
- **How it works:** Buffer attributes for positions, mouse, and custom attributes; RawShaderMaterial rendering thousands of particles with dynamic uniform updates.
- **Key code** (verbatim, `src/script.js`):
```js
  function tick(timestamp) {
    var time = Math.min(duration, timestamp - startTime);
    var position = easingFunction(time, begin, change, duration);
    fn(position, time);
    if (time === duration) {
      if (isRoop) {
        startTime = timestamp;
        requestAnimationFrame(tick);
      } else {
        onAfter && onAfter();
      }
    } else {
      requestAnimationFrame(tick);
    }
  }
```
- **Tunables / gotchas:** Particle count ($COUNT), point size, custom shader uniforms.
- **Best for:** Immersive hero backgrounds and cosmic scroller effects.

### mouse-effect/16 — GSAP Hero Section with Advanced Image Trail
- **What you see:** A dynamic hero section where moving the cursor spawns blurry image fragments with staggered clip-path circle reveals and smooth rotation.
- **Tags:** image-trail, gsap, clip-path, cursor-follow, stagger, interactive-hero, image-gallery, hover-reveal
- **Stack:** GSAP
- **How it works:** Tracks mouse movement thresholds, creates transient image elements with random rotations and `clip-path: circle(0%)`, revealing them via cubic-bezier transitions.
- **Key code:**
```js
const tl = gsap.timeline();
tl.to(".text-item", {
  opacity: 1, y: 0, filter: "blur(0px)", duration: 0.8,
  ease: "power2.out", stagger: { amount: 3, from: "start" }
});
```
- **Tunables / gotchas:** `imageLifespan`, `mouseThreshold`, base size, rotation factors.
- **Best for:** Creative agency landing pages and interactive image galleries.

### mouse-effect/17 — Text Trail Effect on Mousemove
- **What you see:** A multi-layered text string trailing smoothly behind the cursor using GSAP stagger on mousemove.
- **Tags:** text-trail, gsap, cursor-follow, stagger, text-animation, interactive, minimal, typography
- **Stack:** GSAP
- **How it works:** Listens to `mousemove`, animates `.text` elements to `e.clientX`, `e.clientY` with negative stagger and `power2.inOut` easing.
- **Key code:**
```js
document.addEventListener("mousemove", e => {
  gsap.to(".text", {
    x: e.clientX, y: e.clientY,
    stagger: { each: -0.02, ease: "power2.inOut" }
  })
})
```
- **Tunables / gotchas:** Stagger interval (`-0.02`), easing curve (`power2.inOut`).
- **Best for:** Typography-heavy hero sections and cursor-following brand titles.

### mouse-effect/18 — Moblinks Interactive Logo Parallax
- **What you see:** An interactive multi-layered logo where depth layers follow the mouse position with staggered interpolation delays.
- **Tags:** parallax, mouse-follow, gsap, multi-layer, interactive-logo, brand-animation, depth-effect, smooth
- **Stack:** GSAP
- **How it works:** `gsap.ticker` pushes normalized mouse coordinates to a `cursorTrail` buffer; each depth layer samples a delayed trail position and interpolates via `LERP`.
- **Key code** (verbatim, `script.js`):
```js
  layers.forEach((layer) => {
    const trailIndex = Math.max(0, cursorTrail.length - 1 - layer.delay);
    const targetPos = cursorTrail[trailIndex];

    layer.current.x += (targetPos.x - layer.current.x) * LERP;
    layer.current.y += (targetPos.y - layer.current.y) * LERP;

    gsap.set(layer.el, {
      x: layer.current.x,
      y: layer.current.y,
    });
  });
```
- **Tunables / gotchas:** `SENSITIVITY` (0.3), `LERP` (0.04), `STAGGER_DELAY` (8).
- **Best for:** Interactive brand logos and multi-plane hero headers.

### mouse-effect/19 — Made With Gsap
- **What you see:** Moving the cursor or dragging across the screen spawns a falling trail of thumbnails that bounce off the bottom of the viewport with elastic physics and random rotations.
- **Tags:** image-trail, cursor-follow, physics-bounce, gsap-timeline, interactive-spawn, elastic-ease, dynamic-dom
- **Stack:** gsap
- **How it works:** 
  - Tracks mouse / touch move events and accumulates distance (`incr`).
  - Spawns an `<img>` element when cumulative distance exceeds a responsive threshold (`window.innerWidth / 8`).
  - Runs a GSAP timeline per image: sets initial scale/rotation, animates horizontally with mouse delta, falls to the bottom of the viewport with `back.in`, and bounces off with `power1.in` and `back.out` / `elastic`.
  - Cleans up elements on timeline completion via `onComplete: () => root.removeChild(image)`.
- **Key code** (verbatim, `assets/script.js`):
```js
        tl.fromTo(image, {
            xPercent: -50 + (Math.random() - 0.5) * 80,
            yPercent: -50 + (Math.random() - 0.5) * 10,
            scaleX: 1.3,
            scaleY: 1.3,
            rotation:(Math.random() - 0.5) * 20
        }, {
            scaleX:1,
            scaleY:1,
            ease: 'elastic.out(2, 0.6)',
            duration: 0.4
        })
```
- **Tunables / gotchas:** Threshold distance controls spawn frequency; high cursor velocity can cluster images; requires `overflow: hidden` on container to prevent scrollbars.
- **Best for:** Interactive hero sections, creative portfolios, playful landing pages, cursor easter eggs.

### mouse-effect/20 — LukeBaffait Animated Footer
- **What you see:** A pinned footer revealed on scroll where side illustrations transform into interactive ASCII art canvases that highlight cells under the cursor.
- **Tags:** ascii-art, footer-reveal, scroll-trigger, canvas-pixel-sampling, lenis-smooth-scroll, interactive-canvas, text-splitting
- **Stack:** gsap, scrolltrigger, splittext, lenis
- **How it works:**
  - Uses Lenis for smooth scrolling synced with GSAP ScrollTrigger ticker.
  - Samples image pixels onto offscreen canvases, mapping brightness to ASCII characters (`........:::=+xX#0369`).
  - Renders ASCII glyphs onto high-DPI canvas contexts and tracks cursor proximity to highlight grid cells.
  - Animates footer text headings and lines using GSAP SplitText on scroll reveal.
- **Key code:**
```javascript
const sampleImagePixels = (image, gridRows) => {
  const canvas = document.createElement("canvas");
  canvas.width = ASCII_COLUMNS;
  canvas.height = gridRows;
  const ctx = canvas.getContext("2d");
  ctx.drawImage(image, 0, 0, ASCII_COLUMNS, gridRows);
  return ctx.getImageData(0, 0, ASCII_COLUMNS, gridRows).data;
};
```
- **Tunables / gotchas:** `ASCII_COLUMNS`, `CELL_SIZE`, and `HOVER_RADIUS` control fidelity and performance; requires valid image sources for pixel sampling.
- **Best for:** Immersive agency footers, interactive brand showcases, creative portfolios, experimental UI labs.
