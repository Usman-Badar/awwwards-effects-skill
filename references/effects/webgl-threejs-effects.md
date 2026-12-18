# Webgl : ThreeJS Effects — per-effect notes (19 effects)

Auto-extracted facts from the real source (stack, timing, triggers, snippet). Visual: `assets/visuals/<id>.jpg` (2x2 contact sheet of the demo video, time order). Full code: `assets/source/<id>/`.

### webgl-threejs-effects/1 — Clair Obscur: Expedition 33 WebGPU Gommage Effect
- **Folder:** `WebGPU-clair-obscur-gommage-codrops-master` · **LOC:** 1076 · **Visual:** `assets/visuals/webgl-threejs-effects/1.jpg`
- **Stack:** GSAP, Three.js, Vite, Tweakpane/dat.gui, WebGPU
- **Techniques:** Particles/Points, rAF loop, clip-path, Marquee/infinite, Noise (simplex/perlin), Custom cursor, Text/Font MSDF, Model loading
- **Entry files:** `src/petalParticles.js` (204L), `src/gommageOrchestrator.js` (181L), `src/dustParticles.js` (132L), `css/base.css` (210L), `src/msdfText.js` (97L), `src/experience.js` (92L)
- **Timing:** durations ['6']; eases ['linear']
- **Events:** click, resize
- **CSS keyframes:** loaderAnim
- **Selectors:** `gommage-button`, `#canvas-container`
- **Core snippet** (`src/petalParticles.js` L46):
```js
    // Combined 4 attributes into one to not go above the 9 attribute limit for webgpu
    this.#birthLifeSeedScale = new Float32Array(this.#MAX_PETAL * 4);
    this.#currentPetalIndex = 0;

    petalGeo.setAttribute('aSpawnPos', new THREE.InstancedBufferAttribute(this.#spawnPos, 3));
    petalGeo.setAttribute('aBirthLifeSeedScale', new THREE.InstancedBufferAttribute(this.#birthLifeSeedScale, 4));
    const material = this.createPetalMaterial(perlinTexture);
    this.#petalMesh = new THREE.InstancedMesh(petalGeo, material, this.#MAX_PETAL);
    return this.#petalMesh;
  }

  debugSpawnPetal() {
    for (let i = 0; i < 10; i++) {
      this.spawnPetal(new THREE.Vector3((Math.random() * 2 - 1) * 0.5, (Math.random() * 2 - 1) * 0.5, 0));
```

### webgl-threejs-effects/2 — Interactive Hover Effects with Three.js | Demo 1
- **Folder:** `webgl-mouseover-effects-master` · **LOC:** 1152 · **Visual:** `assets/visuals/webgl-threejs-effects/2.jpg`
- **Stack:** Three.js, OrbitControls, postprocessing, Tweakpane/dat.gui, imagesLoaded
- **Techniques:** GLSL shaders, Lerp/smoothing, rAF loop, Mouse tracking, Touch/drag, Scroll-driven, Marquee/infinite, Custom cursor, Image distortion/displacement
- **Entry files:** `js/app.js` (298L), `js/scene.js` (255L), `step2.html` (77L), `step3.html` (73L), `js/step1.js` (97L), `css/base.css` (182L)
- **Shader uniforms:** time, resolution, progress, texture1, tDiffuse, uMouse, uVelo, uType
- **Events:** resize, mousemove, scroll
- **CSS keyframes:** loaderAnim
- **Selectors:** `main`, `div[data-scroll]`, `img`, `container`, `texture`
- **Core snippet** (`js/step1.js` L21):
```js
    dummyimg.src = img.src;

    function init() {
      console.log(texture);
      camera = new THREE.PerspectiveCamera( 70, window.innerWidth / window.innerHeight, 0.01, 10 );
      camera.position.z = 0.5;

      scene = new THREE.Scene();

      geometry = new THREE.PlaneGeometry( 0.45, 0.3);
      material = new THREE.MeshBasicMaterial({
        map: texture
      });
      mesh = new THREE.Mesh( geometry, material );
```

