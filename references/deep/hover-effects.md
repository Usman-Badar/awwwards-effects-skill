# Hover Effects — deep notes (20 effects)

Written from the real source + visuals. Fields: What you see · Tags · Stack · How it works · Key code · Tunables/gotchas · Best for. Verify exact numbers in the browser.

### hover-effects/1 — Mouse Scale Image Gallery — HTML CSS JS GSAP
- **What you see:** Moving the cursor horizontally across split image containers dynamically resizes their relative widths via requestAnimationFrame.
- **Tags:** mouse-tracking, image-gallery, dynamic-width, raf-loop, split-layout, horizontal-resize, smooth-interpolation, interactive
- **Stack:** GSAP
- **How it works:**
  - DOM: `.double` container with two `.image-container` elements.
  - CSS: Flex container with percentage widths.
  - JS flow: Listens to `mousemove`, calculates cursor percentage, updates target width, and runs rAF interpolation.
  - Numbers/Eases: Speed factor `0.15`, base widths `66.66%` vs `33.33%`.
  - Function names: `animateWidths`.
- **Key code:**
```js
const animateWidths = () => {
  const delta = xPercent - currentXPercent;
  currentXPercent = currentXPercent + delta * speed;
  const firstWidth = 66.66 - currentXPercent * 0.33;
  const secondWidth = 33.33 + currentXPercent * 0.33;
  firstImage.style.width = `${firstWidth}%`;
  secondImage.style.width = `${secondWidth}%`;
  if (Math.round(currentXPercent) === Math.round(xPercent)) {
    cancelAnimationFrame(rafId);
    rafId = null;
  } else {
    rafId = requestAnimationFrame(animateWidths);
  }
};
```
- **Tunables / gotchas:** Speed factor controls lerp smoothness; rounding check can cause slight stall if precision is too strict.
- **Best for:** Portfolio showcase split screens, hero image comparisons.

### hover-effects/2 — Text Dispersion Effect — HTML CSS JS GSAP
- **What you see:** Hovering over text lines causes individual character spans to disperse outward with random offsets and rotations while background opacity increases.
- **Tags:** text-dispersion, character-split, hover-effect, gsap-timeline, random-transform, rotation, typography, interactive
- **Stack:** GSAP
- **How it works:**
  - DOM: Text elements with `.js-disperse` class split into `.char` spans.
  - CSS: Absolute inline-block positioning for character transforms.
  - JS flow: `splitChars()` creates spans; `mouseenter`/`mouseleave` animates each char to pre-defined transform offsets.
  - Numbers/Eases: Duration `0.75s`, ease `power4.out`.
  - Function names: `splitChars`, `mouseenter`, `mouseleave`.
- **Key code:**
```js
chars.forEach((char, i) => {
  const t = transforms[i % transforms.length];
  gsap.to(char, {
    x: `${t.x}em`,
    y: `${t.y}em`,
    rotation: t.rotationZ,
    duration: 0.75,
    ease: 'power4.out',
    overwrite: true
  });
});
```
- **Tunables / gotchas:** Transform coordinate array; missing `overwrite: true` causes queue buildup on rapid hovering.
- **Best for:** Artistic headings, creative agency portfolios, hero typography.

### hover-effects/3 — Pixelated Image Reveal
- **What you see:** Hovering over an image card triggers a grid of pixels to dynamically appear and disappear in a randomized stagger pattern, revealing the underlying image.
- **Tags:** pixelated-reveal, grid-animation, stagger, random-order, image-hover, clip-effect, card-hover, interactive
- **Stack:** GSAP
- **How it works:**
  - DOM: Card container with dynamically generated `.pixelated-image-card__pixel` grid elements.
  - CSS: Absolute grid overlay covering the card area.
  - JS flow: Grid generation with `gridSize = 7`, randomized stagger `gsap.to` with `from: 'random'`, and delayed call toggle.
  - Numbers/Eases: `animationStepDuration = 0.3s`, `gridSize = 7`.
  - Function names: `animatePixels`.
