# 3D Animation — deep notes (22 effects)

Written from the real source + visuals. Fields: What you see · Tags · Stack · How it works · Key code · Tunables/gotchas · Best for. Verify exact numbers in the browser.

### 3d-animation/1 — threejs-font-grid
- **What you see:** A 3D grid of extruded Japanese font characters illuminated by directional and rotating lights, reacting to mouse raycasting.
- **Tags:** threejs, webgl, 3d-font, grid, raycasting, lighting, animation, text-geometry
- **Stack:** Three.js
- **How it works:** 
  - Instantiates `THREE.FontLoader` with embedded font data and `THREE.TextGeometry` with bevel settings.
  - Builds a 6x6 grid of character meshes with calculated spacing and random offset assignments.
  - Updates mouse position vector on `mousemove` and tests intersections via `THREE.Raycaster`.
  - Runs a continuous `requestAnimationFrame` render loop with a rotating light and shadow-free scene.
- **Key code:**
```js
class Char {
  constructor(item) {
    this.font = new THREE.FontLoader().parse(font);
    this.geom = new THREE.TextGeometry(item, {
      font: this.font, size: 3, height: 13, curveSegments: 1, bevelEnabled: true
    });
  }
}
```
- **Tunables / gotchas:** Adjust grid rows/cols and character extrusion depth (`height`, `bevelThickness`). Heavy geometry counts can impact mobile frame rates.
- **Best for:** 3D hero sections, interactive typography showcases, WebGL landing pages.

### 3d-animation/2 — Three HTML Canvas
- **What you see:** DOM elements mapped and projected dynamically onto 3D WebGL geometries using custom projection shaders and canvas capture.
- **Tags:** threejs, html-to-canvas, glsl, shaders, projection, webgl, lenis, vite
- **Stack:** Lenis, Three.js, p5.js, Vite, Tailwind, Canvas2D
- **How it works:**
  - Collects document CSS rules and renders HTML DOM nodes into canvases via custom utility classes.
  - Sets up a PerspectiveCamera and WebGL scene with custom `ProjectedMaterial` shaders.
  - Applies projection view and projection matrices (`projectorViewMatrix`, `projectorProjectionMatrix`) for texture mapping.
  - Coordinates rAF updates, window resizing, and smooth lerping for interactive 3D panels.
- **Key code:**
```js
this.camera = new THREE.PerspectiveCamera(CAMERA_FOV, this.aspectRatio, 1, 100);
this.camera.position.copy(REST_POSITION);
this.camera.lookAt(LOOK_TARGET);
```
- **Tunables / gotchas:** Canvas capture performance depends on DOM complexity; ensure CSS rules are fully collected before projection.
- **Best for:** Interactive UI showcases, brand presentations, advanced WebGL portfolios.

### 3d-animation/3 — Cinematic Scroll Animations
- **What you see:** Multi-variant cinematic scroll-driven 3D scenes featuring cylinder carousels, text splitting, and synchronized camera framing.
- **Tags:** gsap, scrolltrigger, splittext, threejs, r3f, react, scroll-driven, cinematic
- **Stack:** GSAP, ScrollTrigger, SplitText, CustomEase, Three.js, R3F, postprocessing, OGL, React, Vite, Tailwind
- **How it works:**
  - Integrates GSAP `ScrollTrigger` and `ScrollSmoother` with React Three Fiber (`@react-three/fiber`).
  - Splits title and paragraph text using `SplitText` for staggered letter/word animations.
  - Animates cylinder carousel rotations and scene properties synced to scroll progress (`scrub: 1`).
  - Applies custom easing curves (`cinematicSmooth`, `cinematicSilk`, `cinematicFlow`) for high-end cinematic feel.
- **Key code:**
```js
gsap.registerPlugin(ScrollTrigger, ScrollSmoother, SplitText);
ScrollTrigger.create({
  trigger: containerRef.current,
  start: 'top top',
  end: 'bottom bottom',
  scrub: 1
});
```
- **Tunables / gotchas:** Scrub smoothness and pin spacing require careful tuning across mobile and desktop viewports.
- **Best for:** Storytelling landing pages, product launch sites, high-end agency portfolios.