### webgl-threejs-effects/3 — Gooey Hover Effects on Images with Three.js
- **Folder:** `gooey-hover-codrops-master` · **LOC:** 7095 · **Visual:** `assets/visuals/webgl-threejs-effects/3.jpg`
- **Stack:** GSAP, SplitText, Draggable, DrawSVG, MorphSVG, CustomEase, Three.js, D3
- **Techniques:** GLSL shaders, rAF loop, Mouse tracking, Touch/drag, SVG path draw, Text splitting, Marquee/infinite, Stagger, Easing curves, Noise (simplex/perlin), Custom cursor
- **Entry files:** `src/js/vendors/gsap/GSDevTools.js` (1221L), `src/js/vendors/gsap/MorphSVGPlugin.js` (999L), `src/js/vendors/gsap/ThrowPropsPlugin.js` (722L), `src/js/vendors/gsap/SplitText.js` (561L), `index.html` (135L), `src/js/vendors/gsap/CustomEase.js` (378L)
- **Shader uniforms:** u_map, u_hovermap, u_alpha, u_time, u_progressHover, u_progressClick, u_res, u_mouse
- **Events:** tick, resize, click, tile, mousemove, mouseenter
- **CSS keyframes:** loaderAnim, rotate
- **Selectors:** `.scrollarea`, `.detail-view__title`, `.play-1`, `.play-2`, `.loop-path`, `a`
- **Core snippet** (`src/js/Tile.js` L156):
```js
            u_hoverratio: { value: getRatio(this.sizes, hoverTexture.image) },
            u_shape: { value: this.images[2] },
            u_mouse: { value: this.mouse },
            u_progressHover: { value: 0 },
            u_progressClick: { value: 0 },
            u_time: { value: this.clock.getElapsedTime() },
            u_res: { value: new THREE.Vector2(window.innerWidth, window.innerHeight) },
        }

        this.geometry = new THREE.PlaneBufferGeometry(1, 1, 1, 1)

        this.material = new THREE.ShaderMaterial({
            uniforms: this.uniforms,
            vertexShader: this.vertexShader,
```

### webgl-threejs-effects/4 — Sticky Image Effect
- **Folder:** `StickyImageEffect-master` · **LOC:** 1721 · **Visual:** `assets/visuals/webgl-threejs-effects/4.jpg`
- **Stack:** Three.js, Next.js, Popmotion
- **Techniques:** GLSL shaders, Lerp/smoothing, rAF loop, Mouse tracking, Touch/drag, Blend modes, Marquee/infinite, Easing curves, Custom cursor
- **Entry files:** `js/GLManager.js` (286L), `js/Showcase.js` (339L), `css/base.css` (410L), `js/shaders.js` (130L), `js/Grab.js` (102L), `js/Slides.js` (78L)
- **Timing:** durations -; eases ['cubic-bezier(0.2, 1, 0.3, 1)']
- **Shader uniforms:** u_resolution, u_texture, u_texture2, u_textureFactor, u_texture2Factor, u_textureProgress, u_rgbPosition, u_rgbVelocity
- **Events:** mousemove, resize
- **CSS keyframes:** loaderAnim
- **Selectors:** `.cursor__inner--dot`, `.cursor__inner--circle`, `app`, `.cursor`
- **Core snippet** (`js/Cursor.js` L31):
```js
        requestAnimationFrame(() => this.render());
    }
    initEvents() {
        window.addEventListener('mousemove', ev => this.mousePos = getMousePos(ev));
    }
    render() {
        this.lastMousePos.dot.x = lerp(this.lastMousePos.dot.x, this.mousePos.x - this.bounds.dot.width/2, 1);
        this.lastMousePos.dot.y = lerp(this.lastMousePos.dot.y, this.mousePos.y - this.bounds.dot.height/2, 1);
        this.lastMousePos.circle.x = lerp(this.lastMousePos.circle.x, this.mousePos.x - this.bounds.circle.width/2, 0.15);
        this.lastMousePos.circle.y = lerp(this.lastMousePos.circle.y, this.mousePos.y - this.bounds.circle.height/2, 0.15);
        this.lastScale = lerp(this.lastScale, this.scale, 0.15);
        this.DOM.dot.style.transform = `translateX(${(this.lastMousePos.dot.x)}px) translateY(${this.lastMousePos.dot.y}px)`;
        this.DOM.circle.style.transform = `translateX(${(this.lastMousePos.circle.x)}px) translateY(${this.lastMousePos.circle.y}px) scale(${this.lastScale})`;
        requestAnimationFrame(() => this.render());
```

