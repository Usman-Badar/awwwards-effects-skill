# 3D Animation — per-effect notes (22 effects)

Auto-extracted facts from the real source (stack, timing, triggers, snippet). Visual: `assets/visuals/<id>.jpg` (2x2 contact sheet of the demo video, time order). Full code: `assets/source/<id>/`.

### 3d-animation/1 — threejs-font-grid
- **Folder:** `threejs-font-grid` · **LOC:** 335 · **Visual:** `assets/visuals/3d-animation/1.jpg`
- **Stack:** Three.js
- **Techniques:** rAF loop, Mouse tracking, Raycasting, Text/Font MSDF
- **Entry files:** `src/script.js` (265L), `src/style.scss` (64L), `src/index.html` (6L)
- **Events:** resize, mousemove
- **Core snippet** (`src/script.js` L76):
```js
      new Char("ド"),
      new Char("楡"),
      new Char("楫")
    ];

    this.raycaster = new THREE.Raycaster();
  }

  createScene() {
    this.scene = new THREE.Scene();

    this.renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
    this.renderer.setSize(window.innerWidth, window.innerHeight);
    this.renderer.setPixelRatio(window.devicePixelRatio);
```

### 3d-animation/2 — Three HTML Canvas
- **Folder:** `three-html-to-canvas-main` · **LOC:** 957 · **Visual:** `assets/visuals/3d-animation/2.jpg`
- **Stack:** Lenis, Three.js, p5.js, Vite, Tailwind, Canvas2D
- **Techniques:** GLSL shaders, Lerp/smoothing, rAF loop, Marquee/infinite, Physics engine, Canvas drawing, Model loading
- **Entry files:** `index.html` (143L), `src/scenes/Scene.js` (197L), `src/utils/ProjectedMaterial.js` (101L), `src/utils/HtmlToCanvas.js` (100L), `src/utils/collectDocumentCss.js` (93L), `src/core/WebGLContext.js` (78L)
- **Shader uniforms:** projectorViewMatrix, projectorProjectionMatrix, projectorPosition, projectedTexture, uLitness
- **Events:** resize, DOMContentLoaded
- **Selectors:** `page`, `#app`
- **Core snippet** (`src/scenes/Scene.js` L41):
```js
		this.scene = new THREE.Scene();
		this.scene.background = new THREE.Color(0xffffff);
	}

	#setupCamera() {
		this.#calculateAspectRatio();
		this.camera = new THREE.PerspectiveCamera(
			CAMERA_FOV,
			this.aspectRatio,
			1,
			100,
		);
		this.camera.position.copy(REST_POSITION);
		this.camera.lookAt(LOOK_TARGET);
```

### 3d-animation/3 — Cinematic Scroll Animations
- **Folder:** `cinematic-scroll-animations-main` · **LOC:** 1885 · **Visual:** `assets/visuals/3d-animation/3.jpg`
- **Stack:** GSAP, ScrollTrigger, SplitText, CustomEase, Three.js, R3F, postprocessing, OGL, React, Vite, Tailwind, Canvas2D
- **Techniques:** GLSL shaders, rAF loop, Scroll-driven, Perspective 3D (CSS), Text splitting, Marquee/infinite, Timeline sequencing, Stagger, Easing curves, Canvas drawing
- **Entry files:** `src/components/pages/variant-1/cylinder-carousel.tsx` (501L), `src/components/pages/variant-2/cinematic-scene-showcase.tsx` (357L), `src/lib/variant-2/utils.ts` (152L), `src/lib/variant-1/utils.ts` (150L), `src/index.css` (130L), `src/lib/variant-2/scene-data.ts` (103L)
- **Timing:** durations ['1', '0.2', '2', '3.5', '8.5']; eases ['none', 'cinematicSmooth', 'power2.in', 'cinematicSilk', 'cinematicFlow']
- **ScrollTrigger:** `scrollTrigger: { trigger: containerRef.current, start: 'top top', end: 'bottom bottom', scrub: 1, }` | `scrollTrigger: { trigger: containerRef.current, start: `${start}`
- **Shader uniforms:** modelViewMatrix, projectionMatrix, tMap, uDarkness, uColor, uOpacity
- **Events:** resize
- **CSS keyframes:** loader
- **Selectors:** `h2`, `p`, `root`
- **Core snippet** (`src/components/pages/variant-2/cinematic-scene-showcase.tsx` L1):
```js
/* eslint-disable @typescript-eslint/no-explicit-any */
'use client';

