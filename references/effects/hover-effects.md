# Hover Effects — per-effect notes (20 effects)

Auto-extracted facts from the real source (stack, timing, triggers, snippet). Visual: `assets/visuals/<id>.jpg` (2x2 contact sheet of the demo video, time order). Full code: `assets/source/<id>/`.

### hover-effects/1 — Mouse Scale Image Gallery — HTML CSS JS GSAP
- **Folder:** `files` · **LOC:** 275 · **Visual:** `assets/visuals/hover-effects/1.jpg`
- **Stack:** GSAP
- **Techniques:** rAF loop, Mouse tracking
- **Entry files:** `index.html` (118L), `style.css` (116L), `script.js` (41L)
- **Events:** DOMContentLoaded, mousemove
- **Selectors:** `.image-container:first-child`, `.image-container:last-child`
- **Core snippet** (`index.html` L1):
```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Mouse Scale Image Gallery — HTML CSS JS GSAP</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="style.css" />
</head>
<body>
  <main class="main">
    <h1>We use design and technology to create brands and products that perform, delight, and scale.</h1>
```

### hover-effects/2 — Text Dispersion Effect — HTML CSS JS GSAP
- **Folder:** `files` · **LOC:** 204 · **Visual:** `assets/visuals/hover-effects/2.jpg`
- **Stack:** GSAP
- **Techniques:** Easing curves
- **Entry files:** `script.js` (73L), `index.html` (49L), `style.css` (82L)
- **Timing:** durations ['0.25', '0.75']; eases ['power4.out']
- **Events:** DOMContentLoaded, mouseenter, mouseleave
- **Selectors:** `background`, `.char`
- **Core snippet** (`script.js` L36):
```js
    line.addEventListener('mouseenter', () => {
      gsap.to(background, {
        opacity: 0.8,
        duration: 0.25,
        overwrite: true
      });

      chars.forEach((char, i) => {
        const t = transforms[i % transforms.length];
        gsap.to(char, {
          x: `${t.x}em`,
          y: `${t.y}em`,
          rotation: t.rotationZ,
          duration: 0.75,
```

### hover-effects/3 — Pixelated Image Reveal
- **Folder:** `files` · **LOC:** 199 · **Visual:** `assets/visuals/hover-effects/3.jpg`
- **Stack:** GSAP
- **Techniques:** Stagger, Custom cursor
- **Entry files:** `script.js` (83L), `style.css` (85L), `index.html` (31L)
- **Timing:** durations ['0']; eases -
- **Events:** DOMContentLoaded, click, mouseenter, mouseleave
- **Selectors:** `.pixelated-image-card__pixel`, `[data-pixelated-image-reveal]`, `[data-pixelated-image-reveal-grid]`, `[data-pixelated-image-reveal-active]`
- **Core snippet** (`script.js` L31):
```js
    let delayedCall;

    const animatePixels = (activate) => {
      isActive = activate;
      gsap.killTweensOf(pixels);
      if (delayedCall) delayedCall.kill();

      gsap.set(pixels, { display: 'none' });

      gsap.to(pixels, {
        display: 'block',
        duration: 0,
        stagger: {
          each: staggerDuration,
```

### hover-effects/4 — Menu with Marquee Hover
- **Folder:** `files` · **LOC:** 350 · **Visual:** `assets/visuals/hover-effects/4.jpg`
- **Stack:** GSAP
- **Techniques:** Marquee/infinite, Timeline sequencing, Easing curves, Custom cursor
- **Entry files:** `index.html` (125L), `style.css` (161L), `script.js` (64L)
- **Timing:** durations ['0.6']; eases ['expo.out']
- **Events:** mouseenter, mouseleave
- **CSS keyframes:** marquee
- **Selectors:** `.menu__item-link`, `.marquee`, `.marquee__inner-wrap`, `.menu__item`, `.menu`
- **Core snippet** (`script.js` L31):
```js
  mouseEnter(ev) {
    const edge = this.findClosestEdge(ev);

    gsap.timeline({ defaults: this.animationDefaults })
      .set(this.DOM.marquee, { y: edge === 'top' ? '-101%' : '101%' }, 0)
      .set(this.DOM.marqueeInner, { y: edge === 'top' ? '101%' : '-101%' }, 0)
      .to([this.DOM.marquee, this.DOM.marqueeInner], { y: '0%' }, 0);
  }

  mouseLeave(ev) {
    const edge = this.findClosestEdge(ev);

    gsap.timeline({ defaults: this.animationDefaults })
      .to(this.DOM.marquee, { y: edge === 'top' ? '-101%' : '101%' }, 0)
```