### webgl-threejs-effects/5 — grid starter
- **Folder:** `tutorial-grid-main` · **LOC:** 1271 · **Visual:** `assets/visuals/webgl-threejs-effects/5.jpg`
- **Stack:** Three.js
- **Techniques:** GLSL shaders, Lerp/smoothing, rAF loop, Mouse tracking, Touch/drag
- **Entry files:** `final/scripts/components/Card.js` (163L), `final/scripts/MainThree.js` (114L), `starter/scripts/MainThree.js` (117L), `starter/style.css` (152L), `final/style.css` (152L), `final/scripts/components/Grid.js` (63L)
- **Shader uniforms:** uTexture, uDistance
- **Events:** resize, mousemove, touchmove
- **Core snippet** (`final/scripts/components/Card.js` L146):
```js
    let distanceY = Grid.MousePosition.y - this.position.y;
    distanceY /= aspect;

    let distance = Math.pow(distanceX, 2) + Math.pow(distanceY, 2);
    distance *= aspect > 1 ? 12 : 3;

    this.#_targetScale.lerpVectors(
      Card.#_DefaultScale,
      Card.#_MaxScale,
      Math.max(1 - distance, 0)
    );

    this.mesh.scale.lerp(this.#_targetScale, 1 - Math.pow(0.0002, dt));
    
```

### webgl-threejs-effects/6 — Image Reveal Effect with R3F & GLSL | Demo
- **Folder:** `r3f-image-reveal-effect-main` · **LOC:** 463 · **Visual:** `assets/visuals/webgl-threejs-effects/6.jpg`
- **Stack:** Three.js, R3F, Framer Motion/Motion, React, Vite, Tailwind
- **Techniques:** GLSL shaders, Easing curves, Noise (simplex/perlin)
- **Entry files:** `src/shaders/includes/perlin3dNoise.glsl` (76L), `src/components/RevealImage.jsx` (81L), `src/App.jsx` (71L), `src/components/CodropsOverlay.jsx` (69L), `eslint.config.js` (39L), `src/shaders/imageReveal/fragment.glsl` (39L)
- **Timing:** durations ['1.5']; eases ['easeInOut']
- **Shader uniforms:** uProgress, uTexture, uTime, uRes, uImageRes
- **Selectors:** `root`
- **Core snippet** (`src/components/RevealImage.jsx` L11):
```js
    uTexture: new THREE.Texture(),
    uTime: 0,
    uProgress: 0,
    uImageRes: new THREE.Vector2(1.0, 1.0),
    uRes: new THREE.Vector2(1.0, 1.0),
  },
  imageRevealVertexShader,
  imageRevealFragmentShader,
  (self) => {
    self.transparent = true;
  }
);

extend({ ImageRevealMaterial });
```

### webgl-threejs-effects/7 — vfx-js-text-shadow-effect
- **Folder:** `vfx-js-text-shadow-effect` · **LOC:** 85 · **Visual:** `assets/visuals/webgl-threejs-effects/7.jpg`
- **Stack:** vanilla HTML/CSS/JS
- **Techniques:** GLSL shaders
- **Entry files:** `src/script.js` (72L), `src/style.css` (12L), `src/index.html` (1L)
- **Shader uniforms:** resolution, offset, mouse, time, src
- **Selectors:** `h1`
- **Core snippet** (`src/script.js` L16):
```js
float hash(vec2 p) {
  return fract(sin(dot(p, vec2(489., 589.))) * 492.) * 2. - 1.;
}
float hash(vec3 p) {
  return fract(sin(dot(p, vec3(489., 589., 58.))) * 492.) * 2. - 1.;
}
vec2 hash2(vec3 p) {
  return vec2(hash(p), hash(p + 1.));
}
vec4 readTex(vec2 uv) {
  if (uv.x < 0. || uv.x > 1. || uv.y < 0. || uv.y > 1.) { return vec4(0); }
  return texture2D(src, uv);
}
vec3 spectrum(float x) {
```

