# Scroll Animation — per-effect notes (60 effects)

Auto-extracted facts from the real source (stack, timing, triggers, snippet). Visual: `assets/visuals/<id>.jpg` (2x2 contact sheet of the demo video, time order). Full code: `assets/source/<id>/`.

### scroll-animation/1 — Document
- **Folder:** `rgb-split-distortion-scroll-effect-main` · **LOC:** 318 · **Visual:** `assets/visuals/scroll-animation/1.jpg`
- **Stack:** Three.js
- **Techniques:** GLSL shaders, Lerp/smoothing, rAF loop, Scroll-driven, Blend modes, Image distortion/displacement
- **Entry files:** `js/app.js` (158L), `index.html` (39L), `style.css` (65L), `js/shaders/vertexShader.glsl` (31L), `js/shaders/fragmentShader.glsl` (25L)
- **Shader uniforms:** uTexture, uOffset, uAlpha, function
- **Events:** resize
- **Selectors:** `.scrollable`, `main`, `img`
- **Core snippet** (`js/app.js` L56):
```js
        this.scene = new THREE.Scene();
    
        // Initialize perspective camera
    
        let perspective = 1000;
        const fov = (180 * (2 * Math.atan(window.innerHeight / 2 / perspective))) / Math.PI; // see fov image for a picture breakdown of this fov setting.
        this.camera = new THREE.PerspectiveCamera(fov, this.viewport.aspectRatio, 1, 1000)
        this.camera.position.set(0, 0, perspective); // set the camera position on the z axis.
        
        // renderer
        // this.renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
        this.renderer = new THREE.WebGL1Renderer({ antialias: true, alpha: true });
        this.renderer.setSize(this.viewport.width, this.viewport.height); // uses the getter viewport function above to set size of canvas / renderer
        this.renderer.setPixelRatio(window.devicePixelRatio); // Import to ensure image textures do not appear blurred.
```

### scroll-animation/2 — On-Scroll Text Animations with SVG Clip-Path
- **Folder:** `TextClipScroll-main` · **LOC:** 1251 · **Visual:** `assets/visuals/scroll-animation/2.jpg`
- **Stack:** GSAP, ScrollTrigger, Lenis, imagesLoaded
- **Techniques:** Lerp/smoothing, rAF loop, Scroll-driven, clip-path, Marquee/infinite, Timeline sequencing, Stagger, Easing curves, Video texture, Custom cursor
- **Entry files:** `index.html` (300L), `js/index.js` (521L), `css/base.css` (387L), `js/utils.js` (43L)
- **Timing:** durations ['0.3', '0.2', '1', '0.15', '0.25']; eases ['none', 'power1', 'sine.in', 'expo.inOut', 'sine']
- **ScrollTrigger:** `scrollTrigger: { trigger: poster[pos], start: 'top bottom', end: 'bottom top', scrub: true }` | `scrollTrigger: { trigger: poster[0], start: 'top bottom', end: 'bottom top', scrub: true }`
- **Events:** loadeddata
- **CSS keyframes:** loaderAnim
- **Selectors:** `svg clipPath`, `.poster`, `text`, `.poster__inner`, `.content`, `:scope svg`
- **Core snippet** (`js/index.js` L36):
```js
const applyCustomEffect_1 = (contentElement) => {
    
    // Select relevant elements for the effect
    const clipPath = contentElement.querySelectorAll('svg clipPath');
    const poster = contentElement.querySelectorAll('.poster');
    const posterInner = contentElement.querySelectorAll('.poster__inner');

    // Animation logic for each clipPath element
    [...clipPath].forEach((clipPathEl, pos) => {
        gsap.timeline({
            scrollTrigger: {
                trigger: poster[pos], // Triggers based on poster element
                start: 'top bottom', // Start animation when poster is at top of viewport
                end: 'bottom top', // End animation when poster is at bottom of viewport
```

### scroll-animation/3 — Responsive and Accessible WebGL Text With Three.js and Troika | Demo
- **Folder:** `text-demo-main` · **LOC:** 1075 · **Visual:** `assets/visuals/scroll-animation/3.jpg`
- **Stack:** Lenis, Three.js, postprocessing, Framer Motion/Motion, Vite
- **Techniques:** GLSL shaders, rAF loop, Marquee/infinite, Custom cursor, Image distortion/displacement, Text/Font MSDF
- **Entry files:** `src/js/classes/WebGLText.ts` (181L), `src/js/classes/Commons.ts` (166L), `src/css/base.css` (204L), `src/js/classes/PostProcessing.ts` (98L), `src/css/styles.css` (164L), `src/js/main.ts` (92L)
- **Timing:** durations ['1.8', '2']; eases -
- **Shader uniforms:** uProgress, tDiffuse, uVelocity, uTime, uColor, uHeight
- **Events:** DOMContentLoaded, resize
- **CSS keyframes:** loaderAnim
- **Selectors:** `[data-animation=`
- **Core snippet** (`src/js/classes/WebGLText.ts` L76):
```js
    this.y = this.bounds.top + this.commons.lenis.actualScroll;
  }

  private createColor() {
    this.color = new THREE.Color(this.computedStyle.color);
  }

  private createMaterial() {
    this.material = new THREE.ShaderMaterial({
      fragmentShader,
      vertexShader,
      uniforms: {
        uProgress: new THREE.Uniform(0),
        uHeight: new THREE.Uniform(this.bounds.height),
```

### scroll-animation/4 — Fullscreen Clip-path Transitions | Demo 3
- **Folder:** `FullscreenClipEffect-main` · **LOC:** 1301 · **Visual:** `assets/visuals/scroll-animation/4.jpg`
- **Stack:** GSAP, SplitType/Splitting, imagesLoaded
- **Techniques:** clip-path, Perspective 3D (CSS), Text splitting, Marquee/infinite, Timeline sequencing, Stagger, Easing curves, Custom cursor
- **Entry files:** `css/base.css` (341L), `index3.html` (70L), `js/index2.js` (172L), `js/index3.js` (172L), `js/index4.js` (159L), `js/index.js` (163L)
- **Timing:** durations ['1.2', '0.8', '1.4', '1', '0.4']; eases ['power4.inOut', 'power1', 'power1.in', 'expo.inOut', 'expo']
- **Events:** click
- **CSS keyframes:** loaderAnim
- **Selectors:** `button.cover__button`, `.clip`, `.clip__img`, `.slide:not(.slide--current)`, `.cover__title`, `.char`
- **Core snippet** (`js/index3.js` L96):
```js
const showPreview = () => {

    isAnimating = true;

    previewTimeline = gsap.timeline({
        defaults: {
            duration: 1.2,
            ease: 'power4.inOut',
        },
        onComplete: () => isAnimating = false
    })
    .addLabel('start', 0)
    .set(clipElement, {willChange: 'clip-path'})
    .set(clipElement, {willChange: 'clip-path'})
```

### scroll-animation/5 — On-Scroll 3D Grid Animations
- **Folder:** `Scroll3DGrid-main` · **LOC:** 1041 · **Visual:** `assets/visuals/scroll-animation/5.jpg`
- **Stack:** GSAP, ScrollTrigger, Lenis, imagesLoaded
- **Techniques:** Lerp/smoothing, rAF loop, Scroll-driven, Perspective 3D (CSS), Marquee/infinite, Timeline sequencing, Stagger, Easing curves, Custom cursor
- **Entry files:** `index.html` (314L), `js/index.js` (293L), `css/base.css` (385L), `js/utils.js` (49L)
- **Timing:** durations ['0.5', '1']; eases ['power1', 'power2', 'none', 'power2.in']
- **ScrollTrigger:** `scrollTrigger: { trigger: gridWrap, start: 'top bottom+=5%', end: 'bottom top-=5%', scrub: true }`
- **CSS keyframes:** loaderAnim
- **Selectors:** `.grid`, `.grid-wrap`, `.grid__item`, `.grid__item-inner`
- **Core snippet** (`js/index.js` L6):
```js

// Function to initialize Lenis for smooth scrolling
const initSmoothScrolling = () => {
	// Instantiate the Lenis object with specified properties
	lenis = new Lenis({
		lerp: 0.1, // Lower values create a smoother scroll effect
		smoothWheel: true // Enables smooth scrolling for mouse wheel events
	});

	// Update ScrollTrigger each time the user scrolls
	lenis.on('scroll', () => ScrollTrigger.update());

	// Define a function to run at each animation frame
	const scrollFn = (time) => {
```

### scroll-animation/6 — Staggered (3D) Grid Animations
- **Folder:** `Staggered3DGridAnimations-main` · **LOC:** 1000 · **Visual:** `assets/visuals/scroll-animation/6.jpg`
- **Stack:** GSAP, ScrollTrigger, SplitText, Lenis, imagesLoaded
- **Techniques:** Lerp/smoothing, rAF loop, Scroll-driven, Perspective 3D (CSS), Text splitting, Marquee/infinite, Timeline sequencing, Stagger, Custom cursor
- **Entry files:** `index.html` (401L), `js/index.js` (194L), `css/base.css` (368L), `js/smoothscroll.js` (20L), `js/utils.js` (17L)
- **Timing:** durations -; eases ['sine', 'sine.in']
- **CSS keyframes:** loaderAnim
- **Selectors:** `.grid__item-img`, `.grid`, `.grid__item-imgwrap`, `.mark > .mark__inner`, `.text`, `.grid--full`
- **Core snippet** (`js/index.js` L1):
```js
import { preloadImages } from './utils.js'; // Import utility function to preload images

gsap.registerPlugin(ScrollTrigger); // Register GSAP's ScrollTrigger plugin
gsap.registerPlugin(SplitText);     // Register GSAP's SplitText plugin

const grid = document.querySelector('.grid'); // Select the container that holds all grid items
const gridImages = grid.querySelectorAll('.grid__item-imgwrap'); // Select all elements with the class '.grid__item-imgwrap'

const marqueeInner = document.querySelector('.mark > .mark__inner'); // Select the inner element of the marquee

const textElement = document.querySelector('.text'); // Select the text element
var splitTextEl = new SplitText(textElement, {type: 'chars'}); // Split the text into individual characters for animation

const gridFull = document.querySelector('.grid--full'); // Select the full grid container
```

### scroll-animation/7 — crt-like-effect-with-vfx-js
- **Folder:** `crt-like-effect-with-vfx-js` · **LOC:** 266 · **Visual:** `assets/visuals/scroll-animation/7.jpg`
- **Stack:** vanilla HTML/CSS/JS
- **Techniques:** GLSL shaders, Image distortion/displacement
- **Entry files:** `script.js` (165L), `index.html` (42L), `style.css` (59L)
- **Shader uniforms:** src, offset, resolution, time, id
- **Events:** load
- **Selectors:** `img,h1,h2,p`
- **Core snippet** (`index.html` L1):
```html
<section>
  <h1>The reality,</h1>
  <img src="https://picsum.photos/id/737/800/600"/>
  <p>  
Obviously, this is just a test text — but how do you know?
There is certainly a writer of this text, someone who exists.
Even if it was automatically generated by some tool or AI,
there must have been a text, somewhere, used as training material.
So we cannot escape the spirit — the vibe — the shadow it casts.
It comes from the soul, buried deep in unconscious limbo.
  </p>
</section>

<section>
```