### hover-effects/5 — 3D Letters Menu Hover Effect
- **Folder:** `3DLettersMenuHover-main` · **LOC:** 837 · **Visual:** `assets/visuals/hover-effects/5.jpg`
- **Stack:** GSAP, SplitType/Splitting, imagesLoaded
- **Techniques:** Lerp/smoothing, rAF loop, Mouse tracking, Perspective 3D (CSS), Text splitting, Marquee/infinite, Timeline sequencing, Stagger, Easing curves, Custom cursor
- **Entry files:** `js/menuItem.js` (266L), `css/base.css` (342L), `index.html` (62L), `js/cursor.js` (52L), `js/menu.js` (51L), `js/preloader.js` (26L)
- **Timing:** durations ['0.5', '1.3', '0.6', '1.2', '0.9']; eases ['power2', 'expo', 'power1', 'power1.inOut', 'Power3.easeOut']
- **Events:** mousemove, mouseenter, mouseleave
- **CSS keyframes:** loaderAnim
- **Selectors:** `span.char`, `.menu__item-text`, `.word`, `.menu__item`, `.preload`, `.menu`
- **Core snippet** (`js/menuItem.js` L246):
```js

        // set up the interpolated values
        // for the first cycle, both the interpolated values need to be the same so there's no "lerped" animation between the previous and current state
        this.animatableProperties.tx.previous = this.firstRAFCycle ? this.animatableProperties.tx.current : lerp(this.animatableProperties.tx.previous, this.animatableProperties.tx.current, this.animatableProperties.tx.amt);
        this.animatableProperties.ty.previous = this.firstRAFCycle ? this.animatableProperties.ty.current : lerp(this.animatableProperties.ty.previous, this.animatableProperties.ty.current, this.animatableProperties.ty.amt);
        this.animatableProperties.rotation.previous = this.firstRAFCycle ? this.animatableProperties.rotation.current : lerp(this.animatableProperties.rotation.previous, this.animatableProperties.rotation.current, this.animatableProperties.rotation.amt);
        this.animatableProperties.brightness.previous = this.firstRAFCycle ? this.animatableProperties.brightness.current : lerp(this.animatableProperties.brightness.previous, this.animatableProperties.brightness.current, this.animatableProperties.brightness.amt);
        
        // set styles
        gsap.set(this.DOM.reveal, {
            x: this.animatableProperties.tx.previous,
            y: this.animatableProperties.ty.previous,
            rotation: this.animatableProperties.rotation.previous,
            //filter: `brightness(${this.animatableProperties.brightness.previous})`
```