### webgl-threejs-effects/8 — Pixel Distortion with Three.js | Demo 3
- **Folder:** `DistortedPixels-master` · **LOC:** 764 · **Visual:** `assets/visuals/webgl-threejs-effects/8.jpg`
- **Stack:** Three.js, Tweakpane/dat.gui
- **Techniques:** GLSL shaders, rAF loop, Mouse tracking, Marquee/infinite, Image distortion/displacement
- **Entry files:** `js/app.js` (264L), `css/base.css` (265L), `index2.html` (50L), `index3.html` (49L), `index.html` (49L), `index4.html` (46L)
- **Shader uniforms:** time, progress, uDataTexture, uTexture, resolution, texture1, pixels
- **Events:** mousemove, resize
- **CSS keyframes:** loaderAnim
- **Selectors:** `img`, `canvasContainer`
- **Core snippet** (`js/app.js` L181):
```js
    texture.needsUpdate = true;
    this.material = new THREE.ShaderMaterial({
      extensions: {
        derivatives: "#extension GL_OES_standard_derivatives : enable"
      },
      side: THREE.DoubleSide,
      uniforms: {
        time: {
          value: 0
        },
        resolution: {
          value: new THREE.Vector4()
        },
        uTexture: {
```

### webgl-threejs-effects/9 — Interactive Particles | Codrops
- **Folder:** `interactive-particles-master` · **LOC:** 1250 · **Visual:** `assets/visuals/webgl-threejs-effects/9.jpg`
- **Stack:** GSAP, Three.js, Canvas2D
- **Techniques:** GLSL shaders, Lerp/smoothing, rAF loop, Mouse tracking, Touch/drag, Easing curves, Raycasting, Canvas drawing, Noise (simplex/perlin), Custom cursor, Image distortion/displacement
- **Entry files:** `src/scripts/webgl/particles/Particles.js` (225L), `src/scripts/webgl/controls/InteractiveControls.js` (164L), `static/css/base.css` (123L), `src/scripts/gui/GUIView.js` (110L), `src/scripts/webgl/WebGLView.js` (103L), `src/scripts/webgl/particles/TouchTexture.js` (90L)
- **Shader uniforms:** uTexture, modelViewMatrix, projectionMatrix, uTime, uRandom, uDepth, uSize, uTextureSize
- **Events:** touchstart, touchmove, touchend, mousedown, mousemove, mouseup
- **Selectors:** `.container`
- **Core snippet** (`src/scripts/webgl/controls/InteractiveControls.js` L11):
```js
	constructor(camera, el) {
		super();

		this.camera = camera;
		this.el = el || window;

		this.plane = new THREE.Plane();
		this.raycaster = new THREE.Raycaster();

		this.mouse = new THREE.Vector2();
		this.offset = new THREE.Vector3();
		this.intersection = new THREE.Vector3();
		
		this.objects = [];
```

### webgl-threejs-effects/10 — Codrops SDF Lens Blur
- **Folder:** `sdf-lensblur-master` · **LOC:** 519 · **Visual:** `assets/visuals/webgl-threejs-effects/10.jpg`
- **Stack:** Three.js, Vite
- **Techniques:** GLSL shaders, rAF loop, Mouse tracking, Touch/drag, Marquee/infinite, Custom cursor
- **Entry files:** `css/base.css` (224L), `shaders/fragment.glsl` (117L), `main.js` (103L), `index.html` (38L), `vite.config.js` (23L), `.eslintrc.cjs` (11L)
- **Shader uniforms:** u_mouse, u_resolution, u_pixelRatio
- **Events:** mousemove, pointermove, touchmove, resize
- **CSS keyframes:** loaderAnim
- **Core snippet** (`main.js` L11):
```js

// Scene setup
const scene = new THREE.Scene();
const vMouse = new THREE.Vector2();
const vMouseDamp = new THREE.Vector2();
const vResolution = new THREE.Vector2();

// Viewport setup (updated on resize)
let w, h = 1;

// Orthographic camera setup
const aspect = w / h;
const camera = new THREE.OrthographicCamera(-aspect, aspect, 1, -1, 0.1, 1000);

```

