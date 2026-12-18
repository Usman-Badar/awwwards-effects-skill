# Webgl : ThreeJS Effects — deep notes (19 effects)

Written from the real source + visuals. Fields: What you see · Tags · Stack · How it works · Key code · Tunables/gotchas · Best for. Verify exact numbers in the browser.

### webgl-threejs-effects/1 — Clair Obscur: Expedition 33 WebGPU Gommage Effect
- **What you see:** An intricate WebGPU particle system where interactive petal and dust particles disperse smoothly from click and cursor coordinates with custom MSDF typography.
- **Tags:** webgpu, three.js, particles, instanced-mesh, compute-shader, custom-cursor, msdf-text, noise, gommage
- **Stack:** GSAP, Three.js, Vite, Tweakpane, WebGPU
- **How it works:**
  - Instantiates WebGPU renderer and sets up compute/vertex shader pipelines for instanced petal and dust particle simulation.
  - Combines spawn position, birth, life, seed, and scale attributes into custom Float32Array buffers to respect attribute limits.
  - Orchestrates particle birth events, velocities, and lifespan tracking inside a dedicated animation orchestrator class.
  - Renders high-performance MSDF (Multi-channel Signed Distance Field) text elements alongside the WebGPU scene.
- **Key code:**
```js
    this.#birthLifeSeedScale = new Float32Array(this.#MAX_PETAL * 4);
    this.#currentPetalIndex = 0;
    petalGeo.setAttribute('aSpawnPos', new THREE.InstancedBufferAttribute(this.#spawnPos, 3));
    petalGeo.setAttribute('aBirthLifeSeedScale', new THREE.InstancedBufferAttribute(this.#birthLifeSeedScale, 4));
    const material = this.createPetalMaterial(perlinTexture);
    return new THREE.InstancedMesh(petalGeo, material, this.#MAX_PETAL);
```
- **Tunables / gotchas:** WebGPU support requires modern browser flags and compatible hardware; particle limits (`MAX_PETAL`) must be tuned for mobile performance.
- **Best for:** Cinematic landing pages, high-end game promo sites, WebGPU experimental showcases.

### webgl-threejs-effects/2 — Interactive Hover Effects with Three.js | Demo 1
- **What you see:** Images transitioning with fluid distortion shaders as the cursor moves across gallery links, accompanied by smooth camera positioning.
- **Tags:** three.js, glsl-shaders, image-distortion, mouse-tracking, hover-effect, lerp, postprocessing, rAF
- **Stack:** Three.js, OrbitControls, postprocessing, Tweakpane, imagesLoaded
- **How it works:**
  - Creates a Three.js perspective camera, scene, and plane geometries mapped with image textures.
  - Tracks mouse coordinates and calculates velocity vectors to drive custom GLSL shader uniforms (`uMouse`, `uVelo`).
  - Implements smooth damping via linear interpolation (`lerp`) on camera and mesh properties within the rAF loop.
  - Handles window resize events to maintain correct aspect ratios and plane dimensions.
- **Key code:**
```js
camera = new THREE.PerspectiveCamera(70, window.innerWidth / window.innerHeight, 0.01, 10);
camera.position.z = 0.5;
scene = new THREE.Scene();
geometry = new THREE.PlaneGeometry(0.45, 0.3);
material = new THREE.MeshBasicMaterial({ map: texture });
mesh = new THREE.Mesh(geometry, material);
```
- **Tunables / gotchas:** Plane dimensions must match image aspect ratios to prevent distortion; lerp factors need balancing for responsiveness vs smoothness.
- **Best for:** Image galleries, creative portfolios, interactive editorial sites.