- **Key code:**
```js
gsap.to(pixels, {
  display: 'block',
  duration: 0,
  stagger: {
    each: staggerDuration,
    from: 'random'
  }
});
delayedCall = gsap.delayedCall(animationStepDuration, () => {
  if (activate) activeCard.style.display = 'block';
  else activeCard.style.display = 'none';
});
```
- **Tunables / gotchas:** `gridSize` controls pixel density; touch device click handler fallback required.
- **Best for:** E-commerce product cards, portfolio grid items, interactive image galleries.

### hover-effects/4 — Menu with Marquee Hover
- **What you see:** Hovering menu items slides in an infinite marquee banner from the closest edge (top or bottom) with smooth expo easing.
- **Tags:** marquee-hover, edge-detection, menu-animation, gsap-timeline, infinite-scroll, hover-effect, navigation, interactive
- **Stack:** GSAP
- **How it works:**
  - DOM: Menu items containing `.menu__item-link` and `.marquee` with `.marquee__inner-wrap`.
  - CSS: Absolute positioning for hidden marquee wrappers.
  - JS flow: Edge detection calculates entry direction (`top` vs `bottom`), then GSAP timeline sets starting position and animates to `y: '0%'`.
  - Numbers/Eases: Duration `0.6s`, ease `expo.out`.
  - Function names: `closestEdge`, `findClosestEdge`, `mouseEnter`, `mouseLeave`.
- **Key code:**
```js
mouseEnter(ev) {
  const edge = this.findClosestEdge(ev);
  gsap.timeline({ defaults: this.animationDefaults })
    .set(this.DOM.marquee, { y: edge === 'top' ? '-101%' : '101%' }, 0)
    .set(this.DOM.marqueeInner, { y: edge === 'top' ? '101%' : '-101%' }, 0)
    .to([this.DOM.marquee, this.DOM.marqueeInner], { y: '0%' }, 0);
}
```
- **Tunables / gotchas:** Edge detection math relies on accurate offset positioning; overflow hidden required.
- **Best for:** Modern agency navigation menus, footer links, interactive headers.

### hover-effects/5 — 3D Letters Menu Hover Effect
- **What you see:** Hovering menu items reveals floating thumbnail images and 3D-transformed text letters that follow the mouse with smooth lerp interpolation and perspective rotation.
- **Tags:** 3d-letters, mouse-tracking, image-reveal, perspective, lerp-smoothing, raf-loop, menu-hover, typography
- **Stack:** GSAP, SplitType, imagesLoaded
- **How it works:**
  - DOM: Menu structure with split text characters and absolute reveal image containers.
  - CSS: 3D perspective wrapper (`perspective: 1000px`), transform-style preserve-3d.
  - JS flow: rAF loop updates interpolated mouse coordinates (`lerp`), setting translation, rotation, and filter styles.
  - Numbers/Eases: Lerp factor (`amt`), durations up to `1.3s`.
  - Function names: `render`, `lerp`, `findClosestEdge`, `initEvents`.
- **Key code:**
```js
this.animatableProperties.tx.previous = lerp(this.animatableProperties.tx.previous, this.animatableProperties.tx.current, this.animatableProperties.tx.amt);
this.animatableProperties.ty.previous = lerp(this.animatableProperties.ty.previous, this.animatableProperties.ty.current, this.animatableProperties.ty.amt);
this.animatableProperties.rotation.previous = lerp(this.animatableProperties.rotation.previous, this.animatableProperties.rotation.current, this.animatableProperties.rotation.amt);
gsap.set(this.DOM.reveal, {
    x: this.animatableProperties.tx.previous,
    y: this.animatableProperties.ty.previous,
    rotation: this.animatableProperties.rotation.previous
});
```
- **Tunables / gotchas:** High DOM node count from character splitting; requires `imagesLoaded` preloader.
- **Best for:** High-end creative agency portfolios, featured project lists, immersive showcases.

