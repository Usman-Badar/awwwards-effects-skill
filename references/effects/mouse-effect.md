# Mouse Effect — per-effect notes (20 effects)

Auto-extracted facts from the real source (stack, timing, triggers, snippet). Visual: `assets/visuals/<id>.jpg` (2x2 contact sheet of the demo video, time order). Full code: `assets/source/<id>/`.

### mouse-effect/1 — Mouse Image Distortion
- **Folder:** `files` · **LOC:** 404 · **Visual:** `assets/visuals/mouse-effect/1.jpg`
- **README:** # Mouse Image Distortion ## ⚠️ How to run You **cannot** open `index.html` directly by double-clicking it. Browsers block image/texture loading from `file://` URLs (CORS), and ES
- **Stack:** GSAP, Lenis, Three.js
- **Techniques:** GLSL shaders, Lerp/smoothing, rAF loop, Mouse tracking, Blend modes, Easing curves, Custom cursor, Image distortion/displacement
- **Entry files:** `script.js` (235L), `style.css` (74L), `index.html` (53L), `README.md` (42L)
- **Timing:** durations ['0.2']; eases ['power2.out']
- **Shader uniforms:** uDelta, uAmplitude, uTexture, uAlpha
- **Events:** DOMContentLoaded, mousemove, mouseenter, mouseleave, resize
- **Selectors:** `js-scene`, `js-projects`, `.project`
- **Core snippet** (`script.js` L131):
```js
      }

      const geometry = new THREE.PlaneGeometry(1, 1, 15, 15)
      const uniforms = {
         uDelta:     { value: new THREE.Vector2(0, 0) },
         uAmplitude: { value: 0.0005 },
         uTexture:   { value: textures[0] },
         uAlpha:     { value: 0 },
      }
      const material = new THREE.ShaderMaterial({
         vertexShader,
         fragmentShader,
         uniforms,
         transparent: true,
```

### mouse-effect/2 — Split Vignette
- **Folder:** `files` · **LOC:** 280 · **Visual:** `assets/visuals/mouse-effect/2.jpg`
- **Stack:** GSAP, Lenis, Framer Motion/Motion
- **Techniques:** rAF loop, Mouse tracking, clip-path, Custom cursor
- **Entry files:** `script.js` (79L), `index.html` (82L), `style.css` (119L)
- **Timing:** durations ['0.5']; eases ['power3']
- **Events:** DOMContentLoaded, mousemove, mouseenter
- **Selectors:** `[data-vignette]`, `.description__list p`, `.description .vignette img`
- **Core snippet** (`style.css` L21):
```css
   GALLERY — each 120vh section with its own vignette
   ===================================================== */
.gallery {
   position: relative;
   width: 100%;
   height: 120vh;
   /* clip-path: polygon equivalent of inset(0) — clips ALL
      children to the section's bounds.  Crucial: the
      vignette inside is `position: fixed`, but this clip
      restricts where it's *visible* to within this section
      as the user scrolls.  Result: when the section leaves
      the viewport, its vignette is masked away and the
      next section's vignette becomes visible instead. */
   clip-path: polygon(0 0, 0 100%, 100% 100%, 100% 0);
```

### mouse-effect/3 — Cursor Hover Mask — HTML CSS JS GSAP
- **Folder:** `files` · **LOC:** 165 · **Visual:** `assets/visuals/mouse-effect/3.jpg`
- **Stack:** GSAP
- **Techniques:** Mouse tracking, CSS mask, Easing curves, Custom cursor
- **Entry files:** `script.js` (57L), `style.css` (78L), `index.html` (30L)
- **Timing:** durations ['0.18', '0.5', '0.4']; eases ['power2.out', 'back.out(1.7)', 'power3.out']
- **Events:** DOMContentLoaded, mousemove, mouseenter, mouseleave
- **Selectors:** `mask`, `mask-target`
- **Core snippet** (`script.js` L1):
```js
document.addEventListener('DOMContentLoaded', () => {
  const mask = document.getElementById('mask');
  const target = document.getElementById('mask-target');

  let mouse = { x: window.innerWidth / 2, y: window.innerHeight / 2 };
  let size = 40;

  const renderMask = () => {
    gsap.set(mask, {
      webkitMaskPosition: `${mouse.x - size / 2}px ${mouse.y - size / 2}px`,
      maskPosition: `${mouse.x - size / 2}px ${mouse.y - size / 2}px`,
      webkitMaskSize: `${size}px`,
      maskSize: `${size}px`
    });
```