### webgl-threejs-effects/3 — Gooey Hover Effects on Images with Three.js
- **What you see:** Organic, liquid-like "gooey" blob distortion effects wrapping around images and UI elements upon cursor hover and click interactions.
- **Tags:** three.js, gsap, morph-svg, gooey-effect, shader-material, svg-path, custom-ease, cursor-follow
- **Stack:** GSAP, SplitText, Draggable, DrawSVG, MorphSVG, CustomEase, Three.js, D3
- **How it works:**
  - Combines GSAP animation plugins (`MorphSVG`, `CustomEase`, `SplitText`) with Three.js shader materials.
  - Passes dynamic uniforms (`u_progressHover`, `u_progressClick`, `u_mouse`, `u_time`) into custom GLSL fragment shaders.
  - Tracks mouse entry/move events per tile to dynamically update hover progression and distortion intensity.
  - Leverages SVG path morphing and custom easing curves to drive smooth topological transitions.
- **Key code:**
```js
        this.uniforms = {
            u_hoverratio: { value: getRatio(this.sizes, hoverTexture.image) },
            u_shape: { value: this.images[2] },
            u_mouse: { value: this.mouse },
            u_progressHover: { value: 0 },
            u_time: { value: this.clock.getElapsedTime() },
            u_res: { value: new THREE.Vector2(window.innerWidth, window.innerHeight) }
        };
        this.material = new THREE.ShaderMaterial({ uniforms: this.uniforms, vertexShader: this.vertexShader, fragmentShader: this.fragmentShader });
```
- **Tunables / gotchas:** Heavy use of GSAP plugins and multi-pass shaders can increase CPU/GPU overhead on lower-end mobile devices.
- **Best for:** Experimental design portfolios, artistic agency sites, creative product showcases.

### webgl-threejs-effects/4 — Sticky Image Effect
- **What you see:** Images lock or "stick" temporarily during vertical scrolling while distortion and RGB split effects react to scroll velocity.
- **Tags:** three.js, sticky-scroll, rgb-shift, scroll-animation, glsl-shaders, lerp, showcase, grab
- **Stack:** Three.js, Next.js, Popmotion
- **How it works:**
  - Manages showcase slides and grab/drag mechanics via dedicated controller classes (`Showcase.js`, `Grab.js`, `Slides.js`).
  - Utilizes custom GLSL shaders (`shaders.js`) to apply RGB split, texture factor blending, and velocity-based distortion.
  - Tracks pointer and scroll offsets in `GLManager.js`, updating uniforms on every animation frame.
  - Applies smooth lerp smoothing to cursor dots and circles for fluid mouse following.
- **Key code:**
```js
        this.lastMousePos.dot.x = lerp(this.lastMousePos.dot.x, this.mousePos.x - this.bounds.dot.width/2, 1);
        this.lastMousePos.circle.x = lerp(this.lastMousePos.circle.x, this.mousePos.x - this.bounds.circle.width/2, 0.15);
        this.lastScale = lerp(this.lastScale, this.scale, 0.15);
        this.DOM.dot.style.transform = `translateX(${this.lastMousePos.dot.x}px) translateY(${this.lastMousePos.dot.y}px)`;
```
- **Tunables / gotchas:** Scroll inertia and sticky thresholds must be calibrated carefully to ensure smooth transitions across varying trackpad speeds.
- **Best for:** Editorial layouts, case study showcases, immersive storytelling pages.

### webgl-threejs-effects/5 — grid starter
- **What you see:** A grid of cards or image planes that magnify, distort, and scale interactively based on proximity to the cursor.
- **Tags:** three.js, grid, mouse-magnification, raycasting, scale-lerp, starter-kit, glsl-shaders
- **Stack:** Three.js
- **How it works:**
  - Organizes grid items into component classes (`Grid.js`, `Card.js`) handling individual mesh positions and states.
  - Calculates squared distance between global mouse position and each card's coordinates on every frame.
  - Interpolates target scale vectors using exponential damping (`Card.#_DefaultScale` to `Card.#_MaxScale`).
  - Updates mesh scales smoothly in the render loop using delta time (`dt`).