### 3d-animation/4 — Delphi - Clone yourself
- **What you see:** Dynamic generation and spatial arrangement of image planes in a 3D grid with smooth opacity transitions and mouse interactivity.
- **Tags:** threejs, gsap, react, vite, image-grid, 3d-planes, opacity-fade, interactive
- **Stack:** GSAP, Three.js, React, Vite, Tailwind
- **How it works:**
  - Loads texture images asynchronously via `THREE.TextureLoader` and assigns them to plane geometries.
  - Places image meshes across calculated 3D coordinates with cell margins and double-sided materials.
  - Uses GSAP to tween material opacity from 0 to 0.85 upon successful texture loading.
  - Manages component state and responsive layouts inside React functional components.
- **Key code:**
```js
textureLoader.load(url, (tex) => {
    tex.minFilter = THREE.LinearFilter;
    mat.map = tex;
    mat.needsUpdate = true;
    gsap.to(mat, { opacity: 0.85, duration: 1 });
});
```
- **Tunables / gotchas:** Image loading latency can cause pop-in; preloading textures or using compressed assets is recommended.
- **Best for:** Photo galleries, portfolio grids, immersive brand showcases.

### 3d-animation/5 — Shoe Finder Grid
- **What you see:** An interactive 3D product grid with smooth camera rigging, mini-map navigation, custom shaders, and responsive tile hovering.
- **Tags:** threejs, r3f, nextjs, react, grid, camera-rig, minimap, shaders, ecommerce
- **Stack:** Three.js, R3F, Framer Motion, React, Next.js, Tailwind, Canvas2D
- **How it works:**
  - Calculates grid dimensions and item spacings dynamically based on configuration parameters.
  - Manages camera rig position, target vectors, velocity, and zoom states in a dedicated state module.
  - Renders interactive shoe tiles with custom GLSL shaders handling uniforms like `uTime`, `uOpacity`, and `uActive`.
  - Links minimap navigation and UI controls to the main 3D scene camera and grid state.
- **Key code:**
```js
export const calculateGridDimensions = (count) => {
    const rows = Math.ceil(count / CONFIG.gridCols);
    const spacing = CONFIG.itemSize + CONFIG.gap;
    return { width: CONFIG.gridCols * spacing, rows, spacing };
};
```
- **Tunables / gotchas:** High item counts in Next.js require proper instancing or recycling to maintain 60 FPS performance.
- **Best for:** E-commerce product catalogs, sneaker stores, interactive product selectors.

### 3d-animation/6 — Video Projection VWLAB
- **What you see:** Grid items scaling and repositioning in 3D space with video textures, coordinated via GSAP timelines and OrbitControls.
- **Tags:** threejs, gsap, video-texture, grid-transition, orbitcontrols, timeline, webgl
- **Stack:** GSAP, Flip, Three.js, OrbitControls, Vite, Canvas2D
- **How it works:**
  - Initializes WebGL scene with OrbitControls and creates structured model/grid collections.
  - Builds GSAP timelines with defaults like `ease: 'power1.out'` to orchestrate entry and exit transitions.
  - Loops through grid children, tweening scale (`x, y, z` to 0) and position (`z` offsets) with staggered delays.
  - Manages state flags (`is_animating`) to prevent overlapping animation triggers during user interaction.
- **Key code:**
```js
const tl = gsap.timeline({
    defaults: { ease: 'power1.out', duration: this.duration },
    onComplete: () => { this.is_animating = false }
});
grid.children.forEach((child, index) => {
    tl.to(child.scale, { x: 0, y: 0, z: 0, ease: 'power3.inOut' }, index * 0.001);
});
```
- **Tunables / gotchas:** Stagger intervals (`index * 0.001`) must be balanced against total grid size to keep transitions snappy.
- **Best for:** Video showcases, portfolio project switchers, creative agency site headers.