### hover-effects/6 — Distributed Letters Animation Layout
- **What you see:** Interacting with panel items scatters subtitle letters across the image wrapper using randomized spatial offsets before settling into position.
- **Tags:** distributed-letters, scatter-animation, panel-layout, random-offset, gsap-timeline, text-animation, layout-transition, interactive
- **Stack:** GSAP, SplitType, imagesLoaded
- **How it works:**
  - DOM: Panel containers with title/subtitle elements and image wrappers.
  - CSS: Relative positioning for panel items and absolute spans for characters.
  - JS flow: Bounding client rect calculations position subtitle characters relative to image centers with random `x`/`y` offsets (`gsap.utils.random`).
  - Numbers/Eases: Duration ranges `0.2s` to `1s`, eases like `power4.inOut`.
  - Function names: `initEvents`, `calcRects`, `positionChars`.
- **Key code:**
```js
const imgRect = item.DOM.imgWrap.getBoundingClientRect();
for (const [_, char] of item.DOM.subtitleChars.entries()) {
    gsap.set(char, { x: 0, y: 0 });
    const subtitleCharRect = char.getBoundingClientRect();
    const charPosition = {
        x: imgRect.left + imgRect.width/2 - subtitleCharRect.left - subtitleCharRect.width/2 + gsap.utils.random(-150, 150),
        y: imgRect.top + imgRect.height/2 - subtitleCharRect.top - subtitleCharRect.height/2 + gsap.utils.random(-250, 250)
    };
    gsap.set(char, charPosition);
}
```
- **Tunables / gotchas:** Window resize recalculates character rects to prevent broken positioning; font load dependency.
- **Best for:** Editorial landing pages, creative portfolios, dynamic feature showcases.

### hover-effects/7 — Repetition Hover Effect
- **What you see:** A sleek list of menu items where hovering triggers a repeating striped or sliced multi-element image layout expanding smoothly with GSAP timelines.
- **Tags:** repetition-hover, image-hover, gsap-timeline, stagger, overflow-hidden, custom-cursor, css-grid, transform-scale
- **Stack:** `GSAP`, `imagesLoaded`
- **How it works:** 
  - Dynamic injection of repetitive inner image elements (`image__wrap` and multiple `image__element`) inside `.image` based on `dataset.repetitionElems`.
  - Background image URL extracted via regex from inline styles, then cleared on the host element.
  - GSAP timelines orchestrate staggered scaling and translation of the repeated wrapper slices on hover enter/leave.
  - Custom cursor tracking coordinates smoothly across the viewport.
- **Key code:**
```js
let innerHTML = '';
for (let i = 0, len = this.totalInnerElems || 1; i <= len - 1; ++i) {
    innerHTML += i === 0 ? 
        `<div class="image__wrap"><div class="image__element" style="background-image:url(${this.bgImage})"></div></div>` :
        `<div class="image__element" style="background-image:url(${this.bgImage})"></div>`    
}
this.DOM.el.innerHTML = innerHTML;
```
- **Tunables / gotchas:** `dataset.repetitionElems` configures layer count (clamped to min 2); ensure image aspect ratios match wrapper containers to prevent distortion.
- **Best for:** High-end agency portfolio links, interactive image reveals, and experimental gallery navigation.

### hover-effects/8 — Inline Menu Layout with Page Animation
- **What you see:** A sophisticated inline menu layout where mouse movement smoothly lerps trailing hover images and clicking an item triggers a full-page transition to detailed content views.
- **Tags:** inline-menu, page-transition, lerp-smoothing, mouse-tracking, image-trail, content-reveal, split-type, gsap
- **Stack:** `GSAP`, `SplitType/Splitting`, `imagesLoaded`
- **How it works:**
  - `MenuController` maintains animatable properties (`tx`, `ty`, `rotation`) with interpolation (`amt: 0.08`) inside an `rAF` loop.
  - `MenuItem` instances create floating reveal image wrappers (`hover-reveal`, `hover-reveal__inner`, `hover-reveal__img`) populated from dataset entries.
  - Click handlers trigger coordinated GSAP timelines hiding the menu and sliding in `.content-wrap .content` items with a back button control.
- **Key code:**
```js
this.animatableProperties = {
    tx: {previous: 0, current: 0, amt: 0.08},
    ty: {previous: 0, current: 0, amt: 0.08},
    rotation: {previous: 0, current: 0, amt: 0.05}
};
```
- **Tunables / gotchas:** Interpolation amount (`amt`) controls lag/momentum feel; requires precise DOM sizing for smooth coordinate mapping.
- **Best for:** Immersive editorial sites, case study showcases, and interactive portfolio landing pages.