- **Key code:**
```js
    let distanceX = Grid.MousePosition.x - this.position.x;
    let distanceY = Grid.MousePosition.y - this.position.y;
    let distance = Math.pow(distanceX, 2) + Math.pow(distanceY, 2);
    this.#_targetScale.lerpVectors(Card.#_DefaultScale, Card.#_MaxScale, Math.max(1 - distance, 0));
    this.mesh.scale.lerp(this.#_targetScale, 1 - Math.pow(0.0002, dt));
```
- **Tunables / gotchas:** Aspect ratio correction is crucial for distance calculations so magnification feels circular rather than elliptical.
- **Best for:** Interactive portfolios, image grids, product selection showcases.

### webgl-threejs-effects/6 — Image Reveal Effect with R3F & GLSL | Demo
- **What you see:** Images dissolving and revealing themselves using 3D Perlin noise and smooth progress uniforms inside a React Three Fiber setup.
- **Tags:** r3f, react, three.js, image-reveal, perlin-noise, glsl-shaders, framer-motion, codrops
- **Stack:** Three.js, R3F, Framer Motion, React, Vite, Tailwind
- **How it works:**
  - Implements custom `ImageRevealMaterial` extending Three.js shader material with vertex and fragment shaders.
  - Integrates 3D Perlin noise functions (`perlin3dNoise.glsl`) into the fragment shader for organic dissolve patterns.
  - Manages reveal progress (`uProgress`) and time uniforms (`uTime`) via React state and animation hooks.
  - Wraps the canvas with a stylized Codrops overlay UI for demo interaction.
- **Key code:**
```js
const ImageRevealMaterial = shaderMaterial(
  { uTexture: new THREE.Texture(), uTime: 0, uProgress: 0, uImageRes: new THREE.Vector2(1, 1), uRes: new THREE.Vector2(1, 1) },
  imageRevealVertexShader,
  imageRevealFragmentShader,
  (self) => { self.transparent = true; }
);
extend({ ImageRevealMaterial });
```
- **Tunables / gotchas:** Texture resolution uniforms must be passed correctly to avoid aspect distortion in noise calculations.
- **Best for:** Hero image reveals, portfolio transitions, modern React WebGL applications.

### webgl-threejs-effects/7 — VFX JS Text Shadow Effect
- **What you see:** A sleek dark screen displaying centered serif text with a glowing, colorful light ray emitting from the cursor position across the canvas.
- **Tags:** text-shadow, glsl-shader, cursor-follow, raymarching, lighting-effect, chromatic-aberration, mouse-interaction, vanilla-js
- **Stack:** vanilla HTML/CSS/JS, WebGL / GLSL shaders
- **How it works:**
  - Fullscreen WebGL canvas overlay driven by custom fragment shader calculating light rays.
  - Passes uniform parameters (`resolution`, `mouse`, `time`, `src`) on `requestAnimationFrame`.
  - Hash functions (`hash`, `hash2`) generate procedural noise and chromatic dispersion.
  - Spectrum mapping creates vibrant RGB light dispersion across text boundaries.
- **Key code:**
```js
vec4 readTex(vec2 uv) {
  if (uv.x < 0. || uv.x > 1. || uv.y < 0. || uv.y > 1.) { return vec4(0); }
  return texture2D(src, uv);
}
vec3 spectrum(float x) {
  return clamp(vec3(cos(x), cos(x - 2.094), cos(x - 4.188)), 0.0, 1.0);
}
```
- **Tunables / gotchas:** Ray intensity and color spectrum multipliers; ensure texture source dimensions match canvas aspect ratio.
- **Best for:** Hero titles, landing page branding, interactive portfolio headers.

### webgl-threejs-effects/8 — Pixel Distortion with Three.js Demo 3
- **What you see:** A grid of portraits or images that distort into particles/pixels based on mouse movement and displacement maps.
- **Tags:** pixel-distortion, threejs, image-displacement, mouse-interaction, grid-gallery, glsl-shader, interactive-canvas
- **Stack:** Three.js, Tweakpane
- **How it works:**
  - Plane geometry textured with images paired with a data texture tracking mouse velocity.
  - Custom vertex/fragment shaders displace pixels dynamically using noise and mouse coordinates.
  - Animation loop updates uniform time and progress variables on each frame.