### mouse-effect/4 — Skeleton Fluid Reveal
- **Folder:** `three-skull-main` · **LOC:** 1010 · **Visual:** `assets/visuals/mouse-effect/4.jpg`
- **Stack:** Flip, Three.js, postprocessing, p5.js, Vite, Tailwind, Canvas2D, WebGPU
- **Techniques:** Render-to-texture/FBO, Particles/Points, Lerp/smoothing, rAF loop, Mouse tracking, Marquee/infinite, Canvas drawing, Noise (simplex/perlin), Custom cursor, Image distortion/displacement, Model loading
- **Entry files:** `src/postprocessing/FluidSim.js` (130L), `src/style.css` (168L), `src/utils/MouseTrail.js` (95L), `src/scenes/Scene.js` (81L), `src/utils/CameraRig.js` (70L), `src/postprocessing/PostProcessing.js` (84L)
- **Events:** mousemove, resize, DOMContentLoaded
- **CSS keyframes:** loaderAnim
- **Selectors:** `#app`
- **Core snippet** (`src/scenes/Scene.js` L41):
```js
		const pmremGenerator = new THREE.PMREMGenerator(this.context.renderer);
		const envMap = pmremGenerator.fromScene(new RoomEnvironment()).texture;
		pmremGenerator.dispose();
		return envMap;
	}

	#createScene() {
		const scene = new THREE.Scene();
		scene.fog = new THREE.Fog(0x000000, 1, 3);
		scene.background = new THREE.Color(0x000000);
		scene.environment = this.envMap;
		scene.environmentIntensity = 0.1;

		const light = new THREE.PointLight(0xffffff, 0.75);
```

### mouse-effect/5 — Home Page
- **Folder:** `dist` · **LOC:** 161 · **Visual:** `assets/visuals/mouse-effect/5.jpg`
- **Stack:** vanilla HTML/CSS/JS
- **Techniques:** SVG filter, Custom cursor
- **Entry files:** `css/dev/app.css` (128L), `index.html` (33L)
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

### mouse-effect/6 — Paint Reveal — HTML CSS JS GSAP
- **Folder:** `files` · **LOC:** 190 · **Visual:** `assets/visuals/mouse-effect/6.jpg`
- **Stack:** GSAP, Canvas2D
- **Techniques:** Lerp/smoothing, Mouse tracking, Touch/drag, Stagger, Easing curves, Canvas drawing, Custom cursor
- **Entry files:** `script.js` (81L), `style.css` (80L), `index.html` (29L)
- **Timing:** durations ['0.9']; eases ['power3.out']
- **Events:** DOMContentLoaded, resize, mousemove, touchmove
- **Selectors:** `paint-canvas`, `fallback`, `#text p`
- **Core snippet** (`script.js` L36):
```js

    const numberOfCircles = Math.max(Math.abs(movementX), Math.abs(movementY)) / 10;

    if (previousPosition && numberOfCircles > 0) {
      const x = previousPosition.x;
      const y = previousPosition.y;

      for (let i = 0; i < numberOfCircles; i += 1) {
        const targetX = lerp(x, clientX, (1 / numberOfCircles) * i);
        const targetY = lerp(y, clientY, (1 / numberOfCircles) * i);
        draw(targetX, targetY, 50);
      }
    } else {
      draw(clientX, clientY, 50);
```

### mouse-effect/7 — Rainbow Brush
- **Folder:** `files` · **LOC:** 252 · **Visual:** `assets/visuals/mouse-effect/7.jpg`
- **Stack:** Canvas2D
- **Techniques:** Mouse tracking, Touch/drag, Blend modes, Canvas drawing, Custom cursor
- **Entry files:** `script.js` (131L), `style.css` (86L), `index.html` (35L)
- **Events:** DOMContentLoaded, resize, mousedown, mousemove, mouseup, mouseout
- **Selectors:** `js-canvas`, `js-hint`
- **Core snippet** (`style.css` L41):
```css
   inset: 0;
   z-index: 2;
   display: flex;
   align-items: center;
   justify-content: center;
   padding: 6vw;
   font-size: clamp(56px, 8vw, 140px);
   font-weight: 900;
   line-height: 0.95;
   letter-spacing: -0.01em;
   text-transform: uppercase;
   text-align: center;
   color: #fff;
   pointer-events: none;
```