### 3d-animation/7 — On-Scroll 3D Carousel
- **What you see:** Circular 3D carousels of editorial fashion images rotating smoothly as the user scrolls down the page, with synchronized title splitting and zoom transitions.
- **Tags:** 3d-carousel, scroll-driven, perspective-3d, gsap-scrolltrigger, text-splitting, image-gallery, rotation, transform-style.
- **Stack:** GSAP, ScrollTrigger, ScrollSmoother, SplitText, imagesLoaded.
- **How it works:** 
  - Sets up CSS 3D perspective wrapper (`.scene-wrapper`) with carousel cells positioned using trigonometric angles (`rotateY * translateZ`).
  - ScrollSmoother normalizes scroll while ScrollTrigger orchestrates rotation and scaling of carousel items.
  - Custom functions `setupCarouselCells()` compute 3D coordinates based on dataset radius.
  - Timelines handle zoom-in transitions (`z: 1500`, `rotationZ: 270`) on selection.
- **Key code:**
```js
const getCarouselCellTransforms = (count, radius) => {
  const angleStep = 360 / count;
  return Array.from({ length: count }, (_, i) => {
    const angle = i * angleStep;
    return `rotateY(${angle}deg) translateZ(${radius}px)`;
  });
};
```
- **Tunables / gotchas:** Adjust carousel radius (`data-radius`) and camera FOV; watch for overflow on mobile viewports.
- **Best for:** High-end editorial showcases, immersive brand lookbooks, interactive portfolios.

### 3d-animation/8 — Creative 404 3D Scene
- **What you see:** An interactive 3D 404 error page rendered via React Three Fiber featuring 3D text typography and subtle camera/scene movement.
- **Tags:** 3d-text, r3f, nextjs, error-page, 404, threejs, react, interactive-scene.
- **Stack:** React Three Fiber, Three.js, Next.js, Tailwind CSS.
- **How it works:**
  - Uses R3F canvas wrapper holding `<Scene />` and `<Model />` components.
  - Renders 3D extruded/flat text ("404" and "The link is broken") via `@react-three/drei` Text components.
  - Structured within Next.js App Router layout with global CSS styling.
- **Key code:**
```jsx
export default function Model() {
    return (
        <group>
            <Text position={[0, 0, -.1]} fontSize={0.4}>
            404
            </Text>
        </group>
    )
}
```
- **Tunables / gotchas:** Font asset loading paths must be correctly configured; adjust text size and lighting intensity.
- **Best for:** Creative error pages, branded SaaS splash screens, immersive web apps.

### 3d-animation/9 — Dithering Shader Demo
- **What you see:** A 3D jousting helmet rendered with a retro 4x4 pixelated dithering and halftoning shader effect, with interactive UI controls.
- **Tags:** dithering-shader, post-processing, glsl, r3f, pixelation, retro, 3d-model, halftoning.
- **Stack:** Three.js, React Three Fiber, postprocessing, React.
- **How it works:**
  - Custom `DitheringEffect` and `DitheringShader` apply a 4x4 pixel dither matrix based on pixel luminance.
  - Uniforms manage time, resolution, gridSize, luminanceMethod, invertColor, and pixelSizeRatio.
  - Environment lighting and post-processing pipeline render the 3D helmet model.
- **Key code:**
```ts
const uniforms = new Map<string, THREE.Uniform<number | THREE.Vector2>>([
  ["time", new THREE.Uniform(time)],
  ["resolution", new THREE.Uniform(resolution)],
  ["gridSize", new THREE.Uniform(gridSize)],
  ["ditheringEnabled", new THREE.Uniform(1)]
]);
```
- **Tunables / gotchas:** Grid size ratio controls retro aesthetic density; high resolutions may impact mobile GPU performance.
- **Best for:** Retro-styled web experiences, artistic portfolio headers, stylized 3D product viewports.

### 3d-animation/10 — Interactive Styling Canvas
- **What you see:** An interactive fashion styling canvas where hovering over clothing thumbnail items updates a central display image and info tooltip.
- **Tags:** interactive-canvas, image-swap, mouse-tracking, product-preview, hover-effect, vanilla-js, styling-tool.
- **Stack:** Vanilla JavaScript, HTML5, CSS3.
- **How it works:**
  - DOM queries select `.shirt` elements, `#centerImage`, and `#info-tooltip`.
  - Image preloading utility (`preloadImages`) prevents flickering during rapid user interactions.
  - Event listeners track mouse and touch events to swap clothing models and display tooltips.