### hover-effects/9 — Gooey Text Hover Effect | Demo 1 |
- **What you see:** Typography items that morph and fuse together with an organic fluid gooey SVG filter effect (`feGaussianBlur` and `feColorMatrix`) upon mouse hover.
- **Tags:** gooey-text, svg-filter, fe-gaussian-blur, fe-color-matrix, text-morph, hover-animation, gsap
- **Stack:** `GSAP`
- **How it works:**
  - SVG filter definitions containing `<feGaussianBlur>` and `<feColorMatrix>` applied to text group elements via CSS/inline styles.
  - JavaScript tracks mouseenter/mouseleave events, triggering a GSAP timeline that animates `stdDeviation` values on the blur primitive.
  - On timeline completion/reverse, the filter is disabled (`filter: none`) to optimize rendering performance.
- **Key code:**
```js
this.tl = gsap.timeline({
    paused: true,
    onComplete: () => { this.DOM.textsGroupEl.style.filter = 'none'; },
    onUpdate: () => { this.DOM.feBlur.setAttribute('stdDeviation', this.primitiveValues.stdDeviation) }
})
.to(this.primitiveValues, { duration: 0.8, ease: "none", startAt: {stdDeviation: 0}, stdDeviation: 1 }, 0)
```
- **Tunables / gotchas:** High blur standard deviation values can impact GPU composite layers; tweak color matrix alpha thresholds for optimal liquid viscosity.
- **Best for:** Psychedelic branding, creative agency headers, and playful interactive typographic menus.

### hover-effects/10 — Three.js Texture Transition Hover Effect
- **What you see:** A WebGL plane subject where hovering or moving across coordinates triggers a smooth shader-based texture transition with displacement maps.
- **Tags:** threejs, webgl, texture-transition, glsl-shaders, raycasting, displacement-map, mouse-hover
- **Stack:** `Three.js`
- **How it works:**
  - `PlaneBufferGeometry` with a custom `ShaderMaterial` utilizing GLSL vertex and fragment shaders.
  - Fragment shader accepts uniform samplers (`disp`, `tex1`, `tex2`) and a `dispFactor` uniform to blend textures based on displacement red channel values.
  - `THREE.Raycaster` and mouse coordinate listeners drive uniform updates and transition loops.
- **Key code:**
```glsl
uniform float dispFactor; 
uniform sampler2D disp; 
uniform sampler2D tex1; 
uniform sampler2D tex2; 
void main() {
  vec2 uv = vUv;
  vec4 disp = texture2D(disp, uv);
  float mixit = clamp((disp.r - (dispFactor * 1.1 - 0.05)) * (1.0 / 0.05), 0.0, 1.0);
  gl_FragColor = mix(texture2D(tex2, uv), texture2D(tex1, uv), mixit);
}
```
- **Tunables / gotchas:** Ensure texture power-of-two dimensions or proper WebGL wrapping/filtering settings; adjust displacement thresholds for smooth cross-fades.
- **Best for:** Image sliders, immersive portfolio showcases, and high-impact hero product switches.

### hover-effects/11 — Menu Hover Image Animation |
- **What you see:** A rapid menu hover effect featuring smooth mouse following, image reveal containers with overflow hidden, and luxury typography scaling.
- **Tags:** rapid-image-hover, menu-animation, locomotive-scroll, cursor-tracking, lerp-smoothing, gsap, image-reveal
- **Stack:** `GSAP`, `Locomotive Scroll`, `imagesLoaded`
- **How it works:**
  - Global `mousemove` listener caches mouse position and computes movement direction vectors.
  - `MenuItem` dynamically creates `.hover-reveal` DOM structures appending background images loaded via Webpack imports.
  - rAF loop interpolates reveal position towards current mouse coordinates with velocity-based tilt/rotation.