### webgl-threejs-effects/11 — Creative WebGL Blobs | Demo 3
- **Folder:** `WebGLBlobs-main` · **LOC:** 910 · **Visual:** `assets/visuals/webgl-threejs-effects/11.jpg`
- **Stack:** GSAP, Three.js, OrbitControls, Tweakpane/dat.gui
- **Techniques:** GLSL shaders, rAF loop, Mouse tracking, clip-path, Perspective 3D (CSS), Marquee/infinite, Timeline sequencing, Stagger, Easing curves, Noise (simplex/perlin), Custom cursor, Image distortion/displacement
- **Entry files:** `css/base.css` (300L), `index.html` (42L), `index2.html` (42L), `index3.html` (42L), `scripts/gl/index.js` (98L), `scripts/index.js` (107L)
- **Timing:** durations ['2', '1.5', '1']; eases ['power3.inOut']
- **Shader uniforms:** uTime, uSpeed, uNoiseStrength, uNoiseDensity, uFreq, uAmp, uOffset, uHue
- **Events:** resize, mousemove
- **CSS keyframes:** loaderAnim, grain
- **Selectors:** `.content span`
- **Core snippet** (`scripts/gl/index.js` L16):
```js
      0.1,
      1000
    );
    this.camera.position.set(0, 0, 18);

    this.scene = new THREE.Scene();


    // this.controls = new OrbitControls(this.camera, this.renderer.domElement);

    this.clock = new THREE.Clock();

    this.mouse = new THREE.Vector2();
    this.mouseTarget = new THREE.Vector2();
```

### webgl-threejs-effects/12 — React App
- **Folder:** `the-substance-master` · **LOC:** 743 · **Visual:** `assets/visuals/webgl-threejs-effects/12.jpg`
- **README:** # Scroll, Refraction and Shader Effects in Three.js and React Discover how to use react-three-fiber and combine some common techniques to create a Three.js powered layout with shader effects. By Paul Henschel. [Article on Codrops](https://tympanus.net/codrops/?p=45441) [Demo](http://tympanus.net/Tut
- **Stack:** Three.js, R3F, React
- **Techniques:** GLSL shaders, Render-to-texture/FBO, Lerp/smoothing, Model loading
- **Entry files:** `src/index.js` (132L), `src/store.js` (72L), `src/diamonds/Diamonds.js` (73L), `src/components/CustomMaterial.js` (82L), `src/styles.css` (129L), `src/diamonds/RefractionMaterial.js` (41L)
- **Shader uniforms:** scale, shift, texture, hasTexture, color, opacity, envMap, backfaceMap
- **Selectors:** `root`
- **Core snippet** (`src/components/Plane.js` L1):
```js
import React, { forwardRef, useRef } from "react"
import { useFrame } from "react-three-fiber"
import lerp from "lerp"
import "./CustomMaterial"
import { useBlock } from "../blocks"
import state from "../store"

const Plane = forwardRef(({ color = "white", shift = 1, opacity = 1, args, map, ...props }, ref) => {
  const { viewportHeight, offsetFactor } = useBlock()
  const material = useRef()
  let last = state.top.current
  useFrame(() => {
    const { pages, top } = state
    material.current.scale = lerp(material.current.scale, offsetFactor - top.current / ((pages - 1) * viewportHeight), 0.1)
```