- **Key code:**
```js
function preloadImages(imageArray, callback) {
  let loadedCount = 0;
  const totalImages = imageArray.length;
  imageArray.forEach((path) => {
    const img = new Image();
    img.onload = () => { if (++loadedCount === totalImages) callback(); };
  });
}
```
- **Tunables / gotchas:** Ensure all image paths exist to avoid broken preloading callbacks; tune transition speeds in CSS.
- **Best for:** E-commerce product customizers, apparel configurators, interactive visual menus.

### 3d-animation/11 — Threepipe App
- **What you see:** A 3D tabletop setup with a MacBook Pro and iPhone 15 Pro Max rendering realistic lighting and reflections, responding to mouse hover by tilting or clicking to open/float with smooth camera transitions and tweakpane UI controls.
- **Tags:** threepipe, 3d-viewer, gltf-model, camera-transition, transform-animation, interactive-3d, raycasting, tweakpane-ui, physical-material
- **Stack:** threepipe, @threepipe/plugin-tweakpane, vite, typescript
- **How it works:**
  - Initializes a `ThreeViewer` with MSAA, render scaling, and plugins (`LoadingScreen`, `Picking`, `Popmotion`, `CameraView`, `TransformAnimation`, `TransformControls`, `TweakpaneUi`).
  - Loads a GLTF tabletop model containing macbook and iphone objects, setting up hierarchical transforms and screen material emissive maps.
  - Implements picking/hover raycasting (`PickingPlugin`) to detect hovered or clicked devices and trigger state changes.
  - Coordinates multi-property animations using `transformAnim.animateTransform()` and `cameraView.animateToView()` with responsive view keys (handling mobile vs desktop).
  - Listens to dropped image assets (`loadAsset`) to dynamically replace screen emissive textures with custom user drops.
- **Key code:**
```ts
  async function updateState() {
    if (state.animating) return
    const next = nextState
    if (next.focused === state.focused && next.hover === state.hover) return
    state.animating = true
    const isOpen = state.focused
    Object.assign(state, next)
    if (state.focused) {
      await Promise.all([
        transformAnim.animateTransform(macbookScreen, state.focused === 'macbook' ? 'open' : 'closed', 500)?.promise,
        transformAnim.animateTransform(iphone, state.focused === 'iphone' ? 'floating' : 'facedown', 500)?.promise,
        cameraView.animateToView(viewName(state.focused === 'macbook' ? 'macbook' : 'iphone'), 500),
      ])
    }
  }
```
- **Tunables / gotchas:** Animation duration (e.g. 500ms vs 250ms), camera field-of-view per device view, lighting environments, dropzone allowed extensions.
- **Best for:** Product showcase landing pages, interactive 3D e-commerce configurators, hardware previews.

### 3d-animation/12 — React Three Fiber Interactive Grid Scenes
- **What you see:** Multiple interactive 3D scenes built with React Three Fiber, featuring animated displacement grid planes with mouse interaction, lighting, and custom shaders.
- **Tags:** react-three-fiber, drei, threejs, custom-shaders, vertex-displacement, grid-animation, interactive-canvas, react
- **Stack:** react, react-dom, @react-three/fiber, @react-three/drei, three, next
- **How it works:**
  - Sets up a Next.js application with R3F `<Canvas>` wrapper components (`CodropScene`, `FiberScene`, `RubensScene`).
  - Uses `useFrame` hook to update time uniforms (`uTime`) in custom vertex and fragment shaders for grid distortion and scrolling effects.
  - Tracks mouse coordinates via canvas pointer events, lerping target uniform centers (`uCenter`) smoothly in the render loop.
  - Displaces grid geometry vertices along the z-axis based on edge proximity and center distance masks in the vertex shader.
  - Manages scene lighting, environment maps (`<Environment>`), and GLTF model loading (`useGLTF`) across modular scene components.