import { useEffect, useRef, useState } from 'react';
import { Canvas, useFrame, useThree } from '@react-three/fiber';
import { useGLTF, PerspectiveCamera } from '@react-three/drei';
import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
import { ScrollSmoother } from 'gsap/ScrollSmoother';
import { SplitText } from 'gsap/SplitText';

import { getPositionClasses } from '@/lib/variant-2/utils';
import { scenePerspectives } from '@/lib/variant-2/scene-data';

```

### 3d-animation/4 — Delphi - Clone yourself
- **Folder:** `delphi-main` · **LOC:** 589 · **Visual:** `assets/visuals/3d-animation/4.jpg`
- **README:** # Run and deploy your AI Studio app This contains everything you need to run your app locally. View your app in AI Studio: https://ai.studio/apps/drive/1HwFFd7FgK-KogDBOoBCZ6vuAn66CPvR9 ## Run Locally
- **Stack:** GSAP, Three.js, React, Vite, Tailwind
- **Techniques:** rAF loop, Scroll-driven, Perspective 3D (CSS), Marquee/infinite, Easing curves, Custom cursor
- **Entry files:** `components/Hero.tsx` (369L), `components/Navigation.tsx` (54L), `index.html` (65L), `App.tsx` (36L), `vite.config.ts` (23L), `README.md` (20L)
- **Timing:** durations ['1', '1.2']; eases ['power3.out']
- **Events:** scroll, resize
- **Selectors:** `root`
- **Core snippet** (`components/Hero.tsx` L111):
```js
    const cellMargin = 0.4;

    const addImg = (pos: THREE.Vector3, rot: THREE.Euler, wd: number, ht: number) => {
        const url = imageUrls[Math.floor(Math.random() * imageUrls.length)];
        const geom = new THREE.PlaneGeometry(wd - cellMargin, ht - cellMargin);
        const mat = new THREE.MeshBasicMaterial({ transparent: true, opacity: 0, side: THREE.DoubleSide });
        textureLoader.load(url, (tex) => {
        tex.minFilter = THREE.LinearFilter;
        mat.map = tex;
        mat.needsUpdate = true;
        gsap.to(mat, { opacity: 0.85, duration: 1 });
        });
        const m = new THREE.Mesh(geom, mat);
        m.position.copy(pos);
```

### 3d-animation/5 — shoe-finder-main
- **Folder:** `shoe-finder-main` · **LOC:** 2973 · **Visual:** `assets/visuals/3d-animation/5.jpg`
- **README:** # Shoe Finder A 3D shoe browsing experience built with React Three Fiber. Explore collections of sneakers in an interactive grid with smooth animations, filtering, and zoom controls. ## Stack - **Next.js 16** (Pages Router)
- **Stack:** Three.js, R3F, Framer Motion/Motion, React, Next.js, Tailwind, Canvas2D
- **Techniques:** GLSL shaders, rAF loop, Mouse tracking, Touch/drag, Marquee/infinite, Stagger, Canvas drawing, Noise (simplex/perlin), Custom cursor, Image distortion/displacement
- **Entry files:** `src/components/grid/ShoeTile.jsx` (500L), `src/components/GridUI.jsx` (546L), `src/components/grid/ShoeGrid.jsx` (281L), `src/components/grid/useGridConfig.js` (315L), `src/components/grid/Rig.jsx` (160L), `src/components/MiniMap.jsx` (194L)
- **Timing:** durations ['0.2']; eases -
- **Shader uniforms:** uTime, uOpacity, uActive, uColor, uResolution, uLineOpacity, uScale, uLineThickness
- **Events:** resize, pointerdown, pointermove, pointerup, pointercancel
- **CSS keyframes:** breathe, accordion-down, accordion-up, dialog-overlay-in, dialog-content-in
- **Core snippet** (`src/components/grid/gridState.js` L6):
```js
    target: new THREE.Vector3(0, 2, 0),
    current: new THREE.Vector3(0, 2, 0),
    velocity: new THREE.Vector3(0, 0, 0),
    zoom: CONFIG.zoomOut,
    isDragging: false,
    activeId: null,
};