- **Key code** (verbatim, `js/shader/fragment.glsl`):
```glsl
void main()	{
	vec2 newUV = (vUv - vec2(0.5))*resolution.zw + vec2(0.5);
	vec4 color = texture2D(uTexture,newUV);
	vec4 offset = texture2D(uDataTexture,vUv);
	gl_FragColor = vec4(vUv,0.0,1.);
	gl_FragColor = vec4(offset.r,0.,0.,1.);
	gl_FragColor = color;
	gl_FragColor = texture2D(uTexture,newUV - 0.02*offset.rg);
	// gl_FragColor = offset;

}
```
- **Tunables / gotchas:** Displacement strength and particle density; high grid counts impact mobile performance.
- **Best for:** Portfolio showcases, photo galleries, creative agency sites.

### webgl-threejs-effects/9 — Interactive Particles
- **What you see:** An immersive particle field portrait that ripples and reacts dynamically to cursor touch and dragging motion.
- **Tags:** interactive-particles, threejs, gsap, touch-texture, raycasting, mouse-distortion, canvas-drawing, particle-system
- **Stack:** Three.js, GSAP, Canvas2D
- **How it works:**
  - InteractiveControls uses Raycaster and Plane to map 2D mouse events to 3D space coordinates.
  - TouchTexture generates dynamic canvas trails capturing cursor velocity and positions.
  - WebGLView manages render loop, uniforms update, and particle geometry attributes.
- **Key code:**
```js
this.raycaster.setFromCamera(this.mouse, this.camera);
const intersects = this.raycaster.intersectObjects(this.objects);
if (intersects.length > 0) {
  this.intersection.copy(intersects[0].point);
}
```
- **Tunables / gotchas:** Particle count and touch texture decay rate; requires proper canvas cleanup on window resize.
- **Best for:** Immersive hero sections, interactive art installations, high-end portfolios.

### webgl-threejs-effects/10 — Codrops SDF Lens Blur
- **What you see:** Minimalist geometric shapes with a smooth Signed Distance Field (SDF) lens blur effect following cursor movement.
- **Tags:** sdf, lens-blur, glsl-shader, orthographic-camera, mouse-tracking, minimal-ui, shader-material, vite
- **Stack:** Three.js, Vite
- **How it works:**
  - Orthographic camera setup rendering a full-screen quad with custom SDF fragment shaders.
  - Mouse position tracking with dampening vector lerping (`vMouseDamp`).
  - Fragment shader computes signed distance functions to render smooth blurred borders.
- **Key code** (verbatim, `shaders/fragment.glsl`):
```glsl
void main() {
    vec2 pixel = 1.0 / u_resolution.xy;
    vec2 st = st0 + 0.5;
    vec2 posMouse = mx * vec2(1., -1.) + 0.5;
    
    /* sdf (Round Rect) params */
    float size = 1.2;
    float roundness = 0.4;
    float borderSize = 0.05;
    
    /* sdf Circle params */
    float circleSize = 0.3;
    float circleEdge = 0.5;
    
    /* sdf Circle */
```
- **Tunables / gotchas:** Blur radius and dampening factor; shader precision requires high-p2 density handling.
- **Best for:** Sleek abstract UI backgrounds, modern cursor effects, product showcases.

### webgl-threejs-effects/11 — Creative WebGL Blobs Demo 3
- **What you see:** A sophisticated layout featuring 3D animated organic blobs, typography, and interactive video triggers with dark aesthetic styling.
- **Tags:** webgl-blobs, threejs, gsap, organic-shapes, noise-displacement, typography, video-trigger, creative-layout
- **Stack:** Three.js, GSAP, OrbitControls, Tweakpane
- **How it works:**
  - Scene initialization with Three.js camera, lighting, and custom blob geometry.
  - Shader uniforms (`uTime`, `uNoiseStrength`, `uFreq`) animate vertex positions organically.
  - GSAP timelines sequence UI transitions and text fading.