### scroll-animation/8 — text-clip-mask-on-scroll-master
- **Folder:** `text-clip-mask-on-scroll-master` · **LOC:** 130 · **Visual:** `assets/visuals/scroll-animation/8.jpg`
- **README:** This is a [Next.js](https://nextjs.org/) project bootstrapped with [`create-next-app`](https://github.com/vercel/next.js/tree/canary/packages/create-next-app). ## Getting Started First, run the development server: ```bash
- **Stack:** React, Next.js
- **Techniques:** rAF loop, Sticky/pin, CSS mask, Video texture
- **Entry files:** `README.md` (34L), `src/app/page.js` (43L), `src/app/page.module.css` (29L), `src/app/layout.js` (17L), `next.config.js` (4L), `src/app/globals.css` (3L)
- **Core snippet** (`src/app/page.js` L26):
```js
    const scrollProgress = stickyMask.current.offsetTop / (container.current.getBoundingClientRect().height - window.innerHeight)
    const delta = scrollProgress - easedScrollProgress;
    easedScrollProgress += delta * easing;
    return easedScrollProgress
  }

  return (
    <main className={styles.main}>
      <div ref={container} className={styles.container}>
        <div ref={stickyMask} className={styles.stickyMask}>
          <video autoPlay muted loop>
            <source src="/medias/nature.mp4" type="video/mp4"/>
          </video>
        </div>
```

### scroll-animation/9 — 03-Vertical-Blinds
- **Folder:** `Scroll-Transition-main` · **LOC:** 1679 · **Visual:** `assets/visuals/scroll-animation/9.jpg`
- **Stack:** GSAP, ScrollTrigger, Lenis
- **Techniques:** Lerp/smoothing, rAF loop, Scroll-driven, Sticky/pin, clip-path, Timeline sequencing, Stagger, Easing curves, Custom cursor
- **Entry files:** `css/style.css` (379L), `js/script3.js` (218L), `js/script4.js` (232L), `js/script.js` (210L), `js/script2.js` (214L), `index4.html` (108L)
- **Timing:** durations ['0.8', '1', '2.2', '1.6', '1.5']; eases ['power3.out', 'expo.out', 'power2.inOut', 'none']
- **ScrollTrigger:** `scrollTrigger: { trigger: '.stage', start: 'top top', end: 'bottom bottom', scrub: 2.0, invalidateOnRefresh: true, }` | `scrollTrigger: { trigger: '.stage', start: 'top top', end: 'bottom bottom', scrub: 2.5, anticipatePin: 1, invalidateOnRefresh: true, }`
- **Events:** resize
- **Selectors:** `.layer`, `mask rect`, `image`, `g[id^=`
- **Core snippet** (`js/script4.js` L146):
```js
function textIn(el) {
  return gsap.to(el, {
    clipPath: 'inset(0% 0% 0% 0%)',
    y: 0,
    duration: 2.2,
    ease: 'expo.out',
  });
}

function textOut(el) {
  return gsap.to(el, {
    clipPath: 'inset(0% 0% 100% 0%)',
    y: 0,
    duration: 1.6,
```

### scroll-animation/10 — Telescope Zoom Animation on Scroll
- **Folder:** `telescope-zoom-main` · **LOC:** 575 · **Visual:** `assets/visuals/scroll-animation/10.jpg`
- **Stack:** GSAP, ScrollTrigger, Vite, imagesLoaded
- **Techniques:** Scroll-driven, Sticky/pin, CSS mask, Perspective 3D (CSS), Marquee/infinite, Timeline sequencing, Stagger, Easing curves, Custom cursor
- **Entry files:** `src/style.css` (210L), `src/base.css` (179L), `index.html` (73L), `src/main.js` (86L), `src/utils.js` (21L), `vite.config.js` (6L)
- **Timing:** durations ['1']; eases ['power1.inOut']
- **CSS keyframes:** loaderAnim
- **Selectors:** `.section`, `.section__media__front`, `.section__images img`
- **Core snippet** (`src/main.js` L6):
```js
import { ScrollTrigger } from "gsap/ScrollTrigger"
import { ScrollSmoother } from "gsap/ScrollSmoother"

gsap.registerPlugin(ScrollTrigger, ScrollSmoother)

class Animation {
  constructor() {
    this.dom = document.querySelector(".section")
    this.frontImages = this.dom.querySelectorAll(".section__media__front")
    this.smallImages = this.dom.querySelectorAll(".section__images img")
  }

  init() {
    this.timeline = gsap.timeline({
```

### scroll-animation/11 — gsap-threejs-master
- **Folder:** `gsap-threejs-master` · **LOC:** 1649 · **Visual:** `assets/visuals/scroll-animation/11.jpg`
- **Stack:** GSAP, ScrollTrigger, SplitText, Flip, Draggable, Three.js, Barba, Vite
- **Techniques:** GLSL shaders, rAF loop, Touch/drag, Scroll-driven, Text splitting, Marquee/infinite, Timeline sequencing, Stagger, Easing curves, Page transitions (SPA), Custom cursor
- **Entry files:** `src/app/main.ts` (331L), `src/pages/index.astro` (219L), `src/app/components/media.ts` (194L), `src/styles/index.css` (306L), `src/app/components/text-animation.ts` (197L), `src/app/components/canvas.ts` (116L)
- **Timing:** durations ['1', '1.6']; eases ['linear', 'power2.out', 'power3.inOut', 'expo']
- **ScrollTrigger:** `scrollTrigger: { trigger: this.element, start: "top bottom", end: "bottom top", toggleActions: "play reset restart reset", }` | `scrollTrigger: { trigger: element, start: "top bottom", end: "bottom top", toggleActions: "play reset restart reset", }`
- **Shader uniforms:** uTexture, uResolution, uProgress, uColor, uContainerRes, uGridSize
- **Events:** fontLoaded, resize, load, click
- **Selectors:** `a[data-home-link-active=`, `img`, `.container`, `.details-container`, `[data-page-template]`, `[data-text-animation]`
- **Core snippet** (`src/app/components/media.ts` L71):
```js
    this.material = new THREE.ShaderMaterial({
      vertexShader,
      fragmentShader,
      uniforms: {
        uTexture: new THREE.Uniform(new THREE.Vector4()),
        uResolution: new THREE.Uniform(new THREE.Vector2(0, 0)),
        uContainerRes: new THREE.Uniform(new THREE.Vector2(0, 0)),
        uProgress: new THREE.Uniform(0),
        uGridSize: new THREE.Uniform(20),
        uColor: new THREE.Uniform(new THREE.Color("#242424")),
      },
    })
  }

```

### scroll-animation/12 — WebGL Progressive Blur
- **Folder:** `webgl-progressive-blur-main` · **LOC:** 840 · **Visual:** `assets/visuals/scroll-animation/12.jpg`
- **Stack:** GSAP, Lenis, OGL, Vite
- **Techniques:** GLSL shaders, rAF loop, Scroll-driven, Perspective 3D (CSS), Easing curves, Custom cursor
- **Entry files:** `src/index.html` (126L), `src/styles/pages/index.scss` (174L), `src/js/components/GL.js` (126L), `src/js/components/Media.js` (99L), `src/shaders/fragment.glsl` (65L), `src/styles/components/frame.scss` (56L)
- **Timing:** durations -; eases ['cubic-bezier(0.35, 0.42, 0, 1)', 'cubic-bezier(.19,1,.22,1)']
- **Shader uniforms:** uImageSize, uPlaneSize, uViewportSize, uBlurStrength, uTime, tMap, modelViewMatrix, projectionMatrix
- **Events:** resize, load
- **Selectors:** `.media`, `#gl`, `img`, `#list-section li`
- **Core snippet** (`src/js/pages/index.js` L6):
```js

export default class Index {
  constructor(options) {
    this.lenis = new Lenis();
    this.lenis.on('scroll', (e) => {
    })
    const raf = (time) =>{
      this.lenis.raf(time)
      requestAnimationFrame(raf)
    }
    requestAnimationFrame(raf)
    this.gl = new GL();
    this.lenis.on('scroll', (e) => {
      this.gl.onScroll(e)
```

### scroll-animation/13 — pixel-scan-effect-with-vfx-js
- **Folder:** `pixel-scan-effect-with-vfx-js` · **LOC:** 238 · **Visual:** `assets/visuals/scroll-animation/13.jpg`
- **Stack:** Flip
- **Techniques:** GLSL shaders
- **Entry files:** `src/script.js` (204L), `src/style.css` (22L), `src/index.html` (12L)
- **Shader uniforms:** src, resolution, offset, time, enterTime, leaveTime, mode, layers
- **Selectors:** `img,h2`
- **Core snippet** (`src/style.css` L1):
```css
html, body { height: 100%; margin: 0; }
body {
  background: black;
  text-align: center;
}

section {
  padding: calc(50svh - 15svh) 0;
}
img {
  height: 30svh;
  opacity: 0;
}
img:first-child { margin-bottom: 30svh; }
```

### scroll-animation/14 — vfx-js-scroll-animation
- **Folder:** `vfx-js-scroll-animation` · **LOC:** 89 · **Visual:** `assets/visuals/scroll-animation/14.jpg`
- **Stack:** vanilla HTML/CSS/JS
- **Techniques:** GLSL shaders, Lerp/smoothing, Scroll-driven
- **Entry files:** `src/script.js` (58L), `src/style.css` (20L), `src/index.html` (11L)
- **Shader uniforms:** resolution, offset, time, src, scroll
- **Selectors:** `h2`
- **Core snippet** (`src/script.js` L6):
```js
const lerp = (a, b, t) => a * (1 - t) + b * t;

const shaderH = `
precision highp float;
uniform vec2 resolution;
uniform vec2 offset;
uniform float time;
uniform sampler2D src;
uniform float scroll;

float inside(vec2 uv) {
  return step(abs(uv.x - 0.5), 0.5) * step(abs(uv.y - 0.5), 0.5);
}
vec4 readTex(vec2 uv) {
```

### scroll-animation/15 — containeranimation-splittext
- **Folder:** `containeranimation-splittext` · **LOC:** 58 · **Visual:** `assets/visuals/scroll-animation/15.jpg`
- **Stack:** GSAP, ScrollTrigger, SplitText
- **Techniques:** Scroll-driven, Sticky/pin, Text splitting
- **Entry files:** `src/script.js` (31L), `src/style.scss` (20L), `src/index.html` (7L)
- **Timing:** durations -; eases ['none', 'back.out(1.2)']
- **ScrollTrigger:** `scrollTrigger: { trigger: wrapper, pin: true, end: "+=5000px", scrub: true }` | `scrollTrigger: { trigger: char, containerAnimation: scrollTween, start: "left 100%", end: "left 30%", scrub: 1 }`
- **Selectors:** `.Horizontal`, `.Horizontal__text`
- **Core snippet** (`src/script.js` L1):
```js
gsap.registerPlugin(SplitText, ScrollTrigger);

let wrapper = document.querySelector(".Horizontal");
let text = document.querySelector(".Horizontal__text");
let split = SplitText.create(".Horizontal__text", { type: "chars, words" });

const scrollTween = gsap.to(text, {
  xPercent: -100,
  ease: "none",
  scrollTrigger: {
    trigger: wrapper,
    pin: true,
    end: "+=5000px",
    scrub: true
```

### scroll-animation/16 — Sticky Grid Scroll
- **Folder:** `sticky-grid-scroll-main` · **LOC:** 754 · **Visual:** `assets/visuals/scroll-animation/16.jpg`
- **Stack:** GSAP, ScrollTrigger, Lenis, Vite, imagesLoaded
- **Techniques:** Lerp/smoothing, rAF loop, Scroll-driven, Sticky/pin, Marquee/infinite, Timeline sequencing, Stagger, Easing curves, Custom cursor
- **Entry files:** `src/scripts/index.js` (280L), `src/styles/base.css` (226L), `src/index.html` (82L), `src/styles/index.css` (130L), `src/scripts/utils.js` (19L), `vite.config.ts` (17L)
- **Timing:** durations ['0.7', '1', '0.5', '0.4']; eases ['power1.inOut', 'none', 'power1.out', 'power3.inOut', 'power2.inOut']
- **CSS keyframes:** loaderAnim
- **Selectors:** `.block--main`, `.block__wrapper`, `.content`, `.content__title`, `.content__description`, `.content__button`
- **Core snippet** (`src/scripts/index.js` L251):
```js
    }
}

// Initialize smooth scrolling using Lenis and synchronize it with GSAP ScrollTrigger
function initSmoothScrolling() {
    // Create a new Lenis instance for smooth scrolling
    const lenis = new Lenis({
        lerp: 0.08,
        wheelMultiplier: 1.4,
    })

    // Synchronize Lenis scrolling with GSAP's ScrollTrigger plugin
    lenis.on("scroll", ScrollTrigger.update)

```

### scroll-animation/17 — Expanding Image Animation within Typography
- **Folder:** `ImageExpansionTypography-main` · **LOC:** 941 · **Visual:** `assets/visuals/scroll-animation/17.jpg`
- **Stack:** GSAP, ScrollTrigger, Flip, Lenis, imagesLoaded
- **Techniques:** Lerp/smoothing, rAF loop, Touch/drag, Scroll-driven, Marquee/infinite, Easing curves, Custom cursor
- **Entry files:** `js/lenis.js` (1L), `index.html` (164L), `css/base.css` (403L), `js/index.js` (39L), `js/effect-4/expandImageEffect.js` (66L), `js/effect-2/expandImageEffect.js` (63L)
- **Timing:** durations -; eases ['sine.inOut', 'power1.inOut', 'sine']
- **ScrollTrigger:** `scrollTrigger: { trigger: this.wrapElement, start: 'top bottom', end: 'bottom top', scrub: true }` | `scrollTrigger: { trigger: this.textBlock, start: 'top bottom', end: 'bottom top', scrub: true }`
- **Events:** resize, wheel, touchstart, touchmove, touchend, scroll
- **CSS keyframes:** loaderAnim
- **Selectors:** `.type__expand-img`, `.anim`, `.type__expand--stack`, `.type__expand-img-inner`
- **Core snippet** (`js/lenis.js` L1):
```js
var t,e;t=this,e=function(){function t(t,e,i){return Math.max(t,Math.min(e,i))}class Animate{advance(e){if(!this.isRunning)return;let i=!1;if(this.lerp)this.value=(s=this.value,o=this.to,n=60*this.lerp,l=e,function(t,e,i){return(1-i)*t+i*e}(s,o,1-Math.exp(-n*l))),Math.round(this.value)===this.to&&(this.value=this.to,i=!0);else{this.currentTime+=e;const s=t(0,this.currentTime/this.duration,1);i=s>=1;const o=i?1:this.easing(s);this.value=this.from+(this.to-this.from)*o}var s,o,n,l;this.onUpdate?.(this.value,i),i&&this.stop()}stop(){this.isRunning=!1}fromTo(t,e,{lerp:i=.1,duration:s=1,easing:o=(t=>t),onStart:n,onUpdate:l}){this.from=this.value=t,this.to=e,this.lerp=i,this.duration=s,this.easing=o,this.currentTime=0,this.isRunning=!0,n?.(),this.onUpdate=l}}class Dimensions{constructor({wrapper:t,content:e,autoResize:i=!0,debounce:s=250}={}){this.wrapper=t,this.content=e,i&&(this.debouncedResize=function(t,e){let i;return function(){let s=arguments,o=this;clearTimeout(i),i=setTimeout((function(){t.apply(o,s)}),e)}}(this.resize,s),this.wrapper===window?window.addEventListener("resize",this.debouncedResize,!1):(this.wrapperResizeObserver=new ResizeObserver(this.debouncedResize),this.wrapperResizeObserver.observe(this.wrapper)),this.contentResizeObserver=new ResizeObserver(this.debouncedResize),this.contentResizeObserver.observe(this.content)),this.resize()}destroy(){this.wrapperResizeObserver?.disconnect(),this.contentResizeObserver?.disconnect(),window.removeEventListener("resize",this.debouncedResize,!1)}resize=()=>{this.onWrapperResize(),this.onContentResize()};onWrapperResize=()=>{this.wrapper===window?(this.width=window.innerWidth,this.height=window.innerHeight):(this.width=this.wrapper.clientWidth,this.height=this.wrapper.clientHeight)};onContentResize=()=>{this.wrapper===window?(this.scrollHeight=this.content.scrollHeight,this.scrollWidth=this.content.scrollWidth):(this.scrollHeight=this.wrapper.scrollHeight,this.scrollWidth=this.wrapper.scrollWidth)};get limit(){return{x:this.scrollWidth-this.width,y:this.scrollHeight-this.height}}}class Emitter{constructor(){this.events={}}emit(t,...e){let i=this.events[t]||[];for(let t=0,s=i.length;t<s;t++)i[t](...e)}on(t,e){return this.events[t]?.push(e)||(this.events[t]=[e]),()=>{this.events[t]=this.events[t]?.filter((t=>e!==t))}}off(t,e){this.events[t]=this.events[t]?.filter((t=>e!==t))}destroy(){this.events={}}}const e=100/6;class VirtualScroll{constructor(t,{wheelMultiplier:e=1,touchMultiplier:i=1}){this.element=t,this.wheelMultiplier=e,this.touchMultiplier=i,this.touchStart={x:null,y:null},this.emitter=new Emitter,window.addEventListener("resize",this.onWindowResize,!1),this.onWindowResize(),this.element.addEventListener("wheel",this.onWheel,{passive:!1}),this.element.addEventListener("touchstart",this.onTouchStart,{passive:!1}),this.element.addEventListener("touchmove",this.onTouchMove,{passive:!1}),this.element.addEventListener("touchend",this.onTouchEnd,{passive:!1})}on(t,e){return this.emitter.on(t,e)}destroy(){this.emitter.destroy(),window.removeEventListener("resize",this.onWindowResize,!1),this.element.removeEventListener("wheel",this.onWheel,{passive:!1}),this.element.removeEventListener("touchstart",this.onTouchStart,{passive:!1}),this.element.removeEventListener("touchmove",this.onTouchMove,{passive:!1}),this.element.removeEventListener("touchend",this.onTouchEnd,{passive:!1})}onTouchStart=t=>{const{clientX:e,clientY:i}=t.targetTouches?t.targetTouches[0]:t;this.touchStart.x=e,this.touchStart.y=i,this.lastDelta={x:0,y:0},this.emitter.emit("scroll",{deltaX:0,deltaY:0,event:t})};onTouchMove=t=>{const{clientX:e,clientY:i}=t.targetTouches?t.targetTouches[0]:t,s=-(e-this.touchStart.x)*this.touchMultiplier,o=-(i-this.touchStart.y)*this.touchMultiplier;this.touchStart.x=e,this.touchStart.y=i,this.lastDelta={x:s,y:o},this.emitter.emit("scroll",{deltaX:s,deltaY:o,event:t})};onTouchEnd=t=>{this.emitter.emit("scroll",{deltaX:this.lastDelta.x,deltaY:this.lastDelta.y,event:t})};onWheel=t=>{let{deltaX:i,deltaY:s,deltaMode:o}=t;i*=1===o?e:2===o?this.windowWidth:1,s*=1===o?e:2===o?this.windowHeight:1,i*=this.wheelMultiplier,s*=this.wheelMultiplier,this.emitter.emit("scroll",{deltaX:i,deltaY:s,event:t})};onWindowResize=()=>{this.windowWidth=window.innerWidth,this.windowHeight=window.innerHeight}}return class Lenis{constructor({wrapper:t=window,content:e=document.documentElement,wheelEventsTarget:i=t,eventsTarget:s=i,smoothWheel:o=!0,syncTouch:n=!1,syncTouchLerp:l=.075,touchInertiaMultiplier:r=35,duration:h,easing:a=(t=>Math.min(1,1.001-Math.pow(2,-10*t))),lerp:c=!h&&.1,infinite:d=!1,orientation:p="vertical",gestureOrientation:u="vertical",touchMultiplier:m=1,wheelMultiplier:g=1,autoResize:v=!0,__experimental__naiveDimensions:S=!1}={}){this.__isSmooth=!1,this.__isScrolling=!1,this.__isStopped=!1,this.__isLocked=!1,this.onVirtualScroll=({deltaX:t,deltaY:e,event:i})=>{if(i.ctrlKey)return;const s=i.type.includes("touch"),o=i.type.includes("wheel");if(this.options.syncTouch&&s&&"touchstart"===i.type&&!this.isStopped&&!this.isLocked)return void this.reset();const n=0===t&&0===e,l="vertical"===this.options.gestureOrientation&&0===e||"horizontal"===this.options.gestureOrientation&&0===t;if(n||l)return;let r=i.composedPath();if(r=r.slice(0,r.indexOf(this.rootElement)),r.find((t=>{var e,i,n,l,r;return(null===(e=t.hasAttribute)||void 0===e?void 0:e.call(t,"data-lenis-prevent"))||s&&(null===(i=t.hasAttribute)||void 0===i?void 0:i.call(t,"data-lenis-prevent-touch"))||o&&(null===(n=t.hasAttribute)||void 0===n?void 0:n.call(t,"data-lenis-prevent-wheel"))||(null===(l=t.classList)||void 0===l?void 0:l.contains("lenis"))&&!(null===(r=t.classList)||void 0===r?void 0:r.contains("lenis-stopped"))})))return;if(this.isStopped||this.isLocked)return void i.preventDefault();if(this.isSmooth=this.options.syncTouch&&s||this.options.smoothWheel&&o,!this.isSmooth)return this.isScrolling=!1,void this.animate.stop();i.preventDefault();let h=e;"both"===this.options.gestureOrientation?h=Math.abs(e)>Math.abs(t)?e:t:"horizontal"===this.options.gestureOrientation&&(h=t);const a=s&&this.options.syncTouch,c=s&&"touchend"===i.type&&Math.abs(h)>5;c&&(h=this.velocity*this.options.touchInertiaMultiplier),this.scrollTo(this.targetScroll+h,Object.assign({programmatic:!1},a?{lerp:c?this.options.syncTouchLerp:1}:{lerp:this.options.lerp,duration:this.options.duration,easing:this.options.easing}))},this.onNativeScroll=()=>{if(!this.__preventNextScrollEvent&&!this.isScrolling){const t=this.animatedScroll;this.animatedScroll=this.targetScroll=this.actualScroll,this.velocity=0,this.direction=Math.sign(this.animatedScroll-t),this.emit()}},window.lenisVersion="1.0.42",t!==document.documentElement&&t!==document.body||(t=window),this.options={wrapper:t,content:e,wheelEventsTarget:i,eventsTarget:s,smoothWheel:o,syncTouch:n,syncTouchLerp:l,touchInertiaMultiplier:r,duration:h,easing:a,lerp:c,infinite:d,gestureOrientation:u,orientation:p,touchMultiplier:m,wheelMultiplier:g,autoResize:v,__experimental__naiveDimensions:S},this.animate=new Animate,this.emitter=new Emitter,this.dimensions=new Dimensions({wrapper:t,content:e,autoResize:v}),this.toggleClassName("lenis",!0),this.velocity=0,this.isLocked=!1,this.isStopped=!1,this.isSmooth=n||o,this.isScrolling=!1,this.targetScroll=this.animatedScroll=this.actualScroll,this.options.wrapper.addEventListener("scroll",this.onNativeScroll,!1),this.virtualScroll=new VirtualScroll(s,{touchMultiplier:m,wheelMultiplier:g}),this.virtualScroll.on("scroll",this.onVirtualScroll)}destroy(){this.emitter.destroy(),this.options.wrapper.removeEventListener("scroll",this.onNativeScroll,!1),this.virtualScroll.destroy(),this.dimensions.destroy(),this.toggleClassName("lenis",!1),this.toggleClassName("lenis-smooth",!1),this.toggleClassName("lenis-scrolling",!1),this.toggleClassName("lenis-stopped",!1),this.toggleClassName("lenis-locked",!1)}on(t,e){return this.emitter.on(t,e)}off(t,e){return this.emitter.off(t,e)}setScroll(t){this.isHorizontal?this.rootElement.scrollLeft=t:this.rootElement.scrollTop=t}resize(){this.dimensions.resize()}emit(){this.emitter.emit("scroll",this)}reset(){this.isLocked=!1,this.isScrolling=!1,this.animatedScroll=this.targetScroll=this.actualScroll,this.velocity=0,this.animate.stop()}start(){this.isStopped&&(this.isStopped=!1,this.reset())}stop(){this.isStopped||(this.isStopped=!0,this.animate.stop(),this.reset())}raf(t){const e=t-(this.time||t);this.time=t,this.animate.advance(.001*e)}scrollTo(e,{offset:i=0,immediate:s=!1,lock:o=!1,duration:n=this.options.duration,easing:l=this.options.easing,lerp:r=!n&&this.options.lerp,onComplete:h,force:a=!1,programmatic:c=!0}={}){if(!this.isStopped&&!this.isLocked||a){if(["top","left","start"].includes(e))e=0;else if(["bottom","right","end"].includes(e))e=this.limit;else{let t;if("string"==typeof e?t=document.querySelector(e):(null==e?void 0:e.nodeType)&&(t=e),t){if(this.options.wrapper!==window){const t=this.options.wrapper.getBoundingClientRect();i-=this.isHorizontal?t.left:t.top}const s=t.getBoundingClientRect();e=(this.isHorizontal?s.left:s.top)+this.animatedScroll}}if("number"==typeof e){if(e+=i,e=Math.round(e),this.options.infinite?c&&(this.targetScroll=this.animatedScroll=this.scroll):e=t(0,e,this.limit),s)return this.animatedScroll=this.targetScroll=e,this.setScroll(this.scroll),this.reset(),void(null==h||h(this));if(!c){if(e===this.targetScroll)return;this.targetScroll=e}this.animate.fromTo(this.animatedScroll,e,{duration:n,easing:l,lerp:r,onStart:()=>{o&&(this.isLocked=!0),this.isScrolling=!0},onUpdate:(t,e)=>{this.isScrolling=!0,this.velocity=t-this.animatedScroll,this.direction=Math.sign(this.velocity),this.animatedScroll=t,this.setScroll(this.scroll),c&&(this.targetScroll=t),e||this.emit(),e&&(this.reset(),this.emit(),null==h||h(this),this.__preventNextScrollEvent=!0,requestAnimationFrame((()=>{delete this.__preventNextScrollEvent})))}})}}}get rootElement(){return this.options.wrapper===window?document.documentElement:this.options.wrapper}get limit(){return this.options.__experimental__naiveDimensions?this.isHorizontal?this.rootElement.scrollWidth-this.rootElement.clientWidth:this.rootElement.scrollHeight-this.rootElement.clientHeight:this.dimensions.limit[this.isHorizontal?"x":"y"]}get isHorizontal(){return"horizontal"===this.options.orientation}get actualScroll(){return this.isHorizontal?this.rootElement.scrollLeft:this.rootElement.scrollTop}get scroll(){return this.options.infinite?(t=this.animatedScroll,e=this.limit,(t%e+e)%e):this.animatedScroll;var t,e}get progress(){return 0===this.limit?1:this.scroll/this.limit}get isSmooth(){return this.__isSmooth}set isSmooth(t){this.__isSmooth!==t&&(this.__isSmooth=t,this.toggleClassName("lenis-smooth",t))}get isScrolling(){return this.__isScrolling}set isScrolling(t){this.__isScrolling!==t&&(this.__isScrolling=t,this.toggleClassName("lenis-scrolling",t))}get isStopped(){return this.__isStopped}set isStopped(t){this.__isStopped!==t&&(this.__isStopped=t,this.toggleClassName("lenis-stopped",t))}get isLocked(){return this.__isLocked}set isLocked(t){this.__isLocked!==t&&(this.__isLocked=t,this.toggleClassName("lenis-locked",t))}get className(){let t="lenis";return this.isStopped&&(t+=" lenis-stopped"),this.isLocked&&(t+=" lenis-locked"),this.isScrolling&&(t+=" lenis-scrolling"),this.isSmooth&&(t+=" lenis-smooth"),t}toggleClassName(t,e){this.rootElement.classList.toggle(t,e),this.emitter.emit("className change",this)}}},"object"==typeof exports&&"undefined"!=typeof module?module.exports=e():"function"==typeof define&&define.amd?define(e):(t="undefined"!=typeof globalThis?globalThis:t||self).Lenis=e();
```

### scroll-animation/18 — 3D Stack Motion Effect
- **Folder:** `3DStackMotion-main` · **LOC:** 1222 · **Visual:** `assets/visuals/scroll-animation/18.jpg`
- **Stack:** GSAP, ScrollTrigger, Lenis, imagesLoaded
- **Techniques:** Lerp/smoothing, rAF loop, Touch/drag, Scroll-driven, Perspective 3D (CSS), Marquee/infinite, Timeline sequencing, Stagger, Easing curves, Custom cursor
- **Entry files:** `index.html` (374L), `js/lenis.js` (2L), `css/base.css` (500L), `js/effect-1/stackMotionEffect.js` (87L), `js/effect-3/stackMotionEffect.js` (77L), `js/effect-2/stackMotionEffect.js` (75L)
- **Timing:** durations -; eases ['power1', 'sine.inOut', 'power1.in']
- **ScrollTrigger:** `scrollTrigger: { trigger: this.wrapElement, start: 'top center', end: '+=150%', scrub: true, onEnter: () => gsap.set(this.contentElement, {opacity: 1}` | `scrollTrigger: { trigger: this.wrapElement, start: 'top center', end: '+=150%', scrub: true, onEnter: () => gsap.set(this.contentElement, {opacity: 1}`
- **Events:** resize, wheel, mousewheel, touchstart, touchmove, MSPointerDown
- **CSS keyframes:** loaderAnim, pulse
- **Selectors:** `.content`, `.card`, `[data-stack-1]`, `[data-stack-2]`, `[data-stack-3]`, `.intro .card`
- **Core snippet** (`js/effect-3/stackMotionEffect.js` L41):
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
        onEnter: () => gsap.set(this.contentElement, {opacity: 1}),
        onEnterBack: () => gsap.set(this.contentElement, {opacity: 1}),
        onLeave: () => gsap.set(this.contentElement, {opacity: 0}),
        onLeaveBack: () => gsap.set(this.contentElement, {opacity: 0}),
```

### scroll-animation/19 — Connected Grid Layout Animation | Demo 3
- **Folder:** `ConnectedGrid-main` · **LOC:** 1197 · **Visual:** `assets/visuals/scroll-animation/19.jpg`
- **Stack:** GSAP, ScrollTrigger, Lenis, imagesLoaded
- **Techniques:** Lerp/smoothing, rAF loop, Scroll-driven, Perspective 3D (CSS), Marquee/infinite, Timeline sequencing, Custom cursor
- **Entry files:** `index4.html` (131L), `index2.html` (119L), `index.html` (119L), `index3.html` (119L), `css/base.css` (305L), `js/index2.js` (94L)
- **Timing:** durations ['1']; eases ['power1', 'none', 'power3', 'power4', 'power2']
- **ScrollTrigger:** `scrollTrigger: { trigger: item, start: 'top bottom-=15%', end: '+=50%', scrub: true }` | `scrollTrigger: { trigger: item, start: 'top bottom', end: '+=100%', scrub: true }`
- **CSS keyframes:** loaderAnim
- **Selectors:** `.grid`, `.grid__item`, `.grid__item-img`, `.grid__item-caption`, `.grid__item-img-inner`
- **Core snippet** (`js/index2.js` L16):
```js
	// Instantiate the Lenis object with specified properties
	lenis = new Lenis({
		lerp: 0.15, // Lower values create a smoother scroll effect
		smoothWheel: true // Enables smooth scrolling for mouse wheel events
	});

	// Update ScrollTrigger each time the user scrolls
	lenis.on('scroll', () => ScrollTrigger.update());

	// Define a function to run at each animation frame
	const scrollFn = (time) => {
		lenis.raf(time); // Run Lenis' requestAnimationFrame method
		requestAnimationFrame(scrollFn); // Recursively call scrollFn on each frame
	};
```

### scroll-animation/20 — Infinite Loop Scrolling
- **Folder:** `LoopScrolling-main` · **LOC:** 420 · **Visual:** `assets/visuals/scroll-animation/20.jpg`
- **Stack:** GSAP, ScrollTrigger, Lenis, imagesLoaded
- **Techniques:** rAF loop, Scroll-driven, Marquee/infinite, Timeline sequencing, Custom cursor
- **Entry files:** `css/base.css` (241L), `index.html` (51L), `js/index.js` (128L)
- **Timing:** durations -; eases ['none']
- **ScrollTrigger:** `scrollTrigger: { trigger: middleItem, start: 'top bottom', end: 'center center', scrub: true, onEnter: () => gsap.set(middleItem, {transformOrigin: '50% 0%'}`
- **Events:** resize
- **CSS keyframes:** loaderAnim
- **Selectors:** `.grid__item`, `.grid`
- **Core snippet** (`js/index.js` L86):
```js
            trigger: middleItem,
            start: 'top bottom',
            end: 'center center',
            scrub: true,
            onEnter: () => gsap.set(middleItem, {transformOrigin: '50% 0%'}),
            onEnterBack: () => gsap.set(middleItem, {transformOrigin: '50% 0%'}),
            onLeave: () => gsap.set(middleItem, {transformOrigin: '50% 100%'}),
            onLeaveBack: () => gsap.set(middleItem, {transformOrigin: '50% 100%'}),
        },
    });

    st = gsap.timeline()
    .to(middleItem, {
        ease: 'none',
```

### scroll-animation/21 — On-Scroll Image Layout Animations
- **Folder:** `ScrollBasedLayoutAnimations-main` · **LOC:** 1230 · **Visual:** `assets/visuals/scroll-animation/21.jpg`
- **Stack:** GSAP, ScrollTrigger, Flip, Lenis, imagesLoaded
- **Techniques:** Lerp/smoothing, rAF loop, Scroll-driven, Marquee/infinite, Stagger, Custom cursor
- **Entry files:** `index.html` (262L), `css/base.css` (837L), `js/index.js` (121L), `js/utils.js` (10L)
- **Timing:** durations -; eases ['none']
- **ScrollTrigger:** `scrollTrigger: { start: 'center center', end: '+=300%', }` | `scrollTrigger: { trigger: galleryEl, start: settings.scrollTrigger.start, end: settings.scrollTrigger.end, pin: galleryEl.parentNode, scrub: true, }`
- **CSS keyframes:** loaderAnim
- **Selectors:** `.caption`, `.gallery__item`
- **Core snippet** (`js/index.js` L6):
```js

// Function to initialize Lenis for smooth scrolling
const initSmoothScrolling = () => {
	// Instantiate the Lenis object with specified properties
	lenis = new Lenis({
		lerp: 0.1, // Lower values create a smoother scroll effect
		smoothWheel: true // Enables smooth scrolling for mouse wheel events
	});

	// Update ScrollTrigger each time the user scrolls
	lenis.on('scroll', () => ScrollTrigger.update());

	// Define a function to run at each animation frame
	const scrollFn = (time) => {
```

### scroll-animation/22 — On-Scroll Pixelated Image Loading Effect
- **Folder:** `ImagePixelLoading-main` · **LOC:** 612 · **Visual:** `assets/visuals/scroll-animation/22.jpg`
- **Stack:** GSAP, ScrollTrigger, Lenis, Canvas2D, imagesLoaded
- **Techniques:** Lerp/smoothing, rAF loop, Scroll-driven, Marquee/infinite, Timeline sequencing, Canvas drawing, Custom cursor
- **Entry files:** `index.html` (98L), `js/content.js` (202L), `css/base.css` (271L), `js/index.js` (31L), `js/utils.js` (10L)
- **Timing:** durations -; eases ['none']
- **ScrollTrigger:** `ScrollTrigger.create({ trigger: this.DOM.el, start: 'top+=20% bottom', onEnter: () => { this.animatePixels(); }` | `scrollTrigger: { trigger: this.DOM.el, start: 'top bottom', end: 'bottom top', scrub: true }`
- **Events:** resize
- **CSS keyframes:** loaderAnim
- **Selectors:** `.canvas-wrap`, `.content__inner`, `.content`
- **Core snippet** (`js/index.js` L6):
```js
const initSmoothScrolling = () => {
	// Smooth scrolling initialization (using Lenis https://github.com/studio-freight/lenis)
	lenis = new Lenis({
		lerp: 0.1,
		smoothWheel: true,
		orientation: 'vertical',
	});
    
    lenis.on('scroll', () => ScrollTrigger.update());
	
    const scrollFn = () => {
		lenis.raf();
		requestAnimationFrame(scrollFn);
	};
```

### scroll-animation/23 — Text Repetition Scroll Effect | Demo 3
- **Folder:** `TextRepetitionEffect-main` · **LOC:** 1388 · **Visual:** `assets/visuals/scroll-animation/23.jpg`
- **Stack:** GSAP
- **Techniques:** rAF loop, Scroll-driven, Marquee/infinite, Timeline sequencing, Custom cursor
- **Entry files:** `css/base.css` (313L), `index5.html` (50L), `index2.html` (51L), `index.html` (51L), `index3.html` (50L), `index4.html` (48L)
- **Timing:** durations ['1']; eases ['none', 'sine.inOut', 'power1']
- **Events:** resize
- **CSS keyframes:** loaderAnim
- **Selectors:** `span`, `[data-text-rep]`
- **Core snippet** (`js/demo3/repeatTextScrollFx.js` L71):
```js
    setBoundaries() {
        // Set up the margin top and padding bottom values
        const paddingBottomMarginTop = getHeight(this.DOM.el) * Math.floor(this.totalWords/2) * this.tyIncrement/100;
		gsap.set(this.DOM.el, {
			marginTop: paddingBottomMarginTop,
			paddingBottom: paddingBottomMarginTop
		});
    }
    /**
     * gsap animation timeline
	 * translates the text spans when the element enters the viewport
     */
    createScrollTimeline() {
        this.scrollTimeline = gsap.timeline({paused: true})
```

### scroll-animation/24 — animated-continuous-sections-with-gsap-observer
- **Folder:** `animated-continuous-sections-with-gsap-observer` · **LOC:** 243 · **Visual:** `assets/visuals/scroll-animation/24.jpg`
- **Stack:** GSAP, SplitText
- **Techniques:** Text splitting, Timeline sequencing, Stagger, Easing curves
- **Entry files:** `src/script.js` (67L), `src/style.scss` (122L), `src/index.html` (54L)
- **Timing:** durations ['1.25', '1']; eases ['power1.inOut', 'power2']
- **Selectors:** `section`, `.bg`
- **Core snippet** (`src/script.js` L21):
```js
      tl = gsap.timeline({
        defaults: { duration: 1.25, ease: "power1.inOut" },
        onComplete: () => animating = false
      });
  if (currentIndex >= 0) {
    // The first time this function runs, current is -1
    gsap.set(sections[currentIndex], { zIndex: 0 });
    tl.to(images[currentIndex], { yPercent: -15 * dFactor })
      .set(sections[currentIndex], { autoAlpha: 0 });
  }
  gsap.set(sections[index], { autoAlpha: 1, zIndex: 1 });
  tl.fromTo([outerWrappers[index], innerWrappers[index]], { 
      yPercent: i => i ? -100 * dFactor : 100 * dFactor
    }, { 
```

### scroll-animation/25 — Background Shift with CSS Blend Modes | Demo 3
- **Folder:** `BackgroundShift-main` · **LOC:** 1089 · **Visual:** `assets/visuals/scroll-animation/25.jpg`
- **Stack:** GSAP, Locomotive Scroll, imagesLoaded
- **Techniques:** Blend modes, Marquee/infinite, Custom cursor
- **Entry files:** `css/base.css` (656L), `index2.html` (112L), `index.html` (108L), `index3.html` (107L), `js/index.js` (60L), `js/utils.js` (46L)
- **Events:** resize
- **CSS keyframes:** loaderAnim
- **Selectors:** `.shift`, `.shift__layer-inner`, `#trigger`, `[data-scroll-container]`
- **Core snippet** (`css/base.css` L61):
```css
	left: 50%;
	width: 60px;
	height: 60px;
	margin: -30px 0 0 -30px;
	border-radius: 50%;
	opacity: 0.4;
	background: #000;
	animation: loaderAnim 0.7s linear infinite alternate forwards;

}

@keyframes loaderAnim {
	to {
		opacity: 1;
```

### scroll-animation/26 — 3D Folded Layout | Demo 3
- **Folder:** `FoldingDOM-master` · **LOC:** 2374 · **Visual:** `assets/visuals/scroll-animation/26.jpg`
- **Stack:** imagesLoaded
- **Techniques:** Lerp/smoothing, rAF loop, Mouse tracking, Touch/drag, Perspective 3D (CSS), Marquee/infinite, Custom cursor
- **Entry files:** `js/follow.js` (296L), `index.html` (151L), `index4.html` (124L), `js/split.js` (174L), `js/horizontal.js` (169L), `index2.html` (107L)
- **Events:** click, mousemove, touchmove, mousedown, mouseup, mouseout
- **CSS keyframes:** loaderAnim
- **Selectors:** `base-content`, `btn-debug`, `.content__img`, `fold-effect`, `folds`, `fold-center`
- **Core snippet** (`js/follow.js` L16):
```js
      x: 0,
      y: 0
    },
    follower: {
      x: 0,
      y: 0
    },
    followerVelocity: {
      x: 0,
      y: 0
    }
  };

  function lerp(current, target, speed = 0.1, limit = 0.001) {
```

### scroll-animation/27 — Animating SVG Text on a Path
- **Folder:** `AnimateSVGTextPath-master` · **LOC:** 743 · **Visual:** `assets/visuals/scroll-animation/27.jpg`
- **Stack:** imagesLoaded
- **Techniques:** Lerp/smoothing, rAF loop, Scroll-driven, SVG filter, SVG path draw, Marquee/infinite, Image distortion/displacement
- **Entry files:** `index.html` (246L), `js/textOnPath.js` (133L), `css/base.css` (314L), `js/index.js` (29L), `js/mathUtils.js` (10L), `js/winsize.js` (11L)
- **Events:** resize
- **CSS keyframes:** loaderAnim
- **Selectors:** `text`, `textPath`, `path`, `.grid__item-img, .bigimg`, `svg.svgtext`
- **Core snippet** (`js/textOnPath.js` L81):
```js
        this.DOM.textPath.setAttribute('startOffset', this.startOffset.value);
    }
    update() {
        // Calculate and set the interpolated startOffset value
        const currentOffset = this.computeOffset();
        this.startOffset.value = !this.entered ? currentOffset : lerp(this.startOffset.value, currentOffset, this.startOffset.amt);
        this.updateTextPathOffset();
        
        // SVG Filter related:
        // The current scroll value
        const currentScroll = window.pageYOffset;
        // Interpolated scroll value
        this.scroll.value = !this.entered ? currentScroll : lerp(this.scroll.value, currentScroll, this.scroll.amt);
        // Distance between the current and interpolated scroll value
```

### scroll-animation/28 — Fullscreen Scrolling Slideshow
- **Folder:** `FullscreenScroll-main` · **LOC:** 889 · **Visual:** `assets/visuals/scroll-animation/28.jpg`
- **Stack:** GSAP, SplitType/Splitting, imagesLoaded
- **Techniques:** Lerp/smoothing, rAF loop, Mouse tracking, Text splitting, Marquee/infinite, Timeline sequencing, Stagger, Easing curves, Custom cursor
- **Entry files:** `js/index.js` (298L), `css/base.css` (338L), `index.html` (95L), `js/cursor.js` (86L), `js/slide.js` (36L), `js/utils.js` (36L)
- **Timing:** durations ['1.6', '0.1']; eases ['power3.inOut', 'expo', 'power2.inOut']
- **Events:** click, mousemove
- **CSS keyframes:** loaderAnim
- **Selectors:** `.word > .char, .whitespace`, `.slide`, `.cursor`, `.frame__back`, `.frame__nav > .frame__nav-button`, `.cursor__text`
- **Core snippet** (`js/index.js` L231):
```js
        .addLabel('start', 0)
        .to(slide.DOM.img, {
            yPercent: 0
        }, 'start')
        .to(slide.DOM.imgInner, {
            yPercent: 0,
            scaleY: 1
        }, 'start');
    }
    else {
        gsap.set(slide.DOM.img, {
            yPercent: 0
        });
        gsap.set(slide.DOM.imgInner, {
```

### scroll-animation/29 — gsap-pinned-image-mask-reveal-on-scroll
- **Folder:** `gsap-pinned-image-mask-reveal-on-scroll` · **LOC:** 371 · **Visual:** `assets/visuals/scroll-animation/29.jpg`
- **Stack:** GSAP, ScrollTrigger, Lenis
- **Techniques:** rAF loop, Scroll-driven, clip-path, Timeline sequencing, Easing curves
- **Entry files:** `index.html` (73L), `script.js` (155L), `style.css` (143L)
- **Timing:** durations ['1.5', '1.2', '5']; eases ['none', 'power2.inOut']
- **ScrollTrigger:** `scrollTrigger: { trigger: ".arch", start: "top top", end: "bottom bottom", pin: ".arch__right", scrub: true }` | `scrollTrigger: { trigger: image, start: "top-=70% top+=50%", end: "bottom+=200% bottom", scrub: true }`
- **Events:** resize
- **Selectors:** `.arch__right .img-wrapper`
- **Core snippet** (`script.js` L66):
```js
ScrollTrigger.matchMedia({
  "(min-width: 769px)": function () {
    const mainTimeline = gsap.timeline({
      scrollTrigger: {
        trigger: ".arch",
        start: "top top",
        end: "bottom bottom",
        pin: ".arch__right",
        scrub: true
      }
    });

    gsap.set(imgs, {
      clipPath: "inset(0)",
```

### scroll-animation/30 — One Element Scroll
- **Folder:** `OneElementScroll-main` · **LOC:** 796 · **Visual:** `assets/visuals/scroll-animation/30.jpg`
- **Stack:** GSAP, ScrollTrigger, Flip, Lenis, imagesLoaded
- **Techniques:** Lerp/smoothing, rAF loop, Scroll-driven, Blend modes, Marquee/infinite, Timeline sequencing, Stagger, Custom cursor
- **Entry files:** `css/base.css` (441L), `js/index.js` (197L), `index.html` (121L), `js/smoothscroll.js` (20L), `js/utils.js` (17L)
- **Timing:** durations ['1']; eases ['sine', 'sine.inOut']
- **ScrollTrigger:** `scrollTrigger: { trigger: image, start: 'top bottom', // Start animation when element enters viewport end: '+=45%', // End animation after 45% of the viewport scrub: true, }` | `scrollTrigger: { trigger: parentElement, start: 'clamp(top bottom)', // Start when parent enters viewport end: 'clamp(bottom top)', // End when parent leaves viewport scrub: true, }`
- **Events:** resize
- **CSS keyframes:** loaderAnim
- **Selectors:** `.one`, `[data-step]`, `.content__title > span`, `.content--lines .content__img:not([data-step]), .content--grid .content__img:not([data-step])`, `.content__text`, `.content--column .content__img:not([data-step])`
- **Core snippet** (`js/smoothscroll.js` L1):
```js
// Initializes smooth scrolling with Lenis and integrates it with GSAP's ScrollTrigger.
// Function to set up smooth scrolling.
const initSmoothScrolling = () => {
  // Initialize Lenis for smooth scroll effects. Lerp value controls the smoothness.
  const lenis = new Lenis({ lerp: 0.1 });
  
  // Sync ScrollTrigger with Lenis' scroll updates.
  lenis.on('scroll', ScrollTrigger.update);
  
  // Ensure GSAP animations are in sync with Lenis' scroll frame updates.
  gsap.ticker.add(time => {
      lenis.raf(time * 1000); // Convert GSAP's time to milliseconds for Lenis.
  });
  
```

### scroll-animation/31 — Dual Wave Text Animation
- **Folder:** `tutorial-text-animation-main` · **LOC:** 879 · **Visual:** `assets/visuals/scroll-animation/31.jpg`
- **README:** # Dual-Wave Scroll Text Animation _Wave text animations across dual columns with scroll-driven sine wave mathematics and synchronized image updates._ [Article on Codrops](https://tympanus.net/codrops/?p=106674) [Demo](https://tympanus.net/Tutorials/DualWaveTextAnimation/)
- **Stack:** GSAP, ScrollTrigger, Lenis, Vite
- **Techniques:** Scroll-driven, Marquee/infinite, Easing curves, Custom cursor
- **Entry files:** `index.html` (207L), `src/dual-wave/DualWaveAnimation.js` (245L), `css/base.css` (200L), `src/utils.js` (74L), `README.md` (43L), `src/dual-wave/style.css` (73L)
- **Timing:** durations ['0.6']; eases ['power4.out']
- **ScrollTrigger:** `ScrollTrigger.create({ trigger: this.wrapper, start: "top bottom", end: "bottom top", onUpdate: (self) => this.handleScroll(self), }`
- **Events:** resize
- **CSS keyframes:** loaderAnim
- **Selectors:** `.animated-text`, `.wave-column-left`, `.wave-column-right`, `.image-thumbnail`, `[data-image]`, `img`
- **Core snippet** (`src/dual-wave/DualWaveAnimation.js` L106):
```js
      const startX = (range.minX + initialProgress * rangeSize) * multiplier;

      gsap.set(text, { x: startX });
    });
  }

  setupScrollTrigger() {
    this.scrollTrigger = ScrollTrigger.create({
      trigger: this.wrapper,
      start: "top bottom",
      end: "bottom top",
      onUpdate: (self) => this.handleScroll(self),
    });
  }
```

### scroll-animation/32 — Component Demo
- **Folder:** `files` · **LOC:** 448 · **Visual:** `assets/visuals/scroll-animation/32.jpg`
- **Stack:** GSAP, ScrollTrigger, Flip
- **Techniques:** Scroll-driven, Sticky/pin, Marquee/infinite
- **Entry files:** `script.js` (166L), `index.html` (91L), `style.css` (191L)
- **Timing:** durations ['1']; eases ['none']
- **ScrollTrigger:** `ScrollTrigger.create({ trigger: ".horizontal-scroll", start: "top top", end: () => `+=${window.innerHeight * 5}` | `ScrollTrigger.create({ trigger: ".marquee", start: "top top", onEnter: createPinnedMarqueeImgClone, onEnterBack: createPinnedMarqueeImgClone, onLeaveBack: removePinnedMarqueeImgClone, }`
- **Events:** DOMContentLoaded
- **Selectors:** `.marquee-img.pin img`
- **Core snippet** (`script.js` L151):
```js
        gsap.set(".horizontal-scroll-wrapper", {
          x: `${-66.67 * horizontalProgress}%`,
        })

        const imageTranslateX = -((66.67 / 100) * 3 * horizontalProgress) * 100
        gsap.set(pinnedMarqueeImgClone, { x: `${imageTranslateX}%` })
      }

      if (progress > 0.95) {
        if (flipAnimation) flipAnimation.progress(1)
        gsap.set(pinnedMarqueeImgClone, { x: "-200%" })
        gsap.set(".horizontal-scroll-wrapper", { x: "-66.67%" })
      }
    },
```

### scroll-animation/33 — Component Demo
- **Folder:** `files` · **LOC:** 251 · **Visual:** `assets/visuals/scroll-animation/33.jpg`
- **Stack:** GSAP, ScrollTrigger
- **Techniques:** Scroll-driven, SVG path draw
- **Entry files:** `index.html` (83L), `style.css` (145L), `script.js` (23L)
- **Timing:** durations -; eases ['none']
- **ScrollTrigger:** `scrollTrigger: { trigger: '.spotlight', start: 'top top', end: 'bottom bottom', scrub: true, }`
- **Events:** DOMContentLoaded
- **Selectors:** `stroke-path`
- **Core snippet** (`script.js` L1):
```js

gsap.registerPlugin(ScrollTrigger)

document.addEventListener('DOMContentLoaded', () => {
	const path = document.getElementById('stroke-path')
	if (!path) return

	const pathLength = path.getTotalLength()

	path.style.strokeDasharray = pathLength
	path.style.strokeDashoffset = pathLength

	gsap.to(path, {
		strokeDashoffset: 0,
```

### scroll-animation/34 — ANIMMASTER
- **Folder:** `dist` · **LOC:** 230 · **Visual:** `assets/visuals/scroll-animation/34.jpg`
- **Stack:** GSAP, ScrollTrigger, Lenis
- **Techniques:** rAF loop, Scroll-driven, Sticky/pin, Perspective 3D (CSS)
- **Entry files:** `script.js` (60L), `styles.css` (118L), `index.html` (52L)
- **ScrollTrigger:** `ScrollTrigger.create({ trigger: ".hero", start: "top top", end: `+=${window.innerHeight * 3}`
- **Events:** DOMContentLoaded
- **Selectors:** `.window-container`, `.sky-container`, `.hero-copy`, `.hero-header`
- **Core snippet** (`script.js` L1):
```js
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import Lenis from "lenis";

gsap.registerPlugin(ScrollTrigger);

document.addEventListener("DOMContentLoaded", () => {
  const lenis = new Lenis();
  lenis.on("scroll", ScrollTrigger.update);
  gsap.ticker.add((time) => {
    lenis.raf(time * 1000);
  });
  gsap.ticker.lagSmoothing(0);

```

### scroll-animation/35 — Component Demo
- **Folder:** `files` · **LOC:** 463 · **Visual:** `assets/visuals/scroll-animation/35.jpg`
- **Stack:** GSAP, ScrollTrigger
- **Techniques:** Scroll-driven, Sticky/pin, Stagger
- **Entry files:** `script.js` (277L), `index.html` (66L), `style.css` (120L)
- **ScrollTrigger:** `ScrollTrigger.create({ trigger: '.hero', start: 'top top', end: `+=${window.innerHeight * 8}`
- **Events:** DOMContentLoaded
- **Selectors:** `.animated-icons`, `.animated-icon`, `.text-segment`, `.placeholder-icon`, `.hero-header`, `.hero`
- **Core snippet** (`script.js` L46):
```js
				const containerMoveY = -window.innerHeight * 0.3 * moveProgress

				if (progress <= 0.15) {
					const headerProgress = progress / 0.15
					const headerMoveY = -50 * headerProgress
					const headerOpacity = 1 - headerProgress

					gsap.set(heroHeader, {
						transform: `translate(-50%, calc(-50% + ${headerMoveY}px))`,
						opacity: headerOpacity,
					})
				} else {
					gsap.set(heroHeader, {
						transform: `translate(-50%, calc(-50% + -50px))`,
```

### scroll-animation/36 — ingamana-scroll-animation-nextjs
- **Folder:** `ingamana-scroll-animation-nextjs` · **LOC:** 317 · **Visual:** `assets/visuals/scroll-animation/36.jpg`
- **README:** This is a [Next.js](https://nextjs.org) project bootstrapped with [`create-next-app`](https://nextjs.org/docs/app/api-reference/cli/create-next-app). ## Getting Started First, run the development server: ```bash
- **Stack:** GSAP, Lenis, React
- **Techniques:** rAF loop, Scroll-driven
- **Entry files:** `src/components/Projects/Projects.jsx` (127L), `README.md` (36L), `src/app/globals.css` (77L), `src/components/Projects/projects.js` (18L), `src/app/page.js` (38L), `src/app/layout.js` (14L)
- **Events:** resize
- **Core snippet** (`src/components/Projects/Projects.jsx` L106):
```js
          key={rowIndex}
          className="projects-row"
          ref={(el) => {
            if (el) rowsRef.current[rowIndex] = el;
          }}
        >
          {rowProjects.map((project, colIndex) => (
            <div key={colIndex} className="project">
              <div className="project-img">
                <img src={project.img} alt={project.name} />
              </div>
              <div className="project-info">
                <p>{project.name}</p>
                <p>{project.year}</p>
```

### scroll-animation/37 — ASCII Image Reveal Effect
- **Folder:** `ascii-image-reveal-effect` · **LOC:** 364 · **Visual:** `assets/visuals/scroll-animation/37.jpg`
- **Stack:** Canvas2D
- **Techniques:** Text splitting, Stagger, Canvas drawing
- **Entry files:** `script.js` (209L), `styles.css` (126L), `index.html` (29L)
- **Events:** load
- **Selectors:** `img.ascii-reveal`
- **Core snippet** (`script.js` L156):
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

### scroll-animation/38 — MaximaTherapy Sticky Cards
- **Folder:** `maximatherapy-sticky-cards` · **LOC:** 384 · **Visual:** `assets/visuals/scroll-animation/38.jpg`
- **Stack:** GSAP, ScrollTrigger, Lenis
- **Techniques:** rAF loop, Scroll-driven, Sticky/pin, Perspective 3D (CSS), Marquee/infinite
- **Entry files:** `script.js` (126L), `styles.css` (182L), `index.html` (76L)
- **Timing:** durations ['1']; eases ['elastic.out(1,0.5)']
- **ScrollTrigger:** `ScrollTrigger.create({ trigger: ".hero", start: "top top", end: `+=${totalScroll}`
- **Selectors:** `.card`, `.card-front`, `.card-back`, `.hero-content`
- **Core snippet** (`script.js` L1):
```js
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import Lenis from "lenis";

gsap.registerPlugin(ScrollTrigger);

const lenis = new Lenis();
lenis.on("scroll", ScrollTrigger.update);
gsap.ticker.add((time) => lenis.raf(time * 1000));
gsap.ticker.lagSmoothing(0);

const stickyCards = document.querySelectorAll(".card");
const frontStickyCard = document.querySelector(".card-front");
const backStickyCards = document.querySelectorAll(".card-back");
```

### scroll-animation/39 — Component Demo
- **Folder:** `files` · **LOC:** 431 · **Visual:** `assets/visuals/scroll-animation/39.jpg`
- **Stack:** GSAP, ScrollTrigger
- **Techniques:** Scroll-driven, Sticky/pin
- **Entry files:** `script.js` (144L), `index.html` (109L), `style.css` (178L)
- **ScrollTrigger:** `ScrollTrigger.create({ trigger: '.spotlight', start: 'top top', end: `+=${window.innerHeight * 3}`
- **Events:** DOMContentLoaded, resize
- **Selectors:** `.feature`, `.feature-bg`
- **Core snippet** (`script.js` L91):
```js
				if (progress <= 0.1) {
					gsap.set('.feature-content', {
						opacity: 1 - progress / 0.1,
					})
				} else {
					gsap.set('.feature-content', { opacity: 0 })
				}
			}

			gsap.set('.features', {
				opacity: progress >= 0.5 ? 0 : 1,
			})

			gsap.set('.search-bar', {
```

### scroll-animation/40 — Component Demo
- **Folder:** `files` · **LOC:** 427 · **Visual:** `assets/visuals/scroll-animation/40.jpg`
- **Stack:** GSAP, ScrollTrigger, Flip
- **Techniques:** Scroll-driven, Sticky/pin, Perspective 3D (CSS), Stagger, Easing curves
- **Entry files:** `script.js` (161L), `style.css` (193L), `index.html` (73L)
- **Timing:** durations ['0.5', '0.75']; eases ['power3.out', 'power3.inOut']
- **ScrollTrigger:** `ScrollTrigger.create({ trigger: '.sticky', start: 'top top', end: `+=${window.innerHeight * 4}`
- **Events:** DOMContentLoaded, resize
- **Selectors:** `.card-container`, `.sticky-header h1`, `.card, .card-container, .sticky-header h1`
- **Core snippet** (`script.js` L51):
```js
					} else if (progress < 0.1) {
						gsap.set(stickyHeader, { y: 40, opacity: 0 })
					} else if (progress > 0.25) {
						gsap.set(stickyHeader, { y: 0, opacity: 1 })
					}

	
					if (progress <= 0.25) {
						gsap.set(cardContainer, {
							width: `${gsap.utils.mapRange(0, 0.25, 75, 60, progress)}%`,
						})
					} else {
						gsap.set(cardContainer, { width: '60%' })
					}
```

### scroll-animation/41 — ScrollTrigger Clip-mask Animation
- **Folder:** `files` · **LOC:** 275 · **Visual:** `assets/visuals/scroll-animation/41.jpg`
- **Stack:** GSAP, ScrollTrigger
- **Techniques:** Scroll-driven, clip-path, Easing curves
- **Entry files:** `index.html` (139L), `styles.css` (136L)
- **Timing:** durations -; eases ['power2.inOut']
- **ScrollTrigger:** `scrollTrigger: { start: "top top", end: `+=200%`, scrub: 1, }` | `scrollTrigger: { start: "top top", end: `+=200%`, scrub: 1, }`
- **Events:** DOMContentLoaded
- **Selectors:** `.content-holder`, `.website-content`
- **Core snippet** (`index.html` L86):
```html
          end: "bottom bottom",
          onEnter: () => {
              gsap.set(".website-content", { position: 'absolute', top: '195%' });
          },
          onLeaveBack: () => {
              gsap.set(".website-content", { position: 'fixed', top: '0' });
          }
      });

      gsap.to(".header .letters:first-child", {
          x: () => -innerWidth * 3,
          scale: 10,
          ease: "power2.inOut",
          scrollTrigger: {
```

### scroll-animation/42 — Orchestra 3D Scroll Animation
- **Folder:** `files` · **LOC:** 555 · **Visual:** `assets/visuals/scroll-animation/42.jpg`
- **Stack:** GSAP, ScrollTrigger, Lenis
- **Techniques:** rAF loop, Scroll-driven, Sticky/pin, Perspective 3D (CSS)
- **Entry files:** `script.js` (125L), `styles.css` (212L), `index.html` (108L), `cubesData.js` (110L)
- **ScrollTrigger:** `ScrollTrigger.create({ trigger: stickySection, start: "top top", end: `+=${stickyHeight}`
- **Events:** DOMContentLoaded
- **Selectors:** `.sticky`, `.logo`, `.cubes`, `.header-1`, `.header-2`, `.cube > div`
- **Core snippet** (`script.js` L1):
```js
import { cubesData } from "./cubesData.js";

document.addEventListener("DOMContentLoaded", () => {
  const lenis = new Lenis();
  lenis.on("scroll", ScrollTrigger.update);
  gsap.ticker.add((time) => {
    lenis.raf(time * 1000);
  });
  gsap.ticker.lagSmoothing(0);

  const stickySection = document.querySelector(".sticky");
  const logo = document.querySelector(".logo");
  const cubesContainer = document.querySelector(".cubes");
  const header1 = document.querySelector(".header-1");
```

### scroll-animation/43 — OrkenWorld Scroll Animation
- **Folder:** `files` · **LOC:** 377 · **Visual:** `assets/visuals/scroll-animation/43.jpg`
- **Stack:** GSAP, ScrollTrigger, Lenis, Canvas2D
- **Techniques:** rAF loop, Scroll-driven, Sticky/pin, Canvas drawing
- **Entry files:** `script.js` (185L), `index.html` (56L), `styles.css` (136L)
- **ScrollTrigger:** `ScrollTrigger.create({ trigger: stickySection, start: "top top", end: `+=${stickyHeight}`
- **Events:** DOMContentLoaded, resize
- **Selectors:** `.sticky`, `.outline-layer`, `.fill-layer`, `.cards`
- **Core snippet** (`script.js` L1):
```js
document.addEventListener("DOMContentLoaded", () => {
  gsap.registerPlugin(ScrollTrigger);

  const lenis = new Lenis();
  lenis.on("scroll", ScrollTrigger.update);
  gsap.ticker.add((time) => {
    lenis.raf(time * 1000);
  });
  gsap.ticker.lagSmoothing(0);

  const stickySection = document.querySelector(".sticky");
  const stickyHeight = window.innerHeight * 5;
  const outlineCanvas = document.querySelector(".outline-layer");
  const fillCanvas = document.querySelector(".fill-layer");
```

### scroll-animation/44 — Lusion 3D Cards
- **Folder:** `code` · **LOC:** 303 · **Visual:** `assets/visuals/scroll-animation/44.jpg`
- **Stack:** GSAP, ScrollTrigger, Lenis
- **Techniques:** rAF loop, Scroll-driven, Sticky/pin, Perspective 3D (CSS), Marquee/infinite, Stagger
- **Entry files:** `index.html` (89L), `script.js` (72L), `styles.css` (142L)
- **Timing:** durations -; eases ['none']
- **ScrollTrigger:** `ScrollTrigger.create({ trigger: ".cards", start: "top top", end: () => `+=${totalScrollHeight}` | `scrollTrigger: { trigger: ".cards", start: "top top", end: () => `+=${window.innerHeight}`
- **Events:** DOMContentLoaded
- **CSS keyframes:** floating
- **Selectors:** `.flip-card-front`, `.flip-card-back`
- **Core snippet** (`script.js` L1):
```js
document.addEventListener("DOMContentLoaded", () => {
  gsap.registerPlugin(ScrollTrigger);

  // smooth scroll
  const lenis = new Lenis();
  lenis.on("scroll", ScrollTrigger.update);
  gsap.ticker.add((time) => {
    lenis.raf(time * 1000);
  });
  gsap.ticker.lagSmoothing(0);

  const cards = gsap.utils.toArray(".card");
  const totalScrollHeight = window.innerHeight * 3;
  const positions = [14, 38, 62, 86];
```

### scroll-animation/45 — KVS Studio Scroll-Powered Image Reveal
- **Folder:** `files` · **LOC:** 281 · **Visual:** `assets/visuals/scroll-animation/45.jpg`
- **Stack:** GSAP, ScrollTrigger, Lenis
- **Techniques:** rAF loop, Scroll-driven, Sticky/pin, clip-path
- **Entry files:** `script.js` (183L), `styles.css` (71L), `index.html` (27L)
- **ScrollTrigger:** `ScrollTrigger.create({ trigger: ".spotlight", start: "top top", end: `+=${totalTransitions * window.innerHeight}`
- **Selectors:** `.spotlight-img`, `.dissolve-grid`
- **Core snippet** (`script.js` L1):
```js
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import Lenis from "lenis";
gsap.registerPlugin(ScrollTrigger);

const lenis = new Lenis();
lenis.on("scroll", ScrollTrigger.update);
gsap.ticker.add((time) => lenis.raf(time * 1000));
gsap.ticker.lagSmoothing(0);

const dissolveCellSize = 16;
const dissolveColumns = Math.ceil(window.innerWidth / dissolveCellSize);
const dissolveRows = Math.ceil(window.innerHeight / dissolveCellSize);
const dissolveSpreadAbove = 0.25;
```

### scroll-animation/46 — Scroll Wave Image Gallery
- **Folder:** `code` · **LOC:** 209 · **Visual:** `assets/visuals/scroll-animation/46.jpg`
- **Stack:** GSAP, ScrollTrigger, Lenis
- **Techniques:** rAF loop, Scroll-driven, clip-path
- **Entry files:** `script.js` (124L), `styles.css` (64L), `index.html` (21L)
- **ScrollTrigger:** `ScrollTrigger.create({ trigger: imageItem, start: "top bottom", end: "bottom top", onUpdate: ({ progress }`
- **Events:** resize
- **Selectors:** `.spotlight-images`
- **Core snippet** (`script.js` L1):
```js
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import Lenis from "lenis";

gsap.registerPlugin(ScrollTrigger);

const lenis = new Lenis();
lenis.on("scroll", ScrollTrigger.update);
gsap.ticker.add((time) => {
  lenis.raf(time * 1000);
});
gsap.ticker.lagSmoothing(0);

const CONFIG = {
```

### scroll-animation/47 — SenseiTech Scroll Animation
- **Folder:** `code` · **LOC:** 220 · **Visual:** `assets/visuals/scroll-animation/47.jpg`
- **Stack:** GSAP, ScrollTrigger, Lenis
- **Techniques:** rAF loop, Scroll-driven, Sticky/pin
- **Entry files:** `script.js` (104L), `index.html` (40L), `styles.css` (76L)
- **ScrollTrigger:** `ScrollTrigger.create({ trigger: ".spotlight", start: "top top", end: `+${window.innerHeight * 6}`
- **Events:** DOMContentLoaded
- **Selectors:** `.spotlight-img`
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

### scroll-animation/48 — Lottie Scroll Animation
- **Folder:** `code` · **LOC:** 239 · **Visual:** `assets/visuals/scroll-animation/48.jpg`
- **Stack:** GSAP, ScrollTrigger, Lenis, Lottie
- **Techniques:** rAF loop, Scroll-driven, Perspective 3D (CSS)
- **Entry files:** `script.js` (87L), `styles.css` (123L), `index.html` (29L)
- **Selectors:** `.hero-img`, `.lottie`
- **Core snippet** (`script.js` L1):
```js
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import Lenis from "lenis";
import lottie from "lottie-web";

gsap.registerPlugin(ScrollTrigger);

const lenis = new Lenis();
lenis.on("scroll", ScrollTrigger.update);
gsap.ticker.add((time) => {
  lenis.raf(time * 1000);
});
gsap.ticker.lagSmoothing(0);

```

### scroll-animation/49 — The Never Ending Story: Building a Seamless Infinite Scroll Experience with Lenis + GSAP
- **Folder:** `infinite-scroll-with-parallax-main` · **LOC:** 463 · **Visual:** `assets/visuals/scroll-animation/49.jpg`
- **Stack:** GSAP, ScrollTrigger, Lenis
- **Techniques:** rAF loop, Scroll-driven, Marquee/infinite, Easing curves, Custom cursor
- **Entry files:** `scripts.js` (145L), `reset.css` (114L), `styles.css` (145L), `index.html` (59L)
- **Timing:** durations ['0.9']; eases ['none', 'cubic-bezier(0.8, 0, 0, 1)', 'cubic-bezier(0.430, 0.195, 0.020, 1)']
- **Events:** DOMContentLoaded
- **Selectors:** `.wrapper`, `.content`, `section`, `.hero`, `picture`, `svg`
- **Core snippet** (`scripts.js` L21):
```js
        easing: (t) => 1 - Math.pow(1 - t, 4),
    });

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

### scroll-animation/50 — Hypnotic Image Gallery Using GSAP Flip
- **Folder:** `code` · **LOC:** 415 · **Visual:** `assets/visuals/scroll-animation/50.jpg`
- **Stack:** GSAP, Flip, CustomEase, Lenis
- **Techniques:** rAF loop, Scroll-driven, Stagger, Easing curves, Custom cursor
- **Entry files:** `index.html` (94L), `script.js` (123L), `styles.css` (198L)
- **Timing:** durations ['0.3', '0.1', '0.5', '1.5']; eases ['none', 'power3.out', 'hop']
- **Events:** scroll, click, load
- **Selectors:** `nav .nav-item p`, `.gallery`, `.gallery-container`, `.img-previews`, `.minimap`, `.img`
- **Core snippet** (`script.js` L66):
```js
      delay: 0.5,
    });
    window.addEventListener("scroll", handleScroll);
  } else {
    gsap.to([imgPreviews, minimap], {
      autoAlpha: 0,
      duration: 0.3,
    });
    window.removeEventListener("scroll", handleScroll);
    gsap.set(gallery, { clearProps: "y" });
    gsap.set(minimap, { clearProps: "y" });
  }

  items.forEach((item) => {
```

### scroll-animation/51 — Clayboan Scroll Animation
- **Folder:** `code` · **LOC:** 202 · **Visual:** `assets/visuals/scroll-animation/51.jpg`
- **Stack:** GSAP, ScrollTrigger, SplitText, Lenis
- **Techniques:** rAF loop, Scroll-driven, clip-path, Text splitting
- **Entry files:** `script.js` (80L), `index.html` (48L), `styles.css` (74L)
- **Timing:** durations -; eases ['none']
- **ScrollTrigger:** `ScrollTrigger.create({ trigger: item, start: `top+=${index * 25 - 250}`
- **Events:** DOMContentLoaded
- **Selectors:** `.work-item-img`, `.work-item-name h1`
- **Core snippet** (`script.js` L1):
```js
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import { SplitText } from "gsap/SplitText";
import Lenis from "lenis";

document.addEventListener("DOMContentLoaded", () => {
  gsap.registerPlugin(ScrollTrigger, SplitText);

  const lenis = new Lenis();
  lenis.on("scroll", ScrollTrigger.update);
  gsap.ticker.add((time) => {
    lenis.raf(time * 1000);
  });
  gsap.ticker.lagSmoothing(0);
```

### scroll-animation/52 — HeureBleue Scroll Animation
- **Folder:** `code` · **LOC:** 287 · **Visual:** `assets/visuals/scroll-animation/52.jpg`
- **Stack:** GSAP, ScrollTrigger, Lenis
- **Techniques:** rAF loop, Scroll-driven
- **Entry files:** `index.html` (85L), `styles.css` (165L), `script.js` (37L)
- **Selectors:** `.gallery-wrapper`, `.col:not(.main)`, `.img.main img`
- **Core snippet** (`script.js` L1):
```js
gsap.registerPlugin(ScrollTrigger);

ScrollTrigger.create({
  trigger: ".ws",
  start: "top bottom",
  end: "bottom bottom",
  scrub: 1,
  onUpdate: (self) => {
    const galleryWrapper = document.querySelector(".gallery-wrapper");
    const sideCols = document.querySelectorAll(".col:not(.main)");
    const mainImg = document.querySelector(".img.main img");

    const screenWidth = window.innerWidth;
    const maxScale = screenWidth < 900 ? 4 : 2.65;
```

### scroll-animation/53 — Mask Reveal Animation On Scroll
- **Folder:** `code` · **LOC:** 477 · **Visual:** `assets/visuals/scroll-animation/53.jpg`
- **Stack:** GSAP, ScrollTrigger, Lenis
- **Techniques:** rAF loop, Scroll-driven, clip-path, Timeline sequencing, Stagger, Easing curves
- **Entry files:** `index.html` (176L), `styles.css` (209L), `script.js` (92L)
- **Timing:** durations ['0.5']; eases ['power2.out']
- **ScrollTrigger:** `scrollTrigger: { trigger: row, start: "top 75%", }`
- **Selectors:** `.img`, `.mask`
- **Core snippet** (`script.js` L56):
```js
    const masks = img.querySelectorAll(".mask");

    masks.forEach((mask, index) => {
      gsap.set(mask, {
        clipPath: initialClipPaths[index],
      });
    });

    const tl = gsap.timeline({
      scrollTrigger: {
        trigger: row,
        start: "top 75%",
      },
    });
```

### scroll-animation/54 — code
- **Folder:** `code` · **LOC:** 358 · **Visual:** `assets/visuals/scroll-animation/54.jpg`
- **README:** This is a [Next.js](https://nextjs.org) project bootstrapped with [`create-next-app`](https://nextjs.org/docs/app/api-reference/cli/create-next-app). ## Getting Started First, run the development server: ```bash
- **Stack:** React, Next.js
- **Techniques:** rAF loop, Scroll-driven
- **Entry files:** `src/components/ExplosionContainer.js` (163L), `src/app/globals.css` (95L), `README.md` (36L), `src/app/page.js` (33L), `src/app/layout.js` (27L), `next.config.mjs` (4L)
- **Events:** scroll, resize
- **Selectors:** `.explosion-particle-img`, `footer`
- **Core snippet** (`src/components/ExplosionContainer.js` L6):
```js
  const explosionContainerRef = useRef(null);
  const footerRef = useRef(null);
  const [explosionTriggered, setExplosionTriggered] = useState(false);
  const particlesRef = useRef([]);

  const config = {
    gravity: 0.25,
    friction: 0.99,
    imageSize: 150,
    horizontalForce: 20,
    verticalForce: 15,
    rotationSpeed: 10,
    resetDelay: 500,
  };
```

### scroll-animation/56 — fall-master
- **Folder:** `fall-master` · **LOC:** 258 · **Visual:** `assets/visuals/scroll-animation/56.jpg`
- **README:** This is a [Next.js](https://nextjs.org) project bootstrapped with [`create-next-app`](https://github.com/vercel/next.js/tree/canary/packages/create-next-app). ## Getting Started First, run the development server: ```bash
- **Stack:** GSAP, ScrollTrigger, SplitText, Lenis, React, Next.js, Tailwind
- **Techniques:** rAF loop, Scroll-driven, Text splitting, Timeline sequencing, Stagger, Easing curves
- **Entry files:** `src/components/Fall.jsx` (82L), `README.md` (36L), `src/components/Structure.jsx` (27L), `src/components/SmoothScroll/Lenis.jsx` (29L), `src/app/layout.js` (26L), `eslint.config.mjs` (16L)
- **Timing:** durations ['1', '1.2']; eases ['power2.in']
- **ScrollTrigger:** `scrollTrigger: { trigger: element, start: "top 80%", end: "bottom 30%", }`
- **Core snippet** (`src/components/Fall.jsx` L1):
```js
"use client"

import React, { useEffect, useRef } from 'react'
import { gsap } from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import { SplitText } from "gsap/SplitText";

gsap.registerPlugin(ScrollTrigger, SplitText);

export default function Fall({ children, delay = 0, color = "#ededed" }) {
    const elementRef = useRef(null);
    const textRef = useRef(null);
    useEffect(() => {
        if (!elementRef.current || !textRef.current) return;
```

### scroll-animation/57 — pixel-image-master
- **Folder:** `pixel-image-master` · **LOC:** 360 · **Visual:** `assets/visuals/scroll-animation/57.jpg`
- **README:** This is a [Next.js](https://nextjs.org) project bootstrapped with [`create-next-app`](https://github.com/vercel/next.js/tree/canary/packages/create-next-app). ## Getting Started First, run the development server: ```bash
- **Stack:** GSAP, ScrollTrigger, Lenis, React, Next.js, Tailwind, Canvas2D
- **Techniques:** rAF loop, Scroll-driven, Canvas drawing
- **Entry files:** `src/components/Works.jsx` (61L), `src/components/PixelImage.jsx` (126L), `README.md` (36L), `src/components/SmoothScroll/Lenis.jsx` (27L), `src/app/layout.js` (25L), `src/app/globals.css` (25L)
- **Timing:** durations ['1.2']; eases -
- **ScrollTrigger:** `ScrollTrigger.create({ trigger: container, start: triggerStart, onEnter: animatePixels, once: true, }` | `ScrollTrigger.create({ trigger: container, start: "top bottom", onEnter: ()=> gsap.set(container, { opacity: 1 }`
- **Events:** resize
- **Selectors:** `img[data-pixel-src]`
- **Core snippet** (`src/components/PixelImage.jsx` L91):
```js
      ScrollTrigger.create({
        trigger: container,
        start: "top bottom",
        onEnter: ()=> gsap.set(container, { opacity: 1 }),
        once: true,
      })
    }

    return () => {
      window.removeEventListener('resize', render)
      ScrollTrigger.getAll().forEach((t) => t.kill())
    }

  }, [pxSteps, triggerStart, speed, initialDelay])
```

### scroll-animation/58 — abstract-cards-main
- **Folder:** `abstract-cards-main` · **LOC:** 338 · **Visual:** `assets/visuals/scroll-animation/58.jpg`
- **README:** This is a [Next.js](https://nextjs.org) project bootstrapped with [`create-next-app`](https://github.com/vercel/next.js/tree/canary/packages/create-next-app). ## Getting Started First, run the development server: ```bash
- **Stack:** GSAP, ScrollTrigger, Lenis, React, Next.js, Tailwind
- **Techniques:** rAF loop, Scroll-driven, Timeline sequencing
- **Entry files:** `src/components/AbstractCards.jsx` (170L), `README.md` (36L), `src/components/SmoothScroll/Lenis.jsx` (29L), `src/app/page.js` (24L), `src/app/layout.js` (25L), `src/app/globals.css` (25L)
- **Timing:** durations ['1.2']; eases ['back.inOut(2)']
- **ScrollTrigger:** `scrollTrigger: { trigger: section, start: 'top 80%', end: 'top -10%', scrub: 1.3, invalidateOnRefresh: true, }`
- **Core snippet** (`src/components/AbstractCards.jsx` L1):
```js
"use client";

import React, { useRef, useLayoutEffect } from "react";
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";

gsap.registerPlugin(ScrollTrigger);

const CARDS = [
  {
    img: "/assets/1.png",
    pos: "h-[15vw] w-[13vw] max-md:h-[32vw] max-md:w-[26vw] top-[10%] left-[10%] max-md:top-[8%] max-md:left-[6%]",
    bg: "bg-red-500",
  },
```

### scroll-animation/59 — Lemon Bureau
- **Folder:** `lemon-bureau` · **LOC:** 10537 · **Visual:** `assets/visuals/scroll-animation/59.jpg`
- **Stack:** GSAP, ScrollTrigger, SplitText, SplitType/Splitting, CustomEase, Lenis, Three.js, Matter.js, p5.js, Vite, Canvas2D, WebGL raw
- **Techniques:** GLSL shaders, Render-to-texture/FBO, Particles/Points, Lerp/smoothing, rAF loop, Mouse tracking, Touch/drag, Scroll-driven, Sticky/pin, clip-path, CSS mask, Blend modes, Perspective 3D (CSS), Text splitting, Marquee/infinite, Timeline sequencing, Stagger, Easing curves, Physics engine, Canvas drawing, Page transitions (SPA), View Transitions API, Custom cursor, Image distortion/displacement
- **Entry files:** `js/wrappedgl.js` (1694L), `js/simulator.js` (784L), `js/footer.js` (821L), `js/simulation.js` (664L), `js/fluidparticles.js` (377L), `js/nav.js` (456L)
- **Timing:** durations ['1', '0.75', '0.5', '1.25', '1.5']; eases ['expo.out', 'power3.out', 'expo.inOut', 'power4.inOut', 'power3.in', 'cubic-bezier(0.87, 0, 0.13, 1)']
- **ScrollTrigger:** `ScrollTrigger.create({ trigger: desktopSection, start: "top top", end: () => `+=${stickyHeight}` | `ScrollTrigger.create({ trigger: element, start, animation, toggleActions: "play none none none", }`
- **Shader uniforms:** u_gridResolution, u_velocityTexture, u_projectionMatrix, u_viewMatrix, uVelocity, u_resolution, u_gridSize, u_positionsTexture
- **Events:** mousemove, mouseleave, resize, DOMContentLoaded, load, click
- **CSS keyframes:** move-out, move-in
- **Selectors:** `a span`, `.char`, `.split-line`, `.work-slide-card-wrap`, `.work-slide-title-wrap`, `footer`
- **Core snippet** (`js/studio-hero.js` L56):
```js
      gsap.set(".studio-hero-img", {
        rotation: 30 * (1 - p),
        clipPath: `polygon(
          ${lerp(startClip.tl, endClip.tl)}% ${lerp(startClip.tt, endClip.tt)}%,
          ${lerp(startClip.tr, endClip.tr)}% ${lerp(startClip.tb, endClip.tb)}%,
          ${lerp(startClip.br, endClip.br)}% ${lerp(startClip.bb, endClip.bb)}%,
          ${lerp(startClip.bl, endClip.bl)}% ${lerp(startClip.bbt, endClip.bbt)}%
        )`,
      });

      gsap.set(".studio-hero-img img", {
        scale: 2 - p,
      });
    },
```

### scroll-animation/60 — Deadspace
- **Folder:** `deadspace` · **LOC:** 6268 · **Visual:** `assets/visuals/scroll-animation/60.jpg`
- **Stack:** GSAP, ScrollTrigger, SplitText, Lenis, Three.js, Vite, Canvas2D, WebGL raw
- **Techniques:** GLSL shaders, Particles/Points, Lerp/smoothing, rAF loop, Mouse tracking, Touch/drag, Scroll-driven, Sticky/pin, clip-path, Blend modes, SVG filter, Text splitting, Marquee/infinite, Stagger, Easing curves, Canvas drawing, Custom cursor, Image distortion/displacement
- **Entry files:** `js/menu.js` (551L), `project.html` (500L), `lab.html` (397L), `work.html` (338L), `js/menuShaders.js` (288L), `js/particle-visual.js` (299L)
- **Timing:** durations ['0.075', '0.05', '0.3', '0.4', '0.75']; eases ['power2.inOut', 'power2.out', 'power3.out', 'none', 'back.out(1.7)']
- **ScrollTrigger:** `ScrollTrigger.create({ trigger: ".pie-transition", start: "top top", end: `+=${window.innerHeight * 5}` | `ScrollTrigger.create({ trigger: element, start: "top 70%", animation: animation, toggleActions: "play none none none", }`
- **Shader uniforms:** iResolution, iTime, uScrollVelocity, uTextureSize, uQuadSize, uTexture, uColorBg, uColorFg
- **Events:** DOMContentLoaded, resize, click, mousemove, mouseenter, mouseup
- **CSS keyframes:** flickerHover, contentFlickerHover
- **Selectors:** `.transition-grid`, `.transition-block`, `.segment-content`, `.joystick`, `.menu-segment`, `.preloader`
- **Core snippet** (`js/animated-copy.js` L1):
```js
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import { SplitText } from "gsap/SplitText";

gsap.registerPlugin(ScrollTrigger, SplitText);

// initialization
document.addEventListener("DOMContentLoaded", () => {
  const animatedElements = document.querySelectorAll("[data-animate-variant]");
  animatedElements.forEach((element) => gsap.set(element, { opacity: 0 }));

  document.fonts.ready.then(() => initAnimatedCopy());
});

```

### scroll-animation/61 — Component Demo
- **Folder:** `files` · **LOC:** 230 · **Visual:** `assets/visuals/scroll-animation/61.jpg`
- **Stack:** GSAP, ScrollTrigger
- **Techniques:** Scroll-driven, Sticky/pin, clip-path
- **Entry files:** `style.css` (112L), `index.html` (59L), `script.js` (59L)
- **ScrollTrigger:** `ScrollTrigger.create({ trigger: '.services', start: 'top top', end: `+=${window.innerHeight * 2}`
- **Events:** DOMContentLoaded
- **Selectors:** `.services-header`, `.animate-text`
- **Core snippet** (`script.js` L16):
```js
			},
		})
	})

	ScrollTrigger.create({
		trigger: '.services',
		start: 'top bottom',
		end: 'top top',
		scrub: 1,
		onUpdate: self => {
			const headers = document.querySelectorAll('.services-header')
			gsap.set(headers[0], { x: `${100 - self.progress * 100}%` })
			gsap.set(headers[1], { x: `${-100 + self.progress * 100}%` })
			gsap.set(headers[2], { x: `${100 - self.progress * 100}%` })
```