### hover-effects/6 — Distributed Letters Animation Layout
- **Folder:** `LettersAnimationLayout-main` · **LOC:** 993 · **Visual:** `assets/visuals/hover-effects/6.jpg`
- **Stack:** GSAP, SplitType/Splitting, imagesLoaded
- **Techniques:** Lerp/smoothing, rAF loop, Mouse tracking, Text splitting, Marquee/infinite, Timeline sequencing, Stagger, Easing curves, Custom cursor
- **Entry files:** `js/panel.js` (288L), `css/base.css` (468L), `index.html` (118L), `js/cursor.js` (52L), `js/panelItem.js` (20L), `js/index.js` (21L)
- **Timing:** durations ['1', '0.7', '0.4', '0.2', '0.3']; eases ['power4.inOut', 'power4', 'power2.in', 'power3.inOut', 'power3']
- **Events:** mouseenter, mouseleave, click, mousemove, resize
- **CSS keyframes:** loaderAnim
- **Selectors:** `span`, `.panel__item`, `.panel__item-imgwrap`, `img`, `.panel__item-title`, `.panel__item-subtitle`
- **Core snippet** (`js/panel.js` L46):
```js
        const imgRect = item.DOM.imgWrap.getBoundingClientRect();
        for (const [_,char] of item.DOM.subtitleChars.entries()) {
            // reset values (for resize purposes)
            gsap.set(char, {x: 0, y: 0});
            // translate the char
            const subtitleCharRect = char.getBoundingClientRect();
            const charPosition = {
                x: imgRect.left + imgRect.width/2 - subtitleCharRect.left - subtitleCharRect.width/2 + gsap.utils.random(-150,150),
                y: imgRect.top + imgRect.height/2 - subtitleCharRect.top - subtitleCharRect.height/2 + gsap.utils.random(-250,250)
            };
            gsap.set(char, charPosition);
            char.dataset.tx = charPosition.x;
            char.dataset.ty = charPosition.y;
        }
```

### hover-effects/7 — Repetition Hover Effect
- **Folder:** `RepetitionHoverEffect-main` · **LOC:** 442 · **Visual:** `assets/visuals/hover-effects/7.jpg`
- **Stack:** GSAP, imagesLoaded
- **Techniques:** Marquee/infinite, Timeline sequencing, Stagger, Easing curves, Custom cursor
- **Entry files:** `index.html` (80L), `css/base.css` (236L), `js/imageHover.js` (106L), `js/index.js` (8L), `js/utils.js` (12L)
- **Events:** mouseenter, mouseleave
- **CSS keyframes:** loaderAnim
- **Selectors:** `.image__element`, `.image`
- **Core snippet** (`css/base.css` L41):
```css
.js .loading::after {
	top: 50%;
	left: 50%;
	width: 60px;
	height: 60px;
	margin: -30px 0 0 -30px;
	border-radius: 50%;
	opacity: 0.4;
	background: var(--color-link);
	animation: loaderAnim 0.7s linear infinite alternate forwards;
}

@keyframes loaderAnim {
	to {
```

### hover-effects/8 — Inline Menu Layout with Page Animation
- **Folder:** `files` · **LOC:** 1712 · **Visual:** `assets/visuals/hover-effects/8.jpg`
- **Stack:** GSAP, SplitType/Splitting, imagesLoaded
- **Techniques:** Lerp/smoothing, rAF loop, Mouse tracking, Text splitting, Marquee/infinite, Timeline sequencing, Stagger, Easing curves, Custom cursor
- **Entry files:** `index.html` (646L), `js/menuController.js` (229L), `js/menuItem.js` (192L), `css/base.css` (447L), `js/cursor.js` (52L), `js/contentItem.js` (53L)
- **Timing:** durations ['0.8', '1', '0.1', '0.3', '0.4']; eases ['expo', 'quad.in', 'sine', 'quint', 'power3.in']
- **Events:** mousemove, mouseenter, mouseleave, click
- **CSS keyframes:** loaderAnim
- **Selectors:** `.menu__item`, `.content-wrap .content`, `.back`, `.menu__item-inner`, `.menu__item-number`, `.content__title-inner`
- **Core snippet** (`js/menuItem.js` L176):
```js
        // for the first cycle, both the interpolated values need to be the same so there's no "lerped" animation between the previous and current state
        this.animatableProperties.tx.previous = this.firstRAFCycle ? this.animatableProperties.tx.current : lerp(this.animatableProperties.tx.previous, this.animatableProperties.tx.current, this.animatableProperties.tx.amt);
        this.animatableProperties.ty.previous = this.firstRAFCycle ? this.animatableProperties.ty.current : lerp(this.animatableProperties.ty.previous, this.animatableProperties.ty.current, this.animatableProperties.ty.amt);
        this.animatableProperties.rotation.previous = this.firstRAFCycle ? this.animatableProperties.rotation.current : lerp(this.animatableProperties.rotation.previous, this.animatableProperties.rotation.current, this.animatableProperties.rotation.amt);
        
        // set styles
        gsap.set(this.DOM.reveal, {
            x: this.animatableProperties.tx.previous,
            y: this.animatableProperties.ty.previous,
            rotation: this.animatableProperties.rotation.previous
        });

        // loop
        this.firstRAFCycle = false;
```