- **Key code:**
```js
this.clock = new THREE.Clock();
this.mouse = new THREE.Vector2();
this.mouseTarget = new THREE.Vector2();
```
- **Tunables / gotchas:** Noise frequency and amplitude knobs; lighting setups must be tuned for custom blob materials.
- **Best for:** Music labels, creative agency portfolios, immersive landing pages.

### webgl-threejs-effects/12 — React Three Fiber Refraction App
- **What you see:** A React-driven WebGL experience featuring floating 3D diamonds and refracted glass materials synchronized with smooth page scrolling.
- **Tags:** r3f, react-three-fiber, refraction, scroll-driven, diamonds, custom-material, substance, fbo
- **Stack:** Three.js, React Three Fiber, React, Vite
- **How it works:**
  - Declarative R3F components organize 3D meshes and custom shader materials (`RefractionMaterial`).
  - Custom scroll state store (`store.js`) tracks vertical scroll progress across virtual pages.
  - `useFrame` hook updates material uniforms and mesh scales relative to scroll offset.
- **Key code** (verbatim, `src/diamonds/RefractionMaterial.js`):
```js
      void main() {
        vec4 transformedNormal = vec4(normal, 0.);
        vec4 transformedPosition = vec4(position, 1.0);
        #ifdef USE_INSTANCING
          transformedNormal = instanceMatrix * transformedNormal;
          transformedPosition = instanceMatrix * transformedPosition;
        #endif
        worldNormal = normalize( modelViewMatrix * transformedNormal).xyz;
        viewDirection = normalize((modelMatrix * vec4( position, 1.0)).xyz - cameraPosition);;
        gl_Position = projectionMatrix * modelViewMatrix * transformedPosition;
      }`,
```
- **Tunables / gotchas:** Viewport height calculations and lerp smoothing factors; environment map loading required for refraction.
- **Best for:** Product landing pages, high-end storytelling sites, interactive React portfolios.

### webgl-threejs-effects/13 — Morphing Effect with Canvas2D
- **What you see:** A high-resolution silhouette profile portrait that smoothly morphs through a sequence of 24-frame image steps between different subjects when numbered switcher buttons are clicked.
- **Tags:** canvas2d, image-sequence, morphing, sequence-player, frame-interpolation, smooth-transition, portrait-switcher, preloader
- **Stack:** TypeScript, Vite, Canvas2D, imagesLoaded
- **How it works:** Preloads pre-rendered transition image sequences (`1-2`, `2-3`, etc.) via Promises; listens to click events on switcher buttons with data states. Calculates shortest circular path across 5 states; steps through frames via `requestAnimationFrame` using custom ease and `ctx.drawImage()`.
- **Key code:** (`src/main.ts` L77)
```ts
function render() {
  let index = Math.round(normalize(progress, 1, 6) * (loadedImages.length - 1))
  if (index !== currentIndex) {
    currentIndex = index
    if (!ctx || !canvas) return
    ctx.drawImage(loadedImages[index], 0, 0, canvas.width, canvas.height)
  }
  requestAnimationFrame(render)
}
```
- **Tunables / gotchas:** Frame count per transition (24 frames); duration (1000ms); canvas resolution (720x720). Ensure image preloading completes before enabling interaction.
- **Best for:** Interactive model portfolios, product shape transitions, animated sequential storytelling.

### webgl-threejs-effects/14 — Text Hover Effect Using Shaders
- **What you see:** A large central typography heading that ripples and distorts fluidly when the cursor moves across it, powered by a custom GLSL grid displacement shader.
- **Tags:** threejs, glsl-shader, text-hover, grid-distortion, mouse-follow, orthographic-camera, canvas-texture, interactive-typography
- **Stack:** Three.js, Vanilla JavaScript, HTML5 Canvas
- **How it works:** Renders HTML/CSS text onto an offscreen 2D canvas texture mapped to an orthographic Three.js plane. Tracks mouse movement with exponential damping (`easeMove`/`easeIdle`). Computes pixel distance to mouse within a quantized grid in fragment shader to offset UV coordinates by mouse velocity vector.
- **Key code:** (`script.js` L29)
```glsl
  void main() {
    vec2 gridUV = floor(vUv * vec2(u_grid, u_grid)) / vec2(u_grid, u_grid);
    vec2 mouseDirection = u_mouse - u_prevMouse;
    float pixelDistanceToMouse = length(centerOfPixel - u_mouse);
    float strength = smoothstep(0.3, 0.0, pixelDistanceToMouse);
    vec2 uv = vUv - (strength * -mouseDirection * u_strength);
    gl_FragColor = texture2D(u_texture, uv);
  }