- **Key code:**
```tsx
  useFrame((state) => {
    const mesh = meshRef.current;
    if (!mesh) return;
    const material = mesh.material as ShaderMaterial;

    material.uniforms.uTime.value = state.clock.getElapsedTime();
    (material.uniforms.uCenter.value as Vector2).lerp(targetCenterUv.current, 0.08);
  });
```
- **Tunables / gotchas:** Grid scale (`uGridScale: 28.0`), line width, edge/center amplitudes, lerp factor (`0.08`), geometry subdivision density (`512x512`).
- **Best for:** Immersive web hero backgrounds, interactive portfolio showcases, creative agency websites.

### 3d-animation/13 — 3d-earth-scroll-main
- **What you see:** A rotating 3D Earth model rendered via React Three Fiber, synchronized with page scroll, paired with project titles that reveal via clip-path on hover.
- **Tags:** threejs, r3f, earth, scroll-animation, clip-path, hover-effect, webgl, interactive
- **Stack:** React, React Three Fiber, Framer Motion, Three.js, Lenis
- **How it works:** R3F Canvas renders sphere geometry with color, normal, and AO maps; Framer Motion `useScroll()` drives rotation via scroll progress.
- **Key code:**
```jsx
export default function earth() {
    const scene = useRef(null);
    const { scrollYProgress } = useScroll({ target: scene, offset: ['start end', 'end start'] });
    const [color, normal, aoMap] = useLoader(TextureLoader, ['/assets/color.jpg', '/assets/normal.png', '/assets/occlusion.jpg']);
    return (
        <Canvas ref={scene}>
            <ambientLight intensity={0.1} />
            <motion.mesh scale={2.5} rotation-y={scrollYProgress}>
                <sphereGeometry args={[1, 64, 64]}/>
                <meshStandardMaterial map={color} normalMap={normal} aoMap={aoMap}/>
            </motion.mesh>
        </Canvas>
    )
}
```
- **Tunables / gotchas:** High polygon sphere resolution (64x64) impacts mobile performance; ensure texture asset paths are valid.
- **Best for:** Interactive agency portfolios, hero sections, immersive storytelling.

### 3d-animation/14 — repetition-image-animation
- **What you see:** An image element that expands into multiple stacked clones on hover, transforming into 3D rotations and shape clips when dragged vertically.
- **Tags:** image-hover, stack-effect, 3d-rotation, drag-interaction, clip-path, gsap, interactive, debug-panel
- **Stack:** GSAP, HTML5, CSS3, JavaScript
- **How it works:** Clones images into DOM layers with staggered scale; mousemove calculates parallax; vertical drag triggers 3D rotation and scale transforms with SVG outlines.
- **Key code:**
```js
updateDragRotation() {
  const progress = Math.min(Math.abs(this.smoothDragDistance) / 100, 1);
  this.DOM.innerElems.forEach((elem, index) => {
    if (index === 0) return;
    gsap.set(elem, {
      x: (this.mouseX - this.centerX) * index * 0.3,
      y: (this.mouseY - this.centerY) * index * 0.3,
      z: index * 15,
      rotationZ: (this.smoothDragDistance / 2) * progress * (index * 0.3),
      transformPerspective: 1000
    });
  });
}
```
- **Tunables / gotchas:** Adjust `dragLerpFactor` for sensitivity; disable pointer events on decorative SVG outlines.
- **Best for:** Creative portfolios, product showcase cards, interactive image galleries.

### 3d-animation/15 — Awesome Mirror Effect | Codrops
- **What you see:** A 3D scene with multiple reflective mirror blocks reflecting a rotating text title and background environment mapped via cube camera and thin-film fresnel shaders.
- **Tags:** mirror-effect, fresnel, cube-camera, reflection, threejs, r3f, shaders, PBR
- **Stack:** React, React Three Fiber, Three.js
- **How it works:** `useRenderTarget` creates a dynamic `cubeCamera` for reflections; `ThinFilmFresnelMap` simulates iridescence; 3D text copies arrange along icosahedron vertices.
- **Key code:**
```js
function Mirror({ sideMaterial, reflectionMaterial, args, layers, ...props }) {
  const ref = useLayers(layers)
  useFrame(() => {
    if (ref.current) {
      ref.current.rotation.y += 0.001
      ref.current.rotation.z += 0.01
    }
  })
  return <Box ref={ref} args={args} material={[sideMaterial, sideMaterial, sideMaterial, sideMaterial, reflectionMaterial, reflectionMaterial]} />
}
```
- **Tunables / gotchas:** Cube camera re-rendering is heavy; throttle or optimize update frequency for performance.
- **Best for:** Luxury product showrooms, high-end brand landing pages.