### hover-effects/9 — Gooey Text Hover Effect | Demo 1
- **Folder:** `GooeyTextHoverEffect-master` · **LOC:** 857 · **Visual:** `assets/visuals/hover-effects/9.jpg`
- **Stack:** GSAP
- **Techniques:** SVG filter, Marquee/infinite, Timeline sequencing, Easing curves, Custom cursor
- **Entry files:** `index.html` (115L), `index2.html` (112L), `index3.html` (112L), `css/base.css` (230L), `js/demo3/menuItem.js` (77L), `js/demo2/menuItem.js` (77L)
- **Timing:** durations ['0.8', '1', '0.4', '0.5', '1.6']; eases ['none', 'Power1.easeInOut', 'Power2.easeInOut']
- **Events:** mouseenter, mouseleave
- **CSS keyframes:** loaderAnim
- **Selectors:** `svg > g`, `svg filter`, `text`, `.menu__item`, `nav.menu`
- **Core snippet** (`js/demo3/menuItem.js` L31):
```js
        this.tl = gsap.timeline({
            paused: true,
            onComplete: () => {
                this.DOM.textsGroupEl.style.filter = 'none';
            },
            onReverseComplete: () => {
                this.DOM.textsGroupEl.style.filter = 'none';
            },
            onUpdate: () => {
                this.DOM.feBlur.setAttribute('stdDeviation', this.primitiveValues.stdDeviation)
            }
        })
        .to(this.primitiveValues, { 
            duration: 0.4,
```

### hover-effects/10 — threejs-texture-transition-hover-effect
- **Folder:** `threejs-texture-transition-hover-effect` · **LOC:** 244 · **Visual:** `assets/visuals/hover-effects/10.jpg`
- **Stack:** Three.js
- **Techniques:** GLSL shaders, rAF loop, Mouse tracking, Raycasting
- **Entry files:** `script.js` (235L), `style.scss` (8L), `index.html` (1L)
- **Shader uniforms:** dispFactor, disp, tex1, tex2
- **Selectors:** `canvas`
- **Core snippet** (`script.js` L1):
```js
/* Utils ------------------------------------------ */
const textureLoader = new THREE.TextureLoader()

/* Scene Subjects ----------------------------------------- */
class PlaneSubject {
  raycaster = new THREE.Raycaster()
  scene = null

  constructor(scene) {
    const geometry = new THREE.PlaneBufferGeometry(5, 7)
    const material = new THREE.ShaderMaterial({
      vertexShader: `
        varying vec2 vUv; 