### webgl-threejs-effects/13 — Morphing Effect with Canvas2D
- **Folder:** `morphing-2d-demo-main` · **LOC:** 495 · **Visual:** `assets/visuals/webgl-threejs-effects/13.jpg`
- **Stack:** Vite, Canvas2D, imagesLoaded
- **Techniques:** rAF loop, Marquee/infinite, Canvas drawing, Custom cursor
- **Entry files:** `src/main.ts` (175L), `src/style.css` (238L), `index.html` (76L), `vite.config.ts` (5L), `global.d.ts` (1L)
- **Events:** click
- **CSS keyframes:** loaderAnim
- **Selectors:** `canvas`, `.switcher-progress`, `.switcher button`
- **Core snippet** (`src/style.css` L86):
```css
      height: 1px;
      margin: 0 0 0 -50px;
      background: var(--color-link);
      animation: loaderAnim 1.5s ease-in-out infinite alternate forwards;
    }
  }
}

@keyframes loaderAnim {
  0% {
    transform: scaleX(0);
    transform-origin: 0% 50%;
  }
  50% {
```

### webgl-threejs-effects/14 — Text Hover Effect Using Shaders
- **Folder:** `files` · **LOC:** 318 · **Visual:** `assets/visuals/webgl-threejs-effects/14.jpg`
- **Stack:** Three.js, Canvas2D
- **Techniques:** GLSL shaders, rAF loop, Mouse tracking, Canvas drawing
- **Entry files:** `script.js` (272L), `index.html` (17L), `styles.css` (29L)
- **Shader uniforms:** u_texture, u_mouse, u_prevMouse, u_grid, u_strength
- **Events:** mousemove, mouseenter, mouseleave, resize
- **Selectors:** `textContainer`
- **Core snippet** (`script.js` L141):
```js
	)
	camera.position.z = 1

	const uniforms = {
		u_mouse: { value: new THREE.Vector2(0.5, 0.5) },
		u_prevMouse: { value: new THREE.Vector2(0.5, 0.5) },
		u_texture: { value: texture },
		u_grid: { value: opt.grid },
		u_strength: { value: opt.strength },
	}

	planeMesh = new THREE.Mesh(
		new THREE.PlaneGeometry(2, 2),
		new THREE.ShaderMaterial({
```

### webgl-threejs-effects/15 — Home Page
- **Folder:** `dist` · **LOC:** 208 · **Visual:** `assets/visuals/webgl-threejs-effects/15.jpg`
- **Stack:** vanilla HTML/CSS/JS
- **Techniques:** Custom cursor
- **Entry files:** `css/dev/app.css` (172L), `index.html` (36L)
- **Core snippet** (`css/dev/app.css` L16):
```css
body {
	height: 100%;
}
body {
	line-height: 1;
	scrollbar-gutter: stable;
	-ms-text-size-adjust: 100%;
	-moz-text-size-adjust: 100%;
	-webkit-text-size-adjust: 100%;
	-webkit-font-smoothing: antialiased;
	-moz-osx-font-smoothing: grayscale;
}
input,
button,
```

### webgl-threejs-effects/16 — Home Page
- **Folder:** `dist` · **LOC:** 334 · **Visual:** `assets/visuals/webgl-threejs-effects/16.jpg`
- **Stack:** vanilla HTML/CSS/JS
- **Techniques:** GLSL shaders, Custom cursor
- **Entry files:** `files/bufferA.glsl` (88L), `css/dev/app.css` (143L), `files/imageShader.glsl` (40L), `files/bufferB.glsl` (36L), `index.html` (27L)
- **Shader uniforms:** iChannel0, iChannel1, iResolution, iMouse, iTime, iFrame, iChannel2
- **Core snippet** (`css/dev/app.css` L16):
```css
body {
	height: 100%;
}
body {
	line-height: 1;
	scrollbar-gutter: stable;
	-ms-text-size-adjust: 100%;
	-moz-text-size-adjust: 100%;
	-webkit-text-size-adjust: 100%;
	-webkit-font-smoothing: antialiased;
	-moz-osx-font-smoothing: grayscale;
}
input,
button,
```