### 3d-animation/16 — living-words
- **What you see:** Multiple horizontal rows of scrolling poem text with highlighted words that animate across the screen in opposing directions using pure CSS keyframes.
- **Tags:** text-marquee, infinite-scroll, typography, css-animation, poem, layout
- **Stack:** HTML5, CSS3, JavaScript
- **How it works:** JavaScript injects poetry text into `.text` divs; CSS animations apply massive negative `margin-left` shifts for infinite loops; viewport scaling adjusts font sizes.
- **Key code** (verbatim, `3d-animation/16/src/script.js`):
```js
// Call the function when the DOM is fully loaded
document.addEventListener("DOMContentLoaded", insertPoemIntoDivs);

const contentDiv = document.querySelector(".content");
function adjustContentSize() {
	const viewportWidth = window.innerWidth;
	const baseWidth = 1000;
	const scaleFactor =
		viewportWidth < baseWidth ? (viewportWidth / baseWidth) * 0.8 : 1;
	contentDiv.style.transform = `scale(${scaleFactor})`;
}
window.addEventListener("load", adjustContentSize);
window.addEventListener("resize", adjustContentSize);
```
- **Tunables / gotchas:** Massive `margin-left` values can cause rendering glitches on older mobile browsers.
- **Best for:** Editorial websites, typography showcases, kinetic headers.

### 3d-animation/17 — Three JS 3D Scroll Experience
- **What you see:** A 3D chair model floats and rotates in response to page scroll driven by Lenis and GSAP ScrollTrigger, followed by animated typography reveals.
- **Tags:** threejs, gltf-loader, scroll-driven, lenis, gsap, scroll-trigger, 3d-model, interactive
- **Stack:** GSAP, ScrollTrigger, SplitType, Lenis, Three.js
- **How it works:** Lenis smooth scroll synchronizes with `ScrollTrigger.update`; `GLTFLoader` loads model assets; rAF loop updates rotation based on normalized scroll progress.
- **Key code:**
```js
const lenis = new Lenis();
lenis.on("scroll", ScrollTrigger.update);
gsap.ticker.add((time) => { lenis.raf(time * 1000); });

const loader = new THREE.GLTFLoader();
loader.load("./assets/chair.glb", function (gltf) {
  model = gltf.scene;
  scene.add(model);
  animate();
});
```
- **Tunables / gotchas:** Dynamic model scaling and bounding box centering are mandatory to prevent layout overflow.
- **Best for:** E-commerce product configurators, interactive storytelling, 3D product launches.

### 3d-animation/18 — cosmos
- **What you see:** Multiple concentric circular tracks of image cards rotated at offset angles, falling and disappearing in an infinite loop.
- **Tags:** circular-layout, image-grid, css-animation, infinite-loop, radial-layout, gallery
- **Stack:** HTML5, CSS3, JavaScript
- **How it works:** JavaScript queries `.cosmos` tracks, applying calculated rotational angles (`rotate(angle) translate(55vh)`); CSS keyframes handle fall and disappearance animations.
- **Key code** (verbatim, `3d-animation/18/styles.css`):
```css
@keyframes fall-and-disapper {
  0% {
    opacity: 0;
    top: 0;
    left: 0;
    transform: scale(1);
  }

  25% {
    opacity: 1;
    transform: scale(1);
  }

  50% {
    top: -200px;
    transform: scale(1);
  }
  100% {
    top: -150px;
    left: -300px;
    transform: scale(0);
  }
}
```
- **Tunables / gotchas:** `translate(55vh)` radius must be adjusted for responsiveness across mobile and desktop viewports.
- **Best for:** Photo galleries, immersive landing pages, creative portfolios.