```

### hover-effects/11 — Menu Hover Image Animation
- **Folder:** `RapidImageHoverMenu-master` · **LOC:** 820 · **Visual:** `assets/visuals/hover-effects/11.jpg`
- **Stack:** GSAP, Locomotive Scroll, imagesLoaded
- **Techniques:** Lerp/smoothing, rAF loop, Mouse tracking, Marquee/infinite, Timeline sequencing, Custom cursor
- **Entry files:** `js/menuItem.js` (185L), `css/base.css` (380L), `index.html` (110L), `js/menu.js` (42L), `js/cursor.js` (41L), `js/preloader.js` (26L)
- **Timing:** durations ['1.2', '0.9']; eases ['Sine.easeOut', 'Expo.easeOut', 'Power3.easeOut']
- **Events:** mousemove, mouseenter, mouseleave
- **CSS keyframes:** loaderAnim
- **Selectors:** `.menu__item-textinner`, `.menu__item`, `.preload`, `.menu`, `.cursor`
- **Core snippet** (`js/menuItem.js` L166):
```js
        // set up the interpolated values
        // for the first cycle, both the interpolated values need to be the same so there's no "lerped" animation between the previous and current state
        this.animatableProperties.tx.previous = this.firstRAFCycle ? this.animatableProperties.tx.current : lerp(this.animatableProperties.tx.previous, this.animatableProperties.tx.current, this.animatableProperties.tx.amt);
        this.animatableProperties.ty.previous = this.firstRAFCycle ? this.animatableProperties.ty.current : lerp(this.animatableProperties.ty.previous, this.animatableProperties.ty.current, this.animatableProperties.ty.amt);
        this.animatableProperties.rotation.previous = this.firstRAFCycle ? this.animatableProperties.rotation.current : lerp(this.animatableProperties.rotation.previous, this.animatableProperties.rotation.current, this.animatableProperties.rotation.amt);
        this.animatableProperties.brightness.previous = this.firstRAFCycle ? this.animatableProperties.brightness.current : lerp(this.animatableProperties.brightness.previous, this.animatableProperties.brightness.current, this.animatableProperties.brightness.amt);
        
        // set styles
        gsap.set(this.DOM.reveal, {
            x: this.animatableProperties.tx.previous,
            y: this.animatableProperties.ty.previous,
            rotation: this.animatableProperties.rotation.previous,
            filter: `brightness(${this.animatableProperties.brightness.previous})`
        });