```
- **Tunables / gotchas:** Grid resolution (`u_grid` default 40); distortion strength (`u_strength`); damping factor (`easeMove` 0.035). Requires careful canvas high-DPI scaling for crisp text.
- **Best for:** Hero headers, interactive landing pages, high-end design portfolios.

### webgl-threejs-effects/15 — Minimal Dark Home Page
- **What you see:** A sleek dark-themed responsive landing page layout featuring a structured navigation bar, clean Manrope typography, and precise flexbox layout.
- **Tags:** responsive-layout, minimal-design, dark-theme, flexbox, navigation-bar, hero-section, typographic-hierarchy
- **Stack:** Vanilla CSS, HTML5
- **How it works:** Implements a full-height flex column wrapper with a fixed navigation header and a bottom-aligned hero content section. Uses fluid typography, custom scrollbar styling (`scrollbar-gutter: stable`), and CSS media queries for responsive stacking on smaller screens.
- **Key code:** (`css/dev/app.css` L129)
```css
nav {
  position: fixed;
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  width: 100%;
  padding: 2rem;
  z-index: 2;
}
```
- **Tunables / gotchas:** Viewport height handling (`100svh`); responsive breakpoint at `62.5rem` (1000px). Ensure padding scales gracefully on mobile viewports.
- **Best for:** Agency landing pages, portfolio sites, modern dark-mode brand showcases.

### webgl-threejs-effects/16 — GLSL Buffer Fluid Simulation Home Page
- **What you see:** An immersive dark homepage featuring fluid dynamics and multi-pass GLSL buffer shaders (`bufferA`, `bufferB`, `imageShader`) that compute particle density and vorticity.
- **Tags:** glsl-shader, multi-pass, fluid-simulation, buffer-shaders, particle-density, vorticity, webgl-background, procedural-visuals
- **Stack:** WebGL, GLSL Shaders, Vanilla CSS
- **How it works:** Uses multi-pass framebuffers (`bufferA.glsl`, `bufferB.glsl`) to simulate fluid motion and particle interaction over time (`iTime`, `iMouse`), rendering the final output through `imageShader.glsl` with Gaussian smoothing filters and vorticity calculations.
- **Key code:** (`files/bufferA.glsl` L24)
```glsl
      void main() {
          vec2 pos = gl_FragCoord.xy;
          vec3 density = pdensity(pos);
          vec4 blur = SAMPLE(iChannel1, pos, size);
          float vorticity = B(pos+vec2(1,0)).y-B(pos-vec2(1,0)).y-B(pos+vec2(0,1)).x+B(pos-vec2(0,1)).x;
          gl_FragColor = vec4(10.*abs(density.xyy) + 30.*vec3(0,0,abs(blur.z)),1.0);
      }