### webgl-threejs-effects/17 — Component Demo
- **Folder:** `Ironhill-section-rebuild-main` · **LOC:** 422 · **Visual:** `assets/visuals/webgl-threejs-effects/17.jpg`
- **Stack:** GSAP, ScrollTrigger, SplitText, Lenis, Three.js
- **Techniques:** GLSL shaders, rAF loop, Scroll-driven, Text splitting, Noise (simplex/perlin)
- **Entry files:** `script.js` (210L), `style.css` (163L), `index.html` (48L), `README.md` (1L)
- **Timing:** durations ['0.1']; eases ['none']
- **ScrollTrigger:** `scrollTrigger: { trigger: '.hero', start: 'top top', end: 'bottom top', scrub: true, }` | `scrollTrigger: { trigger: '.hero', start: 'top top', end: 'bottom top', scrub: true, }`
- **Shader uniforms:** uProgress, uResolution, uColor, uSpread
- **Events:** resize
- **Selectors:** `.hero-canvas`, `.hero`, `.hero__content h2`
- **Core snippet** (`script.js` L1):
```js
import './index.scss'

import * as THREE from 'three'
import gsap from 'gsap'
import { ScrollTrigger } from 'gsap/ScrollTrigger'
import { SplitText } from 'gsap/SplitText'
import Lenis from 'lenis'

gsap.registerPlugin(ScrollTrigger, SplitText)

const vertexShader = `
  varying vec2 vUv;
  void main() {
    vUv = uv;
```

### webgl-threejs-effects/18 — Image Distortion
- **Folder:** `image-distortion-main` · **LOC:** 357 · **Visual:** `assets/visuals/webgl-threejs-effects/18.jpg`
- **Stack:** GSAP, ScrollTrigger, Lenis, Three.js
- **Techniques:** GLSL shaders, rAF loop, Scroll-driven, Sticky/pin, Easing curves, Image distortion/displacement
- **Entry files:** `src/main.js` (263L), `index.html` (34L), `src/style.css` (60L)
- **Timing:** durations ['.8']; eases ['power3.inOut']
- **ScrollTrigger:** `ScrollTrigger.create({ trigger: scrollWrapper, start: "top top", end: `+=${(textures.length - 1) * 100}`
- **Shader uniforms:** u_texture0, u_texture1, u_displacement, u_progress, u_strength, u_rgbShift, u_scale, u_resolution
- **Events:** resize
- **Selectors:** `gl-container`, `gl-scroller`
- **Core snippet** (`src/main.js` L181):
```js

  scene = new THREE.Scene();

  const geometry = new THREE.PlaneGeometry(width, height);

  const material = new THREE.ShaderMaterial({
    uniforms: {
      u_texture0: { value: null },
      u_texture1: { value: null },
      u_displacement: { value: null },
      u_progress: { value: 0 },
      u_resolution: { value: new THREE.Vector2(width, height) },
      u_textureResolution0: { value: new THREE.Vector2(1, 1) },
      u_textureResolution1: { value: new THREE.Vector2(1, 1) },
```

### webgl-threejs-effects/19 — Vite App
- **Folder:** `code` · **LOC:** 471 · **Visual:** `assets/visuals/webgl-threejs-effects/19.jpg`
- **Stack:** GSAP, Lenis, Three.js
- **Techniques:** GLSL shaders, rAF loop, Timeline sequencing, Noise (simplex/perlin)
- **Entry files:** `src/main.js` (393L), `src/style.css` (56L), `index.html` (22L)
- **Timing:** durations -; eases ['none']
- **Shader uniforms:** uTexture, uResolution, uImageResolution, uDissolve, uCenter, uTime, uGrayscale, uEdgeIntensity
- **Events:** resize
- **Selectors:** `.canvas1`, `.canvas2`, `.dynamic-text`
- **Core snippet** (`src/main.js` L261):
```js
const geometry = new THREE.PlaneGeometry(2, 2)
const textureLoader = new THREE.TextureLoader()

let material1, material2

textureLoader.load('/public/art-1.png', texture => {
	material1 = new THREE.ShaderMaterial({
		uniforms: {
			uTexture: { value: texture },
			uResolution: {
				value: new THREE.Vector2(window.innerWidth, window.innerHeight),
			},
			uImageResolution: {
				value: new THREE.Vector2(texture.image.width, texture.image.height),
```