```

### hover-effects/12 — Component Demo
- **Folder:** `files` · **LOC:** 207 · **Visual:** `assets/visuals/hover-effects/12.jpg`
- **Stack:** vanilla HTML/CSS/JS
- **Techniques:** rAF loop, Mouse tracking
- **Entry files:** `script.js` (119L), `style.css` (60L), `index.html` (28L)
- **Events:** mousemove, DOMContentLoaded
- **Selectors:** `.hover-img`
- **Core snippet** (`script.js` L1):
```js
const config = {
	symbols: ['O', 'X', '*', '>', '$', 'W'],
	blockSize: 25,
	detectionRadius: 50,
	clusterSize: 7,
	blockLifetime: 300,
	emptyRatio: 0.3,
	scrambleRatio: 0.25,
	scrambleInterval: 150,
}
function getRandomSymbol() {
	return config.symbols[Math.floor(Math.random() * config.symbols.length)]
}
function initGridOverlay(element) {
```

### hover-effects/13 — Interactive ASCII Logo
- **Folder:** `artefakt-interactive-ascii-logo` · **LOC:** 239 · **Visual:** `assets/visuals/hover-effects/13.jpg`
- **Stack:** Canvas2D
- **Techniques:** rAF loop, Mouse tracking, Canvas drawing
- **Entry files:** `script.js` (186L), `index.html` (19L), `styles.css` (34L)
- **Events:** resize, load, mousemove, mouseleave
- **Selectors:** `grid`, `source`
- **Core snippet** (`script.js` L61):
```js
  for (let row = 0; row < rows; row++) {
    for (let col = 0; col < cols; col++) {
      const inLogo =
        col >= startCol &&
        col < startCol + logoCols &&
        row >= startRow &&
        row < startRow + logoRows;
      let isLit = false,
        char = " ";
      if (inLogo) {
        const idx = ((row - startRow) * logoCols + (col - startCol)) * 4;
        const brightness =
          (data[idx] * 0.299 + data[idx + 1] * 0.587 + data[idx + 2] * 0.114) /
          255;
```

### hover-effects/14 — Cappen Fluid Simulation
- **Folder:** `cappen-fluid-simulation` · **LOC:** 509 · **Visual:** `assets/visuals/hover-effects/14.jpg`
- **Stack:** Three.js
- **Techniques:** GLSL shaders, Render-to-texture/FBO, rAF loop, Mouse tracking, Touch/drag, Blend modes
- **Entry files:** `js/FluidSimulation.js` (289L), `js/shaders.js` (69L), `css/styles.css` (99L), `index.html` (33L), `js/script.js` (19L)
- **Shader uniforms:** texelSize, uVelocity, uPressure, uTexture, uTarget, aspectRatio, color, point
- **Events:** resize, mousemove, touchmove
- **Selectors:** `fluid`
- **Core snippet** (`js/FluidSimulation.js` L21):
```js
    this.height = innerHeight * this.dpr;
    window.addEventListener("resize", () => {
      this.renderer.setSize(innerWidth, innerHeight);
      this.width = innerWidth * this.dpr;
      this.height = innerHeight * this.dpr;
    });
  }

  _setupScene() {
    this.scene = new THREE.Scene();
    this.camera = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
    this.quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2));
    this.scene.add(this.quad);
  }
```

### hover-effects/15 — Griflan Hover Effect | Codegrid
- **Folder:** `codegrid-griflan-hover-effect` · **LOC:** 403 · **Visual:** `assets/visuals/hover-effects/15.jpg`
- **Stack:** GSAP, Matter.js
- **Techniques:** rAF loop, Stagger, Easing curves, Custom cursor
- **Entry files:** `script.js` (209L), `styles.css` (138L), `index.html` (56L)
- **Timing:** durations ['0.75', '0.25', '0.3', '0.5']; eases ['elastic.out(1,0.5)', 'power2.out', 'power4.out', 'elastic.out(1,0.75)']
- **Events:** mouseenter, mouseleave
- **Selectors:** `.service`, `.img`, `h1`
- **Core snippet** (`script.js` L141):
```js
    gsap.killTweensOf(service);
    gsap.killTweensOf(serviceImages);
    gsap.killTweensOf(serviceName);

    gsap.to(service, {
      height: expandedHeight,
      duration: 0.75,
      ease: "elastic.out(1,0.5)",
    });

    gsap.to(serviceName, {
      color: "#FFFFD9",
      duration: 0.25,
      ease: "power4.out",
```

### hover-effects/16 — Text Hover Animation
- **Folder:** `files` · **LOC:** 212 · **Visual:** `assets/visuals/hover-effects/16.jpg`
- **Stack:** GSAP
- **Techniques:** rAF loop, Mouse tracking, Easing curves, Custom cursor
- **Entry files:** `script.js` (83L), `index.html` (37L), `styles.css` (92L)
- **Timing:** durations ['0.5']; eases ['power1.out']
- **Events:** mouseenter, mouseleave, mousemove
- **Selectors:** `.hero-copy span`, `.item`, `.container`
- **Core snippet** (`script.js` L31):
```js
      const angle = currentAngle + index * angleIncrement;
      const x = currentX + radius * Math.cos(angle) - item.offsetWidth / 2;
      const y = currentY + radius * Math.sin(angle) - item.offsetHeight / 2;

      gsap.to(item, {
        x: x,
        y: y,
        opacity: show ? 1 : 0,
        duration: 0.5,
        ease: "power1.out",
      });
    });
  };