- **Key code:**
```js
this.DOM.reveal = document.createElement('div');
this.DOM.reveal.className = 'hover-reveal';
this.DOM.revealInner = document.createElement('div');
this.DOM.revealInner.className = 'hover-reveal__inner';
this.DOM.revealImage = document.createElement('div');
this.DOM.revealImage.className = 'hover-reveal__img';
```
- **Tunables / gotchas:** Requires proper z-indexing between menu items and floating reveal layers; match lerp damping coefficients (`amt`) to scroll velocity.
- **Best for:** Fashion portfolios, architecture studios, and sleek editorial navigation headers.

### hover-effects/12 — Interactive ASCII / Symbol Grid Component Demo
- **What you see:** An interactive container grid of ASCII symbols and blocks that dynamically highlight, scramble, and respond to cursor proximity.
- **Tags:** ascii-grid, symbol-scramble, interactive-component, mouse-proximity, grid-overlay, generative-ui, dom-grid
- **Stack:** Vanilla JS, CSS
- **How it works:**
  - Calculates grid columns and rows based on container dimensions and `config.blockSize`.
  - Generates grid blocks populated with random symbols or empty spaces according to `emptyRatio` and `scrambleRatio`.
  - Mousemove listeners detect proximity within `detectionRadius`, updating block text content and trigger intervals dynamically.
- **Key code** (verbatim, `script.js`):
```js
		const clusterCount = Math.floor(Math.random() * config.clusterSize) + 1
		let currentBlock = closestBlock
		let activeBlocks = [closestBlock]
		for (let i = 0; i < clusterCount; i++) {
			const neighbors = blocks.filter(neighbor => {
				if (activeBlocks.includes(neighbor)) return false
				const dx = Math.abs(neighbor.gridX - currentBlock.gridX)
				const dy = Math.abs(neighbor.gridY - currentBlock.gridY)
				return dx <= 1 && dy <= 1
			})
			if (neighbors.length === 0) break
```
- **Tunables / gotchas:** Large grid sizes can create thousands of DOM elements; consider canvas/WebGL rendering if performance drops on mobile devices.
- **Best for:** Cyberpunk interfaces, developer portfolio heroes, and technical product landings.

### hover-effects/13 — Interactive ASCII Logo
- **What you see:** A full-screen monospace character grid renders an underlying logo silhouette using density characters, with individual cells springing and scattering away from the cursor.
- **Tags:** ascii-art, canvas-2d, particle-physics, mouse-interaction, interactive-grid, typography, dynamic-sampling, procedural-animation
- **Stack:** Canvas2D
- **How it works:** Samples an image onto an offscreen canvas to compute pixel brightness, maps bright pixels to density characters (`ASCII_CHARS`), runs a spring-damper physics loop in `updatePhysics()`, and redraws the grid and active characters every frame via `requestAnimationFrame`.
- **Key code:**
```js
function sampleLogoIntoCells() {
  const rect = logoImg.getBoundingClientRect();
  const logoCols = Math.ceil(rect.width / CELL_STEP);
  const sampleCanvas = document.createElement("canvas");
  sampleCanvas.width = logoCols;
  const sampleCtx = sampleCanvas.getContext("2d");
  sampleCtx.drawImage(logoImg, 0, 0, logoCols, logoRows);
  const { data } = sampleCtx.getImageData(0, 0, logoCols, logoRows);
}
```
- **Tunables / gotchas:** `CELL_SIZE` (8px), `PUSH_RADIUS` (5), `SPRING` (0.025), `DAMPING` (0.5); performance scales with grid dimensions.
- **Best for:** Creative agency branding, tech portfolios, retro aesthetic hero sections.

### hover-effects/14 — Cappen Fluid Simulation
- **What you see:** A rich, interactive WebGL fluid simulation where cursor movements create smooth, swirling color density and velocity ripples across the screen.
- **Stack:** Three.js
- **How it works:** Uses multi-pass FBO (framebuffer object) shaders for advection, diffusion, pressure solving, and divergence calculation in WebGL, driven by an orthographic quad renderer.
- **Key code:**
```js
new FluidSimulation(document.getElementById("fluid"), {
  simResolution: 256,
  dyeResolution: 1024,
  curl: 50,
  velocityDissipation: 0.95,
  dyeDissipation: 0.95,
  forceStrength: 8.5
});
```
- **Tunables / gotchas:** `simResolution`, `curl` turbulence, `velocityDissipation`; heavy GPU usage on mobile devices.
- **Best for:** Immersive landing page backgrounds, high-end design showcases, interactive art installations.