### 3d-animation/19 — Three JS 3D Scroll Experience
- **What you see:** A 3D model floats and rotates in space, then gets scanned and scales down as the user scrolls past a sticky container.
- **Tags:** threejs, gsap, scrolltrigger, lenis, model-viewer, scroll-animation, sticky-pin, webgl, interactive-3d
- **Stack:** Three.js, GSAP, ScrollTrigger, Lenis
- **How it works:** Lenis smooth scroll drives ScrollTrigger; GLTFLoader loads model; sticky `.scanner` triggers rotation and scale-down.
- **Key code:**
```js
const lenis = new Lenis();
lenis.on("scroll", ScrollTrigger.update);
gsap.ticker.add((time) => lenis.raf(time * 1000));
ScrollTrigger.create({
  trigger: ".scanner", pin: true,
  start: "top top", end: `${stickyHeight}px`,
  onEnter: () => gsap.to(model.rotation, { y: "+=6.28", duration: 1 })
});
```
- **Tunables / gotchas:** Adjust `floatAmplitude`, `floatSpeed`, and tone mapping exposure.
- **Best for:** Product showcase landing pages, interactive 3D hero sections.

### 3d-animation/20 — 3D Video Gallery Using ThreeJS
- **What you see:** A curved grid of video planes follows mouse movement with parallax depth and 3D perspective tilt.
- **Tags:** threejs, video-texture, grid-gallery, mouse-parallax, 3d-grid, curvature, webgl, interactive
- **Stack:** Three.js
- **How it works:** PlaneGeometry grid with VideoTexture; parabolic Z-curvature calculated via `x*x / (depth*curvature)`; mousemove updates parallax and header CSS 3D transform.
- **Key code:**
```js
function calculatePosition(row, col) {
  let x = (col - params.columns / 2) * params.spacing;
  let y = (row - params.rows / 2) * params.spacing;
  let z = (x * x) / (params.depth * params.curvature);
  return { x, y, z, ...calculateRotations(x, y) };
}
```
- **Tunables / gotchas:** Tune `params.curvature`, `params.spacing`, and `params.depth`.
- **Best for:** Immersive video galleries, portfolio archives, media showcases.

### 3d-animation/21 — SofiHealth Product Scroll Animation
- **What you see:** A 3D product model spins and scales with circular clip-path reveals and staggered tooltip animations on scroll.
- **Tags:** threejs, gsap, scrolltrigger, lenis, splittext, product-scroll, clip-path, pin, 3d-model
- **Stack:** Three.js, GSAP, ScrollTrigger, SplitText, Lenis
- **How it works:** Pins `.product-overview` for 10x window height with scrubbed timeline; updates circular mask `clip-path`, header `xPercent`, and model Y rotation on progress.
- **Key code:**
```js
ScrollTrigger.create({
  trigger: ".product-overview", pin: true, scrub: 1,
  start: "top top", end: `+=${window.innerHeight * 10}px`,
  onUpdate: ({ progress }) => {
    model.rotateOnAxis(new THREE.Vector3(0, 1, 0), progress * Math.PI * 12);
  }
});
```
- **Tunables / gotchas:** Requires large scroll track height; check GLTF load timing.
- **Best for:** E-commerce product storytelling, immersive scroll-driven feature walk-throughs.

### 3d-animation/22 — Eduardbodak Animated Cards
- **What you see:** Cards scatter and fold with 3D rotations and scaling on scroll within pinned service sections.
- **Tags:** gsap, scrolltrigger, lenis, card-animation, pinned-scroll, 3d-transform, smoothscroll, interactive
- **Stack:** GSAP, ScrollTrigger, Lenis
- **How it works:** Lenis smooth scroll; `smoothStep` interpolation helper; pins `.services` for 4 viewport heights; interpolates card position, scale, and 3D flip rotation (`rotationY`).
- **Key code:**
```js
ScrollTrigger.create({
  trigger: ".services", pin: ".services", scrub: 1,
  start: "top top", end: `+=${window.innerHeight * 4}px`,
  onUpdate: (self) => {
    gsap.set(".services-header", { y: gsap.utils.interpolate("400%", "0%", smoothStep(self.progress)) });
  }
});
```
- **Tunables / gotchas:** Ensure container heights match pinned scroll distance.
- **Best for:** Feature service sections, interactive card grids, agency portfolios.