```

### hover-effects/17 — JavaScript Turbulent Inversion Lens Hover Effect
- **Folder:** `files` · **LOC:** 288 · **Visual:** `assets/visuals/hover-effects/17.jpg`
- **Stack:** Three.js, Vite, Tweakpane/dat.gui
- **Techniques:** GLSL shaders, Lerp/smoothing, rAF loop, Mouse tracking, Scroll-driven, Noise (simplex/perlin)
- **Entry files:** `script.js` (157L), `shaders.js` (78L), `index.html` (16L), `vite.config.js` (21L), `styles.css` (16L)
- **Shader uniforms:** u_texture, u_mouse, u_time, u_resolution, u_radius, u_speed, u_imageAspect, u_turbulenceIntensity
- **Events:** mousemove, scroll
- **Selectors:** `.inversion-lens`, `img`
- **Core snippet** (`script.js` L51):
```js
    uniforms = {
      u_texture: { value: texture },
      u_mouse: { value: new THREE.Vector2(0.5, 0.5) },
      u_time: { value: 0.0 },
      u_resolution: { value: new THREE.Vector2(width, height) },
      u_radius: { value: 0.0 },
      u_speed: { value: config.maskSpeed },
      u_imageAspect: { value: imageAspect },
      u_turbulenceIntensity: { value: config.turbulenceIntensity },
    };

    const geometry = new THREE.PlaneGeometry(2, 2);
    const material = new THREE.ShaderMaterial({
      uniforms,
```

### hover-effects/18 — Interactive Team Section (JavaScript)
- **Folder:** `files` · **LOC:** 256 · **Visual:** `assets/visuals/hover-effects/18.jpg`
- **Stack:** GSAP, SplitText, Vite
- **Techniques:** clip-path, Text splitting, Stagger, Easing curves, Custom cursor
- **Entry files:** `script.js` (90L), `styles.css` (107L), `index.html` (38L), `vite.config.js` (21L)
- **Timing:** durations ['0.75', '0.5']; eases ['power4.out']
- **Events:** mouseenter, mouseleave, DOMContentLoaded
- **Selectors:** `.letter`, `.profile-images`, `.profile-images .img`, `.profile-names .name`, `.profile-names .name h1`
- **Core snippet** (`script.js` L1):
```js
import gsap from "gsap";
import SplitText from "gsap/SplitText";

gsap.registerPlugin(SplitText);

document.addEventListener("DOMContentLoaded", () => {
  const profileImagesContainer = document.querySelector(".profile-images");
  const profileImages = document.querySelectorAll(".profile-images .img");
  const nameElements = document.querySelectorAll(".profile-names .name");
  const nameHeadings = document.querySelectorAll(".profile-names .name h1");

  nameHeadings.forEach((heading) => {
    const split = new SplitText(heading, { type: "chars" });
    split.chars.forEach((char) => {
```

### hover-effects/19 — SpencerGabor Magnetic Cards
- **Folder:** `code` · **LOC:** 174 · **Visual:** `assets/visuals/hover-effects/19.jpg`
- **Stack:** GSAP
- **Techniques:** rAF loop, Mouse tracking, Custom cursor
- **Entry files:** `script.js` (119L), `index.html` (21L), `styles.css` (34L)
- **Events:** mousemove, mouseleave
- **Selectors:** `.card`, `.spotlight`, `.cards`
- **Core snippet** (`script.js` L26):
```js
  gsap.set(el, {
    x: layout.x[i],
    y: layout.y[i],
    rotation: layout.rotation[i],
    zIndex: i,
    xPercent: -50,
    yPercent: -50,
  });

  return {
    el,
    restX: layout.x[i],
    restY: layout.y[i],
    restR: layout.rotation[i],
```

### hover-effects/20 — Component Demo
- **Folder:** `files` · **LOC:** 474 · **Visual:** `assets/visuals/hover-effects/20.jpg`
- **Stack:** GSAP, ScrollTrigger
- **Techniques:** Scroll-driven, clip-path, Custom cursor
- **Entry files:** `index.html` (161L), `style.css` (209L), `script.js` (104L)
- **Timing:** durations ['0.25']; eases ['back.out(1.7)']
- **Events:** mouseenter, mouseleave, resize
- **Selectors:** `.folder-preview-img`, `.folder`, `.folder-wrapper`
- **Core snippet** (`script.js` L61):
```js

	folders.forEach(f => f.classList.remove('disabled'))

	gsap.to(folderWrappers[index], {
		y: 25,
		duration: 0.25,
		ease: 'back.out(1.7)',
	})

	images.forEach((img, i) => {
		gsap.to(img, {
			y: '0%',
			rotation: 0,
			duration: 0.25,
```