### mouse-effect/8 — Cursor Pixel Trailing — HTML CSS JS GSAP
- **Folder:** `files` · **LOC:** 156 · **Visual:** `assets/visuals/mouse-effect/8.jpg`
- **Stack:** GSAP
- **Techniques:** Blend modes
- **Entry files:** `script.js` (47L), `style.css` (86L), `index.html` (23L)
- **Timing:** durations ['0.3']; eases ['none']
- **Events:** DOMContentLoaded, mouseenter, resize
- **Selectors:** `grid`
- **Core snippet** (`script.js` L6):
```js

  const colorize = (cell) => {
    if (!cell) return;
    gsap.killTweensOf(cell);
    gsap.set(cell, { backgroundColor: '#000000', opacity: 1 });
    gsap.to(cell, {
      opacity: 0,
      duration: 0.3,
      ease: 'none',
      onComplete: () => {
        gsap.set(cell, { backgroundColor: 'transparent', opacity: 1 });
      }
    });
  };
```

### mouse-effect/9 — Image Trail Effect
- **Folder:** `files` · **LOC:** 227 · **Visual:** `assets/visuals/mouse-effect/9.jpg`
- **Stack:** GSAP
- **Techniques:** Lerp/smoothing, rAF loop, Mouse tracking, Timeline sequencing, Easing curves
- **Entry files:** `script.js` (143L), `index.html` (32L), `style.css` (52L)
- **Timing:** durations ['1', '0.9']; eases ['expo.out', 'power1.out', 'power4.out']
- **Events:** DOMContentLoaded, mousemove
- **Selectors:** `.content__img`, `.content`
- **Core snippet** (`script.js` L61):
```js
      this.imgPosition = 0;
      this.zIndexVal = 1;
      this.threshold = 100;

      requestAnimationFrame(() => this.render());
    }

    render() {
      const distance = getMouseDistance();

      cacheMousePos.x = MathUtils.lerp(cacheMousePos.x || mousePos.x, mousePos.x, 0.1);
      cacheMousePos.y = MathUtils.lerp(cacheMousePos.y || mousePos.y, mousePos.y, 0.1);

      if (distance > this.threshold) {
```

### mouse-effect/10 — Sketch 007: Image Motion Trail (Rotation)
- **Folder:** `files` · **LOC:** 276 · **Visual:** `assets/visuals/mouse-effect/10.jpg`
- **Stack:** GSAP
- **Techniques:** Lerp/smoothing, rAF loop, Mouse tracking, Perspective 3D (CSS), Custom cursor
- **Entry files:** `script.js` (135L), `style.css` (118L), `index.html` (23L)
- **Events:** resize, mousemove
- **Selectors:** `.trail__img`, `.trail`
- **Core snippet** (`script.js` L86):
```js

      this.imgTransforms[i].x = lerp(
        this.imgTransforms[i].x,
        map(cursor.x, 0, winsize.width, this.options.valuesFromTo.x[0], this.options.valuesFromTo.x[1]),
        amt
      );
      this.imgTransforms[i].y = lerp(
        this.imgTransforms[i].y,
        map(cursor.y, 0, winsize.height, this.options.valuesFromTo.y[0], this.options.valuesFromTo.y[1]),
        amt
      );

      this.imgTransforms[i].rz = lerp(
        this.imgTransforms[i].rz,
```