### hover-effects/15 — Griflan Hover Effect | Codegrid
- **What you see:** Hovering over service rows expands their height, reveals thumbnail images, and drops physics-enabled floating tags that bounce off container walls using Matter.js.
- **Tags:** physics-engine, matter-js, gsapon hover-expand, tag-cloud, elastic-easing, interactive-cards, custom-cursor
- **Stack:** GSAP, Matter.js
- **How it works:** Initializes a Matter.js 2D physics engine with gravity (`y: 2`) and bounding walls inside each service item, spawning tag bodies with random initial velocities and positions on hover.
- **Key code:**
```js
engine = Engine.create({ gravity: { x: 0, y: 2 } });
const body = Bodies.rectangle(startX, startY, tagWidth, tagHeight, {
  chamfer: { radius: tagHeight / 2 },
  restitution: 0.15,
  friction: 0.6,
  density: 0.002
});
```
- **Tunables / gotchas:** `restitution` (0.15), `gravity`, `elastic.out(1,0.5)` duration (0.75s); ensure cleanup on mouseleave to avoid memory leaks.
- **Best for:** Agency service menus, interactive feature showcases, playful portfolio item listings.

### hover-effects/16 — Text Hover Animation
- **What you see:** Hovering over text items triggers a radial thumbnail gallery arrangement that orbits smoothly around the mouse pointer position.
- **Tags:** cursor-follow, image-trail, circular-layout, trigonometry, gsap-ticker, mouse-interaction, gallery-hover
- **Stack:** GSAP
- **How it works:** Computes circular item positions using trigonometry (`Math.sin`/`Math.cos`), lerps mouse coordinates (`currentX += (targetX - currentX) * 0.1`), and animates gallery items using a GSAP ticker loop.
- **Key code:**
```js
const angle = currentAngle + index * angleIncrement;
const x = currentX + radius * Math.cos(angle) - item.offsetWidth / 2;
const y = currentY + radius * Math.sin(angle) - item.offsetHeight / 2;
gsap.to(item, { x: x, y: y, opacity: show ? 1 : 0, duration: 0.5, ease: "power1.out" });
```
- **Tunables / gotchas:** `radius` (300px), lerp factor (0.1), angle increment; ensure container bounds calculation is accurate.
- **Best for:** Portfolio hover previews, creative agency team sections, interactive image showcases.

### hover-effects/17 — JavaScript Turbulent Inversion Lens Hover Effect
- **What you see:** A magnifying lens effect follows the cursor over an image, applying turbulence noise distortion and color inversion inside the lens radius.
- **Tags:** glsl-shader, webgl, inversion-lens, noise-distortion, mouse-tracking, threejs, custom-cursor, interactive-image
- **Stack:** Three.js, Vite, lil-gui
- **How it works:** Uses a full-screen WebGL plane with custom GLSL fragment and vertex shaders that compute UV distortion based on procedural noise and distance from the lerped mouse uniform.
- **Key code:**
```js
uniforms = {
  u_texture: { value: texture },
  u_mouse: { value: new THREE.Vector2(0.5, 0.5) },
  u_radius: { value: 0.0 },
  u_turbulenceIntensity: { value: config.turbulenceIntensity }
};
```
- **Tunables / gotchas:** `maskRadius` (0.15), `lerpFactor` (0.05), `turbulenceIntensity` (0.075); require proper texture aspect ratio scaling in shaders.
- **Best for:** Product zoom viewers, editorial image showcases, interactive photography portfolios.

