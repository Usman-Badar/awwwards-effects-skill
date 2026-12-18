# Physics Effects — deep notes (10 effects)

Written from the real source + visuals. Fields: What you see · Tags · Stack · How it works · Key code · Tunables/gotchas · Best for. Verify exact numbers in the browser.

### physics-effects/1 — Sticky Cursor
- **What you see:** A custom cursor ring that smoothly follows the pointer and stretches/snaps into a rotated oval shape when hovering interactive elements.
- **Tags:** cursor-follow, sticky-cursor, mouse-tracking, framer-motion, spring-physics, interactive, blend-mode, scaling
- **Stack:** React, Framer Motion
- **How it works:** Uses `useMotionValue` and `useSpring` (damping: 20, stiffness: 300) for smooth cursor lag; tracks distance from sticky element center via `getBoundingClientRect`; calculates rotation angle via `Math.atan2` and dynamic scaling based on distance.
- **Key code:**
```js
const smoothOptions = {damping: 20, stiffness: 300, mass: 0.5}
const smoothMouse = {
  x: useSpring(mouse.x, smoothOptions),
  y: useSpring(mouse.y, smoothOptions)
}
```
- **Tunables / gotchas:** Adjust spring damping/stiffness for heavier/looser lag; watch for layout shifts during bounding rect measurements.
- **Best for:** Creative agency portfolios, custom UI interactions, immersive hero sections.

### physics-effects/2 — SVG Bezier Curve
- **What you see:** An interactive SVG path line that bows and stretches when dragged vertically with the mouse, snapping back with spring oscillation on release.
- **Tags:** svg-path, bezier-curve, mouse-drag, rubber-band, physics-simulation, interactive-line, canvas-alternative, lerp
- **Stack:** React, Next.js, vanilla SVG
- **How it works:** Tracks mouse movement on `mousemove`, updates SVG quadratic bezier curve `d` attribute via `setAttributeNS`; animates return on `mouseLeave` using `requestAnimationFrame`, `Math.sin(time)`, and `lerp(x, y, 0.025)`.
- **Key code:**
```js
const animateOut = () => {
  const newProgress = progress * Math.sin(time);
  progress = lerp(progress, 0, 0.025);
  time += 0.2;
  setPath(newProgress);
  if (Math.abs(progress) > 0.75) reqId = requestAnimationFrame(animateOut);
}
```
- **Tunables / gotchas:** Lerp factor (0.025) and sine frequency determine oscillation decay rate and bounce duration.
- **Best for:** Page dividers, interactive navigation separators, elastic header transitions.

### physics-effects/3 — Magnetic Button
- **What you see:** Elements or icons that magnetically pull toward the cursor when hovered, returning smoothly via an elastic spring release.
- **Tags:** magnetic-button, gsap-quickto, mouse-attraction, elastic-easing, hover-effect, micro-interaction, pointer-tracking
- **Stack:** GSAP, React
- **How it works:** Wraps children with `gsap.quickTo` for high-performance `x` and `y` translation; calculates cursor offset from center on `mousemove` and resets to `0,0` on `mouseleave` with `elastic.out(1, 0.3)`.
- **Key code:**
```js
const xTo = gsap.quickTo(magnetic.current, "x", {duration: 1, ease: "elastic.out(1, 0.3)"})
const yTo = gsap.quickTo(magnetic.current, "y", {duration: 1, ease: "elastic.out(1, 0.3)"})
```
- **Tunables / gotchas:** Elastic ease parameters control amplitude and bounce count; ensure element sizing is stable to avoid incorrect bounding box calculations.
- **Best for:** Call-to-action buttons, icon links, modern SaaS landing pages.