### mouse-effect/11 — Vite App
- **Folder:** `cursor-trail-main` · **LOC:** 379 · **Visual:** `assets/visuals/mouse-effect/11.jpg`
- **Stack:** GSAP, Three.js, OrbitControls, Vite, Tweakpane/dat.gui
- **Techniques:** GLSL shaders, Render-to-texture/FBO, Lerp/smoothing, rAF loop, Mouse tracking, Noise (simplex/perlin), Custom cursor
- **Entry files:** `src/main.js` (223L), `src/shaders/trail/fragment.glsl` (115L), `index.html` (12L), `src/counter.js` (9L), `vite.config.js` (7L), `src/style.css` (10L)
- **Shader uniforms:** uTrailMap, uResolution, uMap, uPointer, uDt, uSpeed, uTime
- **Events:** pointermove, resize, click
- **Core snippet** (`src/main.js` L121):
```js
	fragmentShader: trailFragment,
	uniforms: {
		uResolution: new THREE.Uniform(
			new THREE.Vector2(sizes.width * 0.25, sizes.height * 0.25)
		),
		uMap: new THREE.Uniform(),
		uPointer: new THREE.Uniform(new THREE.Vector2(0, 0)),
		uDt: new THREE.Uniform(0.0),
		uSpeed: new THREE.Uniform(0),
		uTime: new THREE.Uniform(0),
	},
})
const trailMesh = new THREE.Mesh(bgGeometry, trailMaterial)
const sceneTrail = new THREE.Scene()
```

### mouse-effect/12 — The Spirit
- **Folder:** `The-Spirit-master` · **LOC:** 4356 · **Visual:** `assets/visuals/mouse-effect/12.jpg`
- **Stack:** Three.js, OrbitControls, postprocessing
- **Techniques:** GLSL shaders, Render-to-texture/FBO, Particles/Points, Lerp/smoothing, Mouse tracking, Touch/drag, Perspective 3D (CSS), Easing curves, Physics engine, Noise (simplex/perlin), Custom cursor, Image distortion/displacement
- **Entry files:** `src/controls/OrbitControls.js` (717L), `src/index.js` (291L), `src/3d/postprocessing/motionBlur/motionBlur.js` (272L), `src/3d/particles.js` (252L), `app/css/normalize.css` (424L), `src/3d/simulator.js` (199L)
- **Shader uniforms:** u_texture, texturePosition, u_resolution, flipRatio, u_motionTexture, u_motionMultiplier, u_leaning, u_prevModelViewMatrix
- **Events:** mousemove, touchmove, mouseup, contextmenu, mousedown, mousewheel
- **Selectors:** `input[type=`, `.logo`, `.instruction`, `.footer`, `.footer span`, `.mobile`
- **Core snippet** (`src/controls/OrbitControls.js` L91):
```js
    var rotateStart = new THREE.Vector2();
    var rotateEnd = new THREE.Vector2();
    var rotateDelta = new THREE.Vector2();

    var panStart = new THREE.Vector2();
    var panEnd = new THREE.Vector2();
    var panDelta = new THREE.Vector2();
    var panOffset = new THREE.Vector3();

    var offset = new THREE.Vector3();

    var dollyStart = new THREE.Vector2();
    var dollyEnd = new THREE.Vector2();
    var dollyDelta = new THREE.Vector2();
```

### mouse-effect/13 — canvas-cursor
- **Folder:** `canvas-cursor` · **LOC:** 127 · **Visual:** `assets/visuals/mouse-effect/13.jpg`
- **Stack:** Canvas2D
- **Techniques:** Lerp/smoothing, rAF loop, Mouse tracking, Blend modes, Easing curves, Canvas drawing
- **Entry files:** `src/script.js` (67L), `src/style.scss` (52L), `src/index.html` (8L)
- **Events:** mousemove, resize, mouseenter, mouseleave
- **Selectors:** `.js-canvas`, `[data-hover]`
- **Core snippet** (`src/script.js` L16):
```js
const elems = [...document.querySelectorAll('[data-hover]')]

function onResize () {
  width = canvas.width = window.innerWidth
  height = canvas.height = window.innerHeight
}

function render () {
  circle.lastX = lerp(circle.lastX, mouseX, 0.25)
  circle.lastY = lerp(circle.lastY, mouseY, 0.25)
  
  ctx.clearRect(0, 0, width, height)
  ctx.beginPath()
  ctx.arc(circle.lastX, circle.lastY, circle.radius, 0, Math.PI * 2, false)
```

### mouse-effect/14 — satisfying-curly-cursor-3kb-of-vanilla-js-on-canvas
- **Folder:** `satisfying-curly-cursor-3kb-of-vanilla-js-on-canvas` · **LOC:** 127 · **Visual:** `assets/visuals/mouse-effect/14.jpg`
- **Stack:** Canvas2D
- **Techniques:** rAF loop, Mouse tracking, Touch/drag, Canvas drawing, Custom cursor
- **Entry files:** `src/script.js` (91L), `src/style.css` (30L), `src/index.html` (6L)
- **Events:** click, mousemove, touchmove, resize
- **Selectors:** `canvas`
- **Core snippet** (`src/style.css` L11):
```css
    bottom: 10px;
    right: 10px;
    font-size: 18px;
    font-family: sans-serif;
	 background-color: white;
	 padding: 10px;
}
a {
    text-decoration: none;
    color: black;
    margin-left: 1em;
}
a:hover {
    text-decoration: underline;
```