```
- **Tunables / gotchas:** Buffer resolution and ping-pong render targets can impact performance on lower-end mobile GPUs; radius and decay constants require fine-tuning.
- **Best for:** Generative art installations, high-end experimental agency hero backgrounds, interactive WebGL showcases.

### webgl-threejs-effects/17 — Dissolve Hero Section
- **What you see:** A hero section where text splits and background transitions with a noise-based dissolve and spread effect tied to scroll progress.
- **Tags:** `scroll-driven`, `dissolve-effect`, `noise-shader`, `lenis-scroll`, `gsap-scrolltrigger`, `text-split`, `threejs`, `hero-animation`
- **Stack:** GSAP, ScrollTrigger, SplitText, Lenis, Three.js
- **How it works:**
  - Registers GSAP plugins (`ScrollTrigger`, `SplitText`) alongside smooth scrolling via `Lenis`.
  - Uses an orthographic full-screen plane with a custom fragment shader implementing fbm noise dissolve.
  - Drives uniform `uProgress` via ScrollTrigger scrubbing (`scrub: true`) across the hero bounding box.
- **Key code:**
```glsl
float dissolveEdge = uv.y - uProgress * 1.2;
float noiseValue = fbm(centeredUv * 15.0);
float d = dissolveEdge + noiseValue * uSpread;
float alpha = 1.0 - smoothstep(-pixelSize, pixelSize, d);
gl_FragColor = vec4(uColor, alpha);
```
- **Tunables / gotchas:** `uSpread` noise factor, `Lenis` lerp factor synchronization with ScrollTrigger updates.
- **Best for:** Cinematic hero entrances, scroll-triggered page transitions, luxury brand storytelling.

### webgl-threejs-effects/18 — Image Distortion
- **What you see:** Immersive image slider where vertical scrolling triggers smooth transitions between fullscreen images with liquid wave displacement and RGB shift.
- **Tags:** webgl-image-transition, displacement-map, rgb-shift, scroll-slider, shader-distortion, lenis-smooth-scroll, gsap-scrolltrigger, threejs-plane
- **Stack:** Three.js, GSAP, ScrollTrigger, Lenis
- **How it works:**
  - Scroll container height is dynamically scaled by `(textures.length - 1) * 100` vh.
  - Fragment shader computes `coverUV`, samples displacement map with sine wave modulation, and splits RGB channels (`u_rgbShift`).
  - GSAP tweens shader `u_progress` from `0` to `1` (`duration: 0.8`, `ease: "power3.inOut"`) inside `transitionTo()`.
  - ScrollTrigger updates mapped indices (`Math.round(self.progress * (textures.length - 1))`) during scroll.
- **Key code:**
```js
const material = new THREE.ShaderMaterial({
  uniforms: {
    u_texture0: { value: null }, u_texture1: { value: null },
    u_displacement: { value: null }, u_progress: { value: 0 },
    u_resolution: { value: new THREE.Vector2(width, height) },
    u_strength: { value: 0.8 }, u_rgbShift: { value: 0.05 }, u_scale: { value: 0.15 }
  },
  vertexShader, fragmentShader, transparent: true
});
```
- **Tunables / gotchas:** `u_strength` and `u_rgbShift` control warp and chromatic intensity; ensure texture resolutions are updated on load.
- **Best for:** Portfolio showcases, immersive image galleries, and interactive agency case study sliders.

### webgl-threejs-effects/19 — Shader Dissolve & Edge Glow Transition
- **What you see:** A scroll-driven WebGL transition where an image dissolves outward from a center point using FBM noise and glowing Sobel edges, revealing a second artwork underneath.
- **Tags:** shader-transition, dissolve-effect, edge-glow, sobel-filter, scroll-driven, noise-distortion, threejs, gsap, lenis
- **Stack:** Three.js, GSAP, Lenis
- **How it works:** Two stacked full-screen WebGL canvases driven by Lenis smooth scroll and GSAP timelines; GLSL shaders compute FBM noise displacement, Sobel edge detection glow, sparkle particle maps, and radial dissolve masking.
- **Key code:**
```js
const dissolveMask = smoothstep(dissolveThreshold - 0.03, dissolveThreshold, normalizedDist);
float edge = sobel(uTexture, uv, texelSize);
finalColor += edgeColor * edgeGlow * uEdgeBrightness;
```
- **Tunables / gotchas:** `uDissolve` progress [0-1], noise scale, Sobel weight matrix, screen aspect ratio correction.
- **Best for:** Immersive art galleries, portfolio storytelling, hero image transitions.