### physics-effects/4 — Triangle FLIP Fluid
- **What you see:** A real-time particle fluid simulation rendered via ASCII characters or canvas triangles, responding interactively to mouse drags and velocity impulses.
- **Tags:** fluid-simulation, flip-solver, particle-physics, canvas-2d, interactive-fluid, ascii-art, real-time-physics
- **Stack:** D3, Canvas2D
- **How it works:** Implements a Fluid-Implicit-Particle (FLIP) solver on a grid; updates velocity fields and particle positions in a continuous rAF loop; maps pressure and density fields to visual characters/triangles.
- **Key code** (verbatim, `physics-effects/4/script.js`):
```js
    for (var iter = 0; iter < numIters; iter++) {
      for (var i = 1; i < this.fNumX - 1; i++) {
        for (var j = 1; j < this.fNumY - 1; j++) {
          if (this.cellType[i * n + j] != FLUID_CELL) continue;

          var center = i * n + j;
          var left = (i - 1) * n + j;
          var right = (i + 1) * n + j;
          var bottom = i * n + j - 1;
          var top = i * n + j + 1;
```
- **Tunables / gotchas:** Grid resolution and particle count heavily impact CPU performance; tune viscosity and gravity constants for desired fluid thickness.
- **Best for:** Experimental interactive heroes, generative background canvas art, physics showcases.

### physics-effects/5 — Heavy
- **What you see:** Typography words dropping from above like heavy physical blocks, stacking on an invisible floor and reacting to mouse drags.
- **Tags:** matter-js, physics-typography, rigid-body, gravity-stack, drag-and-drop, dom-sync, 2d-physics
- **Stack:** Matter.js
- **How it works:** Initializes Matter.js Engine and Runner with gravity `y: 1.2`; creates invisible floor/walls and rigid body boxes matching DOM `.word` elements; syncs physics body positions to DOM element transforms every frame.
- **Key code:**
```js
const engine = Engine.create()
const world  = engine.world
world.gravity.y = 1.2
Runner.run(Runner.create(), engine)
```
- **Tunables / gotchas:** Body dimensions must precisely match measured DOM bounding boxes; restitution and friction control bounce and sliding behavior.
- **Best for:** Hero typography introductions, creative studio landing pages, interactive editorial titles.

### physics-effects/6 — Gravity
- **What you see:** Hundreds of trailing particles swirling and pulling toward a custom cursor gravity well, exploding into shockwaves on click.
- **Tags:** particle-system, gravity-well, mouse-attraction, canvas-trails, shockwave, motion-blur, inverse-square-law
- **Stack:** Canvas2D
- **How it works:** Maintains an array of particle objects with position, velocity, and trail history; computes inverse-square attraction force toward mouse coordinates each frame; applies semi-transparent canvas clear rect for fading motion trails.
- **Key code** (verbatim, `physics-effects/6/script.js`):
```js
          /* Cursor gravity */
          if (mouse.active) {
             const dx = mouse.x - p.x
             const dy = mouse.y - p.y
             const d2 = dx * dx + dy * dy
             const d  = Math.sqrt(d2) || 1
             /* Inverse-square pull, capped so we don't blow up
                near the cursor singularity */
             let f = G / Math.max(d2, 400)
             if (f > MAX_FORCE) f = MAX_FORCE
             p.vx += (dx / d) * f
             p.vy += (dy / d) * f
          }
```
- **Tunables / gotchas:** Canvas clearing opacity controls trail length/persistence; particle count should be throttled on mobile devices for 60fps performance.
- **Best for:** Immersive background visuals, interactive ambient landing pages, mouse-reactive hero canvas effects.

### physics-effects/7 — Liquid WebGL Metal
- **What you see:** Glowing turquoise and magenta liquid blobs morphing and flowing behind white heading text "liquidmetal" with glowing ripple trails.
- **Tags:** webgl, glsl, shaders, liquid-distortion, mouse-follow, blob-animation, fluid-effect, cursor-trail, canvas-animation
- **Stack:** WebGL raw, HTML5 Canvas, Vanilla JS
- **How it works:**
  - Fullscreen `<canvas>` with custom vertex/fragment shaders compiled via WebGLRenderingContext.
  - Mouse movement records ripple positions and updates blob coordinates in an animation loop via chained lerp.
  - Uniforms `uRes`, `uTime`, `uBlobs`, `uRipples` pass coordinates and elapsed time to fragment shader.
  - Frame loop calculates delta time and applies subtle sine wave breathing motion to blob positions.