### mouse-effect/15 — shooting-star
- **Folder:** `shooting-star` · **LOC:** 1785 · **Visual:** `assets/visuals/mouse-effect/15.jpg`
- **Stack:** Three.js, OrbitControls, postprocessing, Canvas2D
- **Techniques:** GLSL shaders, Render-to-texture/FBO, Particles/Points, rAF loop, Mouse tracking, Touch/drag, Easing curves, Raycasting, Canvas drawing, Custom cursor
- **Entry files:** `src/script.js` (1745L), `src/style.scss` (38L), `src/index.pug` (2L)
- **Shader uniforms:** uProgress, modelViewMatrix, projectionMatrix, resolution, pixelRatio, timestamp, size, minSize
- **Events:** resize, keydown, pointermove, touchmove
- **Selectors:** `canvas`
- **Core snippet** (`src/script.js` L1276):
```js
    for (var i = 0; i < $a87C$var$COUNT; i++) {
      positions.push(Math.random(), Math.random(), Math.random());
      mouse.push(-1, -1, 0, 0);
      aFront.push(front.x, front.y);
      random.push(Math.random());
    }

    geometry.addAttribute('position', new THREE.Float32BufferAttribute(positions, 3));
    geometry.addAttribute('mouse', new THREE.Float32BufferAttribute(mouse, $a87C$var$MOUSE_ATTRIBUTE_COUNT));
    geometry.addAttribute('aFront', new THREE.Float32BufferAttribute(aFront, $a87C$var$FRONT_ATTRIBUTE_COUNT));
    geometry.addAttribute('random', new THREE.Float32BufferAttribute(random, 1));
    var $puli$$interop$default = $parcel$interopDefault($puli$exports);
    var $v3o$$interop$default = $parcel$interopDefault($v3o$exports);
    var material = this.material = new THREE.RawShaderMaterial({
```

### mouse-effect/16 — gsap-hero-section-with-advanced-image-cursor-trail-effects
- **Folder:** `gsap-hero-section-with-advanced-image-cursor-trail-effects` · **LOC:** 1355 · **Visual:** `assets/visuals/mouse-effect/16.jpg`
- **Stack:** GSAP
- **Techniques:** rAF loop, Mouse tracking, Touch/drag, clip-path, Blend modes, Perspective 3D (CSS), Timeline sequencing, Stagger, Easing curves, Custom cursor
- **Entry files:** `src/script.js` (725L), `src/style.css` (498L), `src/index.html` (132L)
- **Timing:** durations ['0.8']; eases ['power2.out', 'cubic-bezier(0.34, 1.56, 0.64, 1)', 'cubic-bezier(.07,.5,.5,1)']
- **Events:** touchstart, scroll, DOMContentLoaded, mouseover, click, mousemove
- **CSS keyframes:** pulse
- **Selectors:** `.hero-section`, `.speed-indicator`, `[data-effect]`
- **Core snippet** (`src/script.js` L176):
```js
                clip-path: circle(0% at ${pos.x}% ${pos.y}%);
                transition: clip-path ${config.inDuration}ms ${config.easing.reveal};
              `;
          fragment.appendChild(bg);
          fragments.push({
            element: fragment,
            index: i,
            reveal: () => {
              fragment.style.clipPath = `circle(${pos.r}% at ${pos.x}% ${pos.y}%)`;
            },
            collapse: () => {
              fragment.style.clipPath = `circle(0% at ${pos.x}% ${pos.y}%)`;
            }
          });