### hover-effects/18 — Interactive Team Section (JavaScript)
- **What you see:** Hovering over team member portrait thumbnails smoothly scales the image while splitting and animating team member names upward using GSAP and SplitText.
- **Tags:** text-split, gsap-splittext, image-scale, stagger-animation, hover-effect, team-section, interactive-ui, clip-path
- **Stack:** GSAP, SplitText, Vite
- **How it works:** Registers `SplitText` to break headings into individual character spans (`.letter`), applying staggered vertical translations (`y: "-100%"`) and container mouse listeners on hover.
- **Key code** (verbatim, `script.js`):
```js
      img.addEventListener("mouseenter", () => {
        gsap.to(img, {
          width: 140,
          height: 140,
          duration: 0.5,
          ease: "power4.out",
        });

        gsap.to(letters, {
          y: "-100%",
          ease: "power4.out",
          duration: 0.75,
          stagger: {
            each: 0.025,
            from: "center",
          },
        });
      });
```
- **Tunables / gotchas:** Stagger `each` (0.025s), `power4.out` ease, image dimension scaling (70px to 140px); requires Commercial GSapes License for SplitText in production.
- **Best for:** About pages, team directories, agency personnel grids, editorial sections.

### hover-effects/19 — SpencerGabor Magnetic Cards
- **What you see:** A cluster of draggable/floating image cards that react magnetically to cursor movement and velocity, pushing away and tilting with spring physics.
- **Tags:** mouse-effect, magnetic-cards, spring-physics, hover-interaction, cursor-follow, parallax-cards
- **Stack:** GSAP
- **How it works:** 
  - Mouse velocity tracked via `mousemove` with smoothing factor (`CURSOR_SMOOTHING`).
  - `gsap.ticker.add` runs an animation loop calculating proximity force (`PROXIMITY_RADIUS`) and neighbor influence falloff.
  - Spring physics integration updates position (`x`, `y`) and rotation (`r`) each frame using stiffness, friction, and velocity vectors.
  - Cards return to rest positions (`restX`, `restY`, `restR`) when cursor leaves or stops.
- **Key code:**
```js
gsap.ticker.add(() => {
  const forces = cardPhysics.map(calculatePushForce);
  cardPhysics.forEach((card, i) => {
    const { fx, fy } = applyNeighborInfluence(forces, i);
    card.vx = (card.vx + (card.restX + fx - card.x) * SPRING_STIFFNESS) * BOUNCE_FRICTION;
    card.vy = (card.vy + (card.restY + fy - card.y) * SPRING_STIFFNESS) * BOUNCE_FRICTION;
    card.x += card.vx;
    card.y += card.vy;
    gsap.set(card.el, { x: card.x, y: card.y, rotation: card.r });
  });
});
```
- **Tunables / gotchas:** Adjust `PROXIMITY_RADIUS`, `PUSH_FORCE`, and `SPRING_STIFFNESS` for sensitivity; guard against mobile touch viewports where hover doesn't apply.
- **Best for:** Hero sections, interactive portfolio showcases, landing page teasers.

### hover-effects/20 — Folder Stack Hover Effect
- **What you see:** Stacked folder items in rows that lift up and fan out preview thumbnail images with randomized rotations and back easing on hover while dimming inactive siblings.
- **Tags:** hover-interaction, image-fan, folder-preview, card-stack, stagger-animation, layout-grid
- **Stack:** GSAP, ScrollTrigger
- **How it works:**
  - Folders structured in responsive rows with `.folder-preview` containing absolute preview images.
  - On `mouseenter`, non-hovered folders receive `.disabled` class for opacity/color dimming.
  - Active folder wrapper lifts up (`y: 0`) and preview images fan out upward (`y: '-100%'`) with staggered delays and randomized angles.
  - Reverses smoothly on `mouseleave` back to resting state (`y: 25`, `y: '0%'`).
- **Key code:**
```js
images.forEach((img, i) => {
  const rotation = i === 0 ? gsap.utils.random(-20, -10) : i === 1 ? gsap.utils.random(-10, 10) : gsap.utils.random(10, 20);
  gsap.to(img, {
    y: '-100%',
    rotation,
    duration: 0.25,
    ease: 'back.out(1.7)',
    delay: i * 0.025,
  });
});
```
- **Tunables / gotchas:** Adjust `back.out(1.7)` overshoot, image random angle ranges, and mobile breakpoint (`1000px`) disable logic.
- **Best for:** Category lists, navigation indexes, agency work showcases.