- **Key code:**
```js
let prev = target
for (let i = 0; i < N; i++) {
   const b = blobs[i]
   b.x += (prev.x - b.x) * b.lerp
   b.y += (prev.y - b.y) * b.lerp
   const wob = Math.sin(elapsed * 1.2 + i * 0.7) * (i * 1.2)
   blobUni[i * 2]     = (b.x + wob) * DPR
   blobUni[i * 2 + 1] = (H - b.y - wob) * DPR
}
```
- **Tunables / gotchas:** Blob count, lerp factor, ripple decay rate; high DPR can impact GPU performance on fragment shader heavy scenes.
- **Best for:** Hero sections, immersive landing pages, avant-garde portfolios.

### physics-effects/8 — Sphere Packing WebGL
- **What you see:** Purple and magenta 3柏 reflective spheres settling and packing under gravity around floating heading text "SPHERE PACKING".
- **Tags:** sphere-packing, physics-simulation, 3d-spheres, gravity-toggle, interactive-canvas, vanilla-js, DOM-ui
- **Stack:** vanilla HTML/CSS/JS, WebGL / Canvas
- **How it works:**
  - DOM container with `#app`, `.hero` title, and `.buttons` toolbar with gravity and color toggle controls.
  - Interactive WebGL/Canvas canvas backing rendering spheres with lighting reflections.
  - Button event listeners toggle gravity simulation state and randomize sphere color palettes dynamically.
- **Key code:**
```html
<div id="app">
  <div class="hero">
    <h1>Sphere</h1>
    <h2>Packing</h2>
  </div>
  <div class="buttons">
    <button type="button" id="gravity-btn">Toggle gravity</button>
    <button type="button" id="colors-btn">Random colors</button>
  </div>
</div>
```
- **Tunables / gotchas:** Sphere count, gravity vector strength, restitution/bounce factor; performance drops with excessive overlapping rigid bodies.
- **Best for:** Interactive hero banners, brand showcases, WebGL experiments.

### physics-effects/9 — High-Performance Fluid & Water Simulation
- **What you see:** Complex blue fluid particle simulations and turbulence swirling across dark canvas with real-time particle count and timing metrics.
- **Tags:** fluid-simulation, water-physics, particle-system, wasm, haxe, p5js, d3, high-performance
- **Stack:** p5.js, D3, Haxe, WebAssembly (WASM), C++
- **How it works:**
  - Multi-module architecture combining Haxe Haxe/WASM compiled C++ core (`main.cpp`) for particle grid spatial hashing.
  - Particle state, cells, neighbors, and shaders managed via high-performance WASM memory buffers (`i32x4`).
  - Real-time animation loop renders tens of thousands of particles with fluid velocity color mapping and turbulence.
- **Key code:**
```cpp
const sizePtrs = i32x4.add(gsizes, i32x4.shl(cell, B4));
const size1 = i32.load(i32x4.extract_lane(sizePtrs, 0));
memory.copy(tmpIndices + numIndexBytes, i32x4.extract_lane(cellPtr, 0), size1);
```
- **Tunables / gotchas:** Particle count, grid cell size resolution, time step dt; requires WebAssembly support and careful memory management.
- **Best for:** Scientific visualization, high-end interactive simulations, performance showcases.

### physics-effects/10 — Interactive Glass Sphere & Rapier Physics
- **What you see:** A reflective 3D faceted glass sphere floating against a dark background, responding to pointer and device orientation with smooth spring physics.
- **Tags:** three-js, r3f, rapier, physics, glass-material, postprocessing, nextjs, react, gyroscope
- **Stack:** Three.js, React Three Fiber (R3F), @react-three/rapier, Next.js, postprocessing
- **How it works:**
  - React component hierarchy featuring `<Scene>`, `<Model>`, and custom pointer / orientation hooks.
  - `useAnimatableVec3` hook handles smooth lerping and friction for vector target coordinates and current positions.
  - Device orientation and pointer inputs drive physics forces applied to rigid bodies.
- **Key code:**
```ts
const ease = raf.lerpFactor(easeProp);
const friction = raf.lerpFactor(frictionProp);
target.x = lerp(target.x, 0, friction);
current.x = lerp(current.x, target.x, ease);
```
- **Tunables / gotchas:** Damping, friction coefficients, postprocessing bloom intensity; mobile device orientation permission handling required.
- **Best for:** 3D product showcases, interactive portfolios, immersive WebGL experiences.