```

### mouse-effect/17 — text-trail-effect-on-mousemove
- **Folder:** `text-trail-effect-on-mousemove` · **LOC:** 49 · **Visual:** `assets/visuals/mouse-effect/17.jpg`
- **Stack:** GSAP
- **Techniques:** Mouse tracking, Stagger, Easing curves, Custom cursor
- **Entry files:** `style.css` (32L), `script.js` (10L), `index.html` (7L)
- **Timing:** durations -; eases ['power2.inOut']
- **Events:** mousemove
- **Core snippet** (`script.js` L1):
```js
document.addEventListener("mousemove", e => {
  gsap.to(".text", {
    x: e.clientX,
    y: e.clientY,
    stagger: { // wrap advanced options in an object
      each: -0.02,
      ease: "power2.inOut",
    }
  })
})
```

### mouse-effect/18 — Moblinks Interactive Logo
- **Folder:** `files` · **LOC:** 194 · **Visual:** `assets/visuals/mouse-effect/18.jpg`
- **Stack:** GSAP
- **Techniques:** rAF loop, Mouse tracking, CSS mask, Custom cursor
- **Entry files:** `styles.css` (103L), `script.js` (57L), `index.html` (34L)
- **Events:** mousemove, mouseleave
- **Selectors:** `.hero`
- **Core snippet** (`script.js` L41):
```js
  if (cursorTrail.length > BUFFER_SIZE) {
    cursorTrail.shift();
  }

  layers.forEach((layer) => {
    const trailIndex = Math.max(0, cursorTrail.length - 1 - layer.delay);
    const targetPos = cursorTrail[trailIndex];

    layer.current.x += (targetPos.x - layer.current.x) * LERP;
    layer.current.y += (targetPos.y - layer.current.y) * LERP;

    gsap.set(layer.el, {
      x: layer.current.x,
      y: layer.current.y,
```

### mouse-effect/19 — Made With Gsap
- **Folder:** `files` · **LOC:** 252 · **Visual:** `assets/visuals/mouse-effect/19.jpg`
- **Stack:** GSAP
- **Techniques:** Mouse tracking, Touch/drag, Timeline sequencing, Easing curves
- **Entry files:** `assets/script.js` (139L), `assets/style.css` (77L), `index.html` (36L)
- **Timing:** durations ['0.4', '0.3']; eases ['power1.in', 'elastic.out(2, 0.6)', 'back.in(1.1)', 'back.in(']
- **Events:** DOMContentLoaded, mousemove, touchstart, touchmove
- **Selectors:** `.codrops_mwg`, `.medias img`
- **Core snippet** (`assets/script.js` L66):
```js
        root.appendChild(image)
    
        const tl = gsap.timeline({
            onComplete: () => {
                root.removeChild(image);
                tl && tl.kill()
            }
        })
    
        tl.fromTo(image, {
            xPercent: -50 + (Math.random() - 0.5) * 80,
            yPercent: -50 + (Math.random() - 0.5) * 10,
            scaleX: 1.3,
            scaleY: 1.3,
```

### mouse-effect/20 — LukeBaffait Animated Footer
- **Folder:** `files` · **LOC:** 523 · **Visual:** `assets/visuals/mouse-effect/20.jpg`
- **Stack:** GSAP, ScrollTrigger, SplitText, Lenis, Canvas2D
- **Techniques:** rAF loop, Mouse tracking, Scroll-driven, Text splitting, Stagger, Easing curves, Canvas drawing
- **Entry files:** `script.js` (329L), `styles.css` (143L), `index.html` (51L)
- **Timing:** durations ['1', '0.4']; eases ['power3.out', 'power2.in']
- **ScrollTrigger:** `ScrollTrigger.create({ trigger: ".footer-revealer", start: "top 50%", onEnter: animateIn, }` | `ScrollTrigger.create({ trigger: ".footer-revealer", start: "top 85%", onLeaveBack: animateOut, }`
- **Events:** mousemove, load
- **Selectors:** `.footer-header h1`, `.footer-links a, .footer-text p`, `canvas`, `img.ascii-hand`, `footer`, `.footer-hand-img`
- **Core snippet** (`script.js` L1):
```js
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import { SplitText } from "gsap/SplitText";
import Lenis from "lenis";

gsap.registerPlugin(ScrollTrigger, SplitText);

const lenis = new Lenis();
lenis.on("scroll", ScrollTrigger.update);
gsap.ticker.add((time) => lenis.raf(time * 1000));
gsap.ticker.lagSmoothing(0);

const splitHeadingChars = () => {
  const headings = document.querySelectorAll(".footer-header h1");
```