// --- HELPER: Grid Dimensions ---
export const calculateGridDimensions = (count) => {
    const rows = Math.ceil(count / CONFIG.gridCols);
    const spacing = CONFIG.itemSize + CONFIG.gap;
    return {
        width: CONFIG.gridCols * spacing,
```

### 3d-animation/6 — Video Projection -  | VWLAB
- **Folder:** `video-projection-main` · **LOC:** 545 · **Visual:** `assets/visuals/3d-animation/6.jpg`
- **Stack:** GSAP, Flip, Three.js, OrbitControls, Vite, Canvas2D
- **Techniques:** rAF loop, Timeline sequencing, Easing curves, Video texture, Canvas drawing, Custom cursor
- **Entry files:** `index.html` (62L), `js/Models.js` (236L), `js/gl-app.js` (89L), `css/style.css` (143L), `css/reset.css` (1L), `js/app.js` (10L)
- **Timing:** durations -; eases ['power1.out', 'power3.inOut']
- **Events:** click, resize
- **Selectors:** `.btns__item button`, `canvas`, `canvas#sketch`
- **Core snippet** (`js/Models.js` L216):
```js
    hideGrid() {
        // Filter the current grid based on this.old value
        const grid = this.grids.find(item => item.name === this.old);
        const tl = gsap.timeline({
            defaults: { ease: 'power1.out', duration: this.duration },
            onComplete: () => { this.is_animating = false }
        })
        grid.children.forEach((child, index) => {
            tl
                .to(child.scale, { x: 0, y: 0, z: 0, ease: 'power3.inOut' }, index * 0.001)
                .to(child.position, {
                    z: 6, onComplete: () => {
                        gsap.set(child.scale, { x: 0, y: 0, z: 0 })
                        gsap.set(child.position, { z: - 6 })
```

### 3d-animation/7 — On-Scroll 3D Carousel
- **Folder:** `3DCarousel-main` · **LOC:** 1716 · **Visual:** `assets/visuals/3d-animation/7.jpg`
- **Stack:** GSAP, ScrollTrigger, SplitText, SplitType/Splitting, imagesLoaded
- **Techniques:** Touch/drag, Scroll-driven, clip-path, Perspective 3D (CSS), Text splitting, Marquee/infinite, Timeline sequencing, Stagger, Easing curves, Custom cursor
- **Entry files:** `index.html` (724L), `js/index.js` (605L), `css/base.css` (370L), `js/utils.js` (17L)
- **Timing:** durations ['0.4', '0.02', '0.3', '1.5', '2.5']; eases ['none', 'expo', 'sine.inOut', 'power3', 'sine', 'cubic-bezier(0.2, 0, 0.2, 1)']
- **ScrollTrigger:** `scrollTrigger: { trigger: wrapper, start: 'top center', toggleActions: 'play none none reverse', }`
- **Events:** click, wheel, touchmove, keydown, resize
- **CSS keyframes:** loaderAnim
- **Selectors:** `.card`, `.grid__item`, `.carousel`, `.scene-wrapper`, `.carousel__cell`, `.scene__title span`
- **Core snippet** (`js/index.js` L446):
```js
      {
        duration: 2.5,
        ease: 'power3.inOut',
        z: 1500,
        rotationZ: 270,
        onComplete: () => gsap.set(sceneWrapper, { autoAlpha: 0 }),
      },
      0.7
    )
    .to(cards, { rotationZ: 0 }, 0)
    .add(() => {
      const previewSelector = titleEl.querySelector('a')?.getAttribute('href');
      const preview = document.querySelector(previewSelector);
      gsap.set(preview, { pointerEvents: 'auto', autoAlpha: 1 });
```

### 3d-animation/8 — creative-404-main
- **Folder:** `creative-404-main` · **LOC:** 198 · **Visual:** `assets/visuals/3d-animation/8.jpg`
- **README:** This is a [Next.js](https://nextjs.org/) project bootstrapped with [`create-next-app`](https://github.com/vercel/next.js/tree/canary/packages/create-next-app). ## Getting Started First, run the development server: ```bash
- **Stack:** R3F, Framer Motion/Motion, React, Next.js, Tailwind
- **Techniques:** -
- **Entry files:** `src/components/Model.jsx` (57L), `README.md` (36L), `src/app/globals.css` (33L), `tailwind.config.js` (18L), `src/components/Scene.jsx` (14L), `src/app/layout.js` (17L)
- **Core snippet** (`src/components/Model.jsx` L26):
```js
        anchorX: "center",
        anchorY: "middle"
    }
    return (
        <group>
            <Text font={src} position={[0, 0, -.1]} fontSize={0.4} {...textOption}>
            404
            </Text>
            <Text font={src} position={[0, -.15, -.1]} fontSize={0.03} {...textOption}>
            The link is broken
            </Text>
        </group>
    )
}
```

### 3d-animation/9 — Dithering Shader Demo
- **Folder:** `dithering-shader-main` · **LOC:** 824 · **Visual:** `assets/visuals/3d-animation/9.jpg`
- **README:** # Dithering Shader A dithering shader implementation with React Three Fiber. This project demonstrates how to apply dithering and post-processing effects to 3D scenes with Three.js. ## Features - Custom dithering effect with 4x4 pixel pattern
- **Stack:** Three.js, R3F, OrbitControls, postprocessing, React
- **Techniques:** GLSL shaders, Render-to-texture/FBO, Blend modes
- **Entry files:** `src/environment.tsx` (88L), `src/App.tsx` (154L), `src/post-processing.tsx` (146L), `src/dithering-shader/DitheringEffect.ts` (135L), `src/dithering-shader/DitheringShader.ts` (101L), `README.md` (47L)
- **Shader uniforms:** timeUniform, match, ditheringEnabled, resolution, gridSize, luminanceMethod, invertColor, pixelSizeRatio
- **Events:** resize
- **Selectors:** `root`
- **Core snippet** (`src/dithering-shader/DitheringEffect.ts` L41):
```js
  }: DitheringEffectOptions = {}) {
    // Initialize uniforms with default values
    const uniforms = new Map<string, THREE.Uniform<number | THREE.Vector2>>([
      ["time", new THREE.Uniform(time)],
      ["resolution", new THREE.Uniform(resolution)],
      ["gridSize", new THREE.Uniform(gridSize)],
      ["luminanceMethod", new THREE.Uniform(luminanceMethod)],
      ["invertColor", new THREE.Uniform(invertColor ? 1 : 0)],
      ["ditheringEnabled", new THREE.Uniform(1)], // Enabled by default
      ["pixelSizeRatio", new THREE.Uniform(pixelSizeRatio)],
      ["grayscaleOnly", new THREE.Uniform(grayscaleOnly ? 1 : 0)]
    ]);

    super("DitheringEffect", ditheringShader, {
```

### 3d-animation/10 — Interactive Styling Canvas
- **Folder:** `Interactive-Styling-Canvas-main` · **LOC:** 926 · **Visual:** `assets/visuals/3d-animation/10.jpg`
- **Stack:** vanilla HTML/CSS/JS
- **Techniques:** Mouse tracking, Touch/drag, Perspective 3D (CSS), Marquee/infinite, Easing curves, Custom cursor
- **Entry files:** `index.js` (461L), `css/base.css` (414L), `index.html` (51L)
- **Timing:** durations -; eases ['cubic-bezier(0.68, -0.55, 0.265, 1.55)']
- **Events:** click, DOMContentLoaded, touchstart, mousedown, mousemove, mouseup
- **CSS keyframes:** loaderAnim
- **Selectors:** `.shirt`, `centerImage`, `info-tooltip`
- **Core snippet** (`css/base.css` L46):
```css
      width: 100px;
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
```

### 3d-animation/11 — Threepipe App
- **Folder:** `threepipe-device-mockup-codrops-master` · **LOC:** 240 · **Visual:** `assets/visuals/3d-animation/11.jpg`
- **Stack:** Three.js, Tweakpane/dat.gui
- **Techniques:** -
- **Entry files:** `src/main.ts` (185L), `src/style.css` (38L), `index.html` (16L), `src/vite-env.d.ts` (1L)
- **Events:** loadAsset, hoverObjectChanged, hitObject, keydown
- **Selectors:** `threepipe-canvas`
- **Core snippet** (`src/main.ts` L16):
```js
  const viewer = new ThreeViewer({
    canvas: document.getElementById('threepipe-canvas') as HTMLCanvasElement,
    msaa: false,
    renderScale: 'auto',
    dropzone: {
      allowedExtensions: ['png', 'jpeg', 'jpg', 'webp', 'svg', 'hdr', 'exr'],
      autoImport: true,
      addOptions: {
        disposeSceneObjects: false,
        autoSetBackground: false,
        autoSetEnvironment: true, // when hdr, exr is dropped
      },
    },
    plugins: [LoadingScreenPlugin, PickingPlugin, PopmotionPlugin,
```

### 3d-animation/12 — helmet-main
- **Folder:** `helmet-main` · **LOC:** 2513 · **Visual:** `assets/visuals/3d-animation/12.jpg`
- **Stack:** Three.js, R3F, React, Next.js
- **Techniques:** GLSL shaders, Lerp/smoothing, rAF loop, Touch/drag, Blend modes, Backdrop filter, Easing curves, Custom cursor
- **Entry files:** `src/components/CodropScene.tsx` (688L), `src/components/FiberScene.tsx` (554L), `src/components/RubensScene.tsx` (446L), `src/app/globals.css` (420L), `src/components/GlobalClickSound.tsx` (157L), `src/app/page.module.css` (140L)
- **Timing:** durations -; eases ['cubic-bezier(0.25, 0.1, 0.25, 1)', 'cubic-bezier(0.4, 0.0, 0.2, 1)']
- **Shader uniforms:** uEdgeWidth, uEdgeAmp, uCenterRadius, uCenterAmp, uCenter, uGridScale, uLineWidth, uTime
- **Events:** pointerdown, wheel
- **CSS keyframes:** fadeInBackground, fadeOutBackground, fadeIn, slideUpFade
- **Core snippet** (`src/components/CodropScene.tsx` L396):
```js
  const cursorTarget = useRef<{ x: number; y: number }>({ x: 0, y: 0 });
  const cursorCurrent = useRef<{ x: number; y: number }>({ x: 0, y: 0 });
  const cursorActive = useRef(false);
  const cursorRaf = useRef<number | null>(null);

  useEffect(() => {
    const tick = () => {
      const el = cursorElRef.current;
      if (el) {
        const lerp = 0.14;
        cursorCurrent.current.x += (cursorTarget.current.x - cursorCurrent.current.x) * lerp;
        cursorCurrent.current.y += (cursorTarget.current.y - cursorCurrent.current.y) * lerp;

        const x = cursorCurrent.current.x + 8;
```

### 3d-animation/13 — 3d-earth-scroll-main
- **Folder:** `3d-earth-scroll-main` · **LOC:** 316 · **Visual:** `assets/visuals/3d-animation/13.jpg`
- **Stack:** Lenis, Three.js, R3F, Framer Motion/Motion, React, Next.js
- **Techniques:** rAF loop, clip-path, Custom cursor
- **Entry files:** `src/components/projects/index.jsx` (49L), `src/components/projects/titles/index.jsx` (46L), `src/components/earth/index.jsx` (37L), `src/components/projects/titles/style.module.scss` (34L), `src/components/projects/descriptions/style.module.scss` (35L), `src/components/projects/descriptions/index.jsx` (29L)
- **Core snippet** (`src/components/projects/titles/index.jsx` L31):
```js
        <div ref={container} className={styles.title}>
            <div 
                className={styles.wrapper}
                onMouseOver={() => {setSelectedProject(i)}}
                onMouseLeave={() => {setSelectedProject(null)}}
            >
                <motion.p style={{clipPath: clip}}>
                    {title}
                </motion.p>
                <p>
                    {title}
                </p>
            </div>
        </div>
```

### 3d-animation/14 — repetition-image-animation
- **Folder:** `repetition-image-animation` · **LOC:** 983 · **Visual:** `assets/visuals/3d-animation/14.jpg`
- **Stack:** GSAP
- **Techniques:** rAF loop, Mouse tracking, Touch/drag, clip-path, Backdrop filter, Perspective 3D (CSS), Timeline sequencing, Stagger, Easing curves, Custom cursor
- **Entry files:** `script.js` (626L), `style.css` (322L), `index.html` (35L)
- **Timing:** durations ['0.5', '0.6', '0.4']; eases ['power2.out']
- **Events:** mousemove, click, mouseenter, mouseleave, mousedown, mouseup
- **CSS keyframes:** rotate, bounce
- **Selectors:** `debugPanel`, `cursorDrag`, `.image__element`, `.layer-outline`, `.layer-shadow`, `#rotationInfo`
- **Core snippet** (`style.css` L126):
```css
.image__element.triangle {
  clip-path: polygon(50% 5%, 10% 95%, 90% 95%);
}

.image__element.chevron {
  clip-path: polygon(75% 0%, 100% 50%, 75% 100%, 0% 100%, 25% 50%, 0% 0%);
}

.image__element.oval {
  clip-path: ellipse(45% 35% at 50% 50%);
}

.controls {
  position: fixed;
```

### 3d-animation/15 — Awesome Mirror Effect | Codrops
- **Folder:** `f` · **LOC:** 1119 · **Visual:** `assets/visuals/3d-animation/15.jpg`
- **Stack:** Three.js, R3F, React
- **Techniques:** Lerp/smoothing, Marquee/infinite, Physics engine, Model loading
- **Entry files:** `src/ThinFilmFresnelMap.js` (267L), `src/Scene3.js` (180L), `src/Scene1.js` (120L), `src/Scene2.js` (103L), `src/data.js` (87L), `src/base.css` (173L)
- **CSS keyframes:** loaderAnim
- **Selectors:** `#root`
- **Core snippet** (`src/ThinFilmFresnelMap.js` L151):
```js
  var data = this._data
  var phi12 = new THREE.Vector2()
  var phi21 = new THREE.Vector2()
  var phi23 = new THREE.Vector2()
  var R12 = new THREE.Vector2()
  var T12 = new THREE.Vector2()
  var R23 = new THREE.Vector2()
  var R_bi = new THREE.Vector2()
  var T_tot = new THREE.Vector2()
  var R_star = new THREE.Vector2()
  var R_bi_sqr = new THREE.Vector2()
  var R_12_star = new THREE.Vector2()
  var R_star_t_tot = new THREE.Vector2()

```

### 3d-animation/16 — living-words
- **Folder:** `living-words` · **LOC:** 303 · **Visual:** `assets/visuals/3d-animation/16.jpg`
- **Stack:** vanilla HTML/CSS/JS
- **Techniques:** Blend modes, Perspective 3D (CSS), Marquee/infinite
- **Entry files:** `src/style.css` (218L), `src/script.js` (58L), `src/index.html` (27L)
- **Events:** DOMContentLoaded, load, resize
- **CSS keyframes:** left, back, right, filter-animation, zoom-in
- **Selectors:** `.text`, `.content`
- **Core snippet** (`src/style.css` L131):
```css
@keyframes left {
	100% {
		margin-left: -54000px;
	}
}
@keyframes back {
	100% {
		margin-left: -54870px;
	}
}
@keyframes right {
	100% {
		margin-left: -55740px;
	}
```

### 3d-animation/17 — Three JS 3D Scroll Experience
- **Folder:** `code` · **LOC:** 467 · **Visual:** `assets/visuals/3d-animation/17.jpg`
- **Stack:** GSAP, ScrollTrigger, SplitType/Splitting, Lenis, Three.js
- **Techniques:** rAF loop, Scroll-driven, clip-path, Text splitting, Stagger, Easing curves, Model loading
- **Entry files:** `script.js` (164L), `index.html` (122L), `styles.css` (181L)
- **Timing:** durations ['1']; eases ['power3.out', 'power2.out']
- **Selectors:** `.model`, `.intro`, `.archive`, `.outro`
- **Core snippet** (`script.js` L1):
```js
const lenis = new Lenis();
lenis.on("scroll", ScrollTrigger.update);
gsap.ticker.add((time) => {
  lenis.raf(time * 1000);
});
gsap.ticker.lagSmoothing(0);

const scene = new THREE.Scene();

const camera = new THREE.PerspectiveCamera(
  75,
  window.innerWidth / window.innerHeight,
  0.1,
  1000
```

### 3d-animation/18 — cosmos
- **Folder:** `Circular Image Layout` · **LOC:** 281 · **Visual:** `assets/visuals/3d-animation/18.jpg`
- **Stack:** vanilla HTML/CSS/JS
- **Techniques:** Marquee/infinite
- **Entry files:** `index.html` (195L), `styles.css` (86L)
- **CSS keyframes:** fall-and-disapper
- **Selectors:** `.cosmos`, `.container`, `.cosmos-item`
- **Core snippet** (`styles.css` L51):
```css
  height: 100%;
  background: var(--color);
  animation: fall-and-disapper 5s infinite ease-in-out;
  transform-origin: bottom;
  transform: scale(0);
}

.cosmos-item img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

@keyframes fall-and-disapper {
```

### 3d-animation/19 — Three JS 3D Scroll Experience
- **Folder:** `files` · **LOC:** 460 · **Visual:** `assets/visuals/3d-animation/19.jpg`
- **Stack:** GSAP, ScrollTrigger, Lenis, Three.js
- **Techniques:** rAF loop, Scroll-driven, Sticky/pin, Easing curves, Model loading
- **Entry files:** `script.js` (239L), `index.html` (74L), `styles.css` (147L)
- **Timing:** durations ['1', '0.5']; eases ['power2.out', 'power2.in', 'power2.inOut']
- **ScrollTrigger:** `ScrollTrigger.create({ trigger: ".scanner", start: "top top", end: `${stickyHeight}`
- **Events:** resize
- **Selectors:** `.model`, `.scanner`, `.scan-container`
- **Core snippet** (`script.js` L1):
```js
// 1. Initialize Smooth Scroll (Lenis)
const lenis = new Lenis();
lenis.on("scroll", ScrollTrigger.update);
gsap.ticker.add((time) => {
  lenis.raf(time * 1000);
});
gsap.ticker.lagSmoothing(0);

// 2. Scene Setup
const scene = new THREE.Scene();
scene.background = new THREE.Color(0xfefdfd);

const camera = new THREE.PerspectiveCamera(
  75,
```

### 3d-animation/20 — 3D Video Gallery Using ThreeJS
- **Folder:** `code` · **LOC:** 359 · **Visual:** `assets/visuals/3d-animation/20.jpg`
- **Stack:** Three.js, Tweakpane/dat.gui
- **Techniques:** rAF loop, Mouse tracking, Perspective 3D (CSS), Easing curves, Video texture
- **Entry files:** `script.js` (275L), `styles.css` (63L), `index.html` (21L)
- **Timing:** durations -; eases ['cubic-bezier(0.215, 0.61, 0.355, 1)']
- **Events:** mousemove, resize
- **Selectors:** `.header`
- **Core snippet** (`script.js` L26):
```js
  verticalCurvature: 0.5,
};

// scene setup
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(
  25,
  window.innerWidth / window.innerHeight,
  0.1,
  1000
);
camera.position.set(0, 0, 40);

const renderer = new THREE.WebGLRenderer({ antialias: true });
```

### 3d-animation/21 — SofiHealth Product Scroll Animation
- **Folder:** `fiels` · **LOC:** 514 · **Visual:** `assets/visuals/3d-animation/21.jpg`
- **Stack:** GSAP, ScrollTrigger, SplitText, Lenis, Three.js
- **Techniques:** rAF loop, Scroll-driven, Sticky/pin, clip-path, Text splitting, Stagger, Easing curves, Model loading
- **Entry files:** `script.js` (227L), `styles.css` (217L), `index.html` (70L)
- **Timing:** durations ['1']; eases ['power3.out']
- **ScrollTrigger:** `ScrollTrigger.create({ trigger: ".product-overview", start: "top top", end: `+=${window.innerHeight * 10}`
- **Events:** DOMContentLoaded, resize
- **Selectors:** `.model-container`
- **Core snippet** (`script.js` L1):
```js
import * as THREE from "three";
import { GLTFLoader } from "three/examples/jsm/loaders/GLTFLoader.js";
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import { SplitText } from "gsap/SplitText";
import Lenis from "lenis";

document.addEventListener("DOMContentLoaded", () => {
  gsap.registerPlugin(ScrollTrigger, SplitText);

  const lenis = new Lenis();
  lenis.on("scroll", ScrollTrigger.update);
  gsap.ticker.add((time) => lenis.raf(time * 1000));
  gsap.ticker.lagSmoothing(0);
```

### 3d-animation/22 — Eduardbodak Animated Cards
- **Folder:** `code` · **LOC:** 867 · **Visual:** `assets/visuals/3d-animation/22.jpg`
- **Stack:** GSAP, ScrollTrigger, Lenis
- **Techniques:** rAF loop, Scroll-driven, Perspective 3D (CSS), Marquee/infinite
- **Entry files:** `index.html` (286L), `script.js` (239L), `styles.css` (342L)
- **ScrollTrigger:** `ScrollTrigger.create({ trigger: ".services", start: "top top", end: `+=${window.innerHeight * 4}` | `ScrollTrigger.create({ trigger: ".services", start: "top top", end: `+=${window.innerHeight * 4}`
- **Events:** DOMContentLoaded
- **CSS keyframes:** floating
- **Selectors:** `.services`
- **Core snippet** (`script.js` L1):
```js
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import Lenis from "lenis";

document.addEventListener("DOMContentLoaded", () => {
  gsap.registerPlugin(ScrollTrigger);

  const lenis = new Lenis();
  lenis.on("scroll", ScrollTrigger.update);
  gsap.ticker.add((time) => {
    lenis.raf(time * 1000);
  });
  gsap.ticker.lagSmoothing(0);

```
