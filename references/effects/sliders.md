# Sliders — per-effect notes (22 effects)

Auto-extracted facts from the real source (stack, timing, triggers, snippet). Visual: `assets/visuals/<id>.jpg` (2x2 contact sheet of the demo video, time order). Full code: `assets/source/<id>/`.

### sliders/1 — Component Demo
- **Folder:** `files` · **LOC:** 156 · **Visual:** `none`
- **Stack:** vanilla HTML/CSS/JS
- **Techniques:** Lerp/smoothing, rAF loop
- **Entry files:** `script.js` (60L), `index.html` (35L), `style.css` (61L)
- **Events:** wheel
- **Selectors:** `.carousel-items`, `.active-item`, `.carousel-item`, `img`
- **Core snippet** (`script.js` L41):
```js
				}
				item.classList.add('active')
				const src = item.querySelector('img').src
				activeItemImage.src = src
				lastActive = item
				currentLeftmostItem = item
			}
			break
		}
	}
}

function animate() {
	currentX = lerp(currentX, lastScrollY, 0.075)
```

### sliders/2 — Atelier Nova Slider
- **Folder:** `files` · **LOC:** 422 · **Visual:** `assets/visuals/sliders/2.jpg`
- **Stack:** GSAP
- **Techniques:** clip-path, Text splitting, Timeline sequencing, Stagger, Easing curves
- **Entry files:** `script.js` (189L), `style.css` (199L), `index.html` (34L)
- **Timing:** durations ['0.7', '1.5', '0.38', '0.2', '0.85']; eases ['power3.out']
- **Events:** click
- **Selectors:** `span`, `h1`, `.slider`, `.slider-content`, `.slide-active`, `img`
- **Core snippet** (`script.js` L91):
```js
  content.innerHTML = `
    ${createActiveTitle(sliderItems[activeIndex])}
    ${createNextTitle(sliderItems[nextIndex])}
  `

  gsap.set('.slide-next-img', {
    clipPath: 'polygon(50% 50%, 50% 50%, 50% 50%, 50% 50%)',
    width: window.innerWidth <= 640 ? 200 : 250,
    height: window.innerWidth <= 640 ? 280 : 350
  })

  gsap.set('.slider-content-next', {
    top: window.innerWidth <= 640 ? '140px' : '200px'
  })
```

### sliders/3 — Stacked Cards Nature
- **Folder:** `files` · **LOC:** 370 · **Visual:** `assets/visuals/sliders/3.jpg`
- **Stack:** GSAP, CustomEase
- **Techniques:** clip-path, Perspective 3D (CSS), Text splitting, Stagger, Easing curves
- **Entry files:** `style.css` (181L), `index.html` (83L), `script.js` (106L)
- **Timing:** durations ['1', '0.7', '0.45', '0.78', '0.9']; eases ['stackEase', 'power3.out']
- **Events:** DOMContentLoaded, click
- **Selectors:** `.copy h1 span`, `.copy p span`, `.card`, `.slider`
- **Core snippet** (`script.js` L21):
```js

  gsap.to(cards, {
    y: index => `${-18 + 18 * index}%`,
    z: index => 18 * index,
    duration: 1,
    ease: 'stackEase',
    stagger: -0.08
  })
}

function prepareCardText() {
  gsap.set('.copy h1 span', { y: -220 })
  gsap.set('.copy p span', { y: 60, opacity: 0 })
  gsap.set('.slider .card:last-child .copy h1 span', { y: 0 })
```

### sliders/4 — WebGL Slider Pack
- **Folder:** `files` · **LOC:** 1407 · **Visual:** `assets/visuals/sliders/4.jpg`
- **Stack:** GSAP, SplitType/Splitting, CustomEase, Three.js, Next.js, Canvas2D
- **Techniques:** GLSL shaders, Lerp/smoothing, rAF loop, Mouse tracking, Scroll-driven, clip-path, Blend modes, Text splitting, Marquee/infinite, Timeline sequencing, Stagger, Easing curves, Raycasting, Canvas drawing, Custom cursor
- **Entry files:** `script.js` (722L), `index.html` (253L), `style.css` (432L)
- **Timing:** durations ['1', '1.2', '3', '0.8', '1.25']; eases ['expo.out', 'power4.inOut', 'power2.out', 'elastic.out(1, 1)', 'sine.out']
- **Shader uniforms:** uTime, uProgDirection, uMeshSize, uAmplitude, uMouseOverAmp, uRadius, uMousePos, uAnimating
- **Events:** mousemove, mouseenter, mouseleave, mousedown, mouseup, click
- **CSS keyframes:** blink
- **Selectors:** `.slider__image--wrapper`, `vertexShader`, `fragmentShader`, `img`, `.cursor--large`, `.cursor--small`
- **Core snippet** (`script.js` L316):
```js
		let m = mouseOver ? nMouse : new THREE.Vector2(0, 0);
		this.mouse.lerp(m, this.mouseLerpAmount);
		this.raycaster.setFromCamera(this.mouse, Gl.camera);
		let intersects = this.raycaster.intersectObject(this.mesh);
		if (intersects.length > 0) {
			this.material.uniforms.uMousePos.value = [intersects[0].uv.x, intersects[0].uv.y];
		}
		if (mouseOver) {
			this.material.uniforms.uMouseOverAmp.value = THREE.MathUtils.lerp(this.material.uniforms.uMouseOverAmp.value, 1, 0.08);
			this.mouseLerpAmount = THREE.MathUtils.lerp(this.mouseLerpAmount, 0.1, 0.5);
		} else {
			this.material.uniforms.uMouseOverAmp.value = THREE.MathUtils.lerp(this.material.uniforms.uMouseOverAmp.value, 0, 0.08);
			this.mouseLerpAmount = THREE.MathUtils.lerp(this.mouseLerpAmount, 0, 0.5);
		}
```

### sliders/5 — Project Showcase - Scramble Only
- **Folder:** `files` · **LOC:** 703 · **Visual:** `assets/visuals/sliders/5.jpg`
- **Stack:** GSAP, Three.js
- **Techniques:** GLSL shaders, rAF loop, Touch/drag, clip-path, Timeline sequencing, Easing curves, Image distortion/displacement
- **Entry files:** `script.js` (454L), `style.css` (204L), `index.html` (45L)
- **Timing:** durations -; eases ['power4.inOut', 'power2.inOut']
- **Shader uniforms:** uTexture1, uTexture2, uProgress, uResolution, uTexture1Size, uTexture2Size, uTime, uGlobalIntensity
- **Events:** DOMContentLoaded, wheel, touchstart, touchmove, resize
- **Selectors:** `img`, `[data-image-slider-init]`, `[data-featured-image]`, `[data-featured-wrapper]`, `[data-slide-number] span`, `[data-slide-title] h1`
- **Core snippet** (`script.js` L366):
```js
  async function initializeRenderer() {
    const canvas = slider.querySelector("[data-webgl-canvas]");
    state.scene = new THREE.Scene();
    state.camera = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
    state.renderer = new THREE.WebGLRenderer({ canvas, antialias: false, alpha: false });
    state.renderer.setSize(window.innerWidth, window.innerHeight);
    state.renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));

    state.shaderMaterial = new THREE.ShaderMaterial({
      uniforms: {
        uTexture1: { value: null },
        uTexture2: { value: null },
        uProgress: { value: 0.0 },
        uTime: { value: 0.0 },
```

### sliders/6 — Component Demo
- **Folder:** `files` · **LOC:** 472 · **Visual:** `assets/visuals/sliders/6.jpg`
- **Stack:** GSAP, ScrollTrigger
- **Techniques:** rAF loop, Mouse tracking, Touch/drag, Scroll-driven, Custom cursor
- **Entry files:** `script.js` (311L), `style.css` (119L), `index.html` (42L)
- **Events:** click, wheel, touchstart, touchmove, touchend, mousedown
- **Selectors:** `.slide-track`, `img`, `.slider`
- **Core snippet** (`index.html` L26):
```html
      <div class="slide-track"></div>
   </div>
   <footer>
      <p>Animmaster</p>
  
   </footer>
   <!-- ======================= -->

   <!-- Connected libs -->
   <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.1/dist/gsap.min.js"></script>
   <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.1/dist/ScrollTrigger.min.js"></script>

   <!-- Connected script -->
   <script src="script.js"></script>
```

### sliders/7 — WebGL slideshow experimentation
- **Folder:** `files` · **LOC:** 1187 · **Visual:** `assets/visuals/sliders/7.jpg`
- **README:** # WebGL slideshow experimentation ## What Another WebGL UI experimentation based on <a href="https://dribbble.com/shots/14465269-Header-slider-idea" target="_blank" rel="noreferrer">this design</a> by <a href="https://twitter.com/ihrvoje" target="_blank" rel="noreferrer">Hrvoje Grubisic</a>. Photogr
- **Stack:** GSAP, Three.js
- **Techniques:** GLSL shaders, Render-to-texture/FBO, Lerp/smoothing, rAF loop, Mouse tracking, Timeline sequencing, Easing curves, Raycasting, Custom cursor, Image distortion/displacement
- **Entry files:** `src/js/components/Slideshow.js` (293L), `src/js/components/Slide.js` (224L), `src/js/components/App.js` (208L), `src/js/components/Text.js` (119L), `src/index.html` (86L), `docs/index.html` (1L)
- **Timing:** durations ['2.5', '0.5', '1', '0.25']; eases ['power2.out', 'power2.in', 'back.out(3)']
- **Shader uniforms:** u_texture, u_distortionAmount, u_resIn, u_resOut, u_parallax, u_invertion, u_mask, u_color
- **Events:** resize, mousedown, mousemove
- **Selectors:** `js-canvas`
- **Core snippet** (`src/js/components/Slideshow.js` L1):
```js
import {
  Object3D,
  Scene,
  WebGLRenderTarget,
  RGBAFormat,
  PlaneBufferGeometry,
  ShaderMaterial,
  Mesh,
  MeshBasicMaterial,
} from "three";
import gsap from "gsap";
import lerp from "lerp";
import Preload from "preload-it";

```

### sliders/8 — Home Page
- **Folder:** `dist` · **LOC:** 321 · **Visual:** `assets/visuals/sliders/8.jpg`
- **Stack:** vanilla HTML/CSS/JS
- **Techniques:** clip-path, Marquee/infinite, Custom cursor
- **Entry files:** `css/dev/app.css` (252L), `index.html` (69L)
- **CSS keyframes:** marquee
- **Core snippet** (`css/dev/app.css` L151):
```css
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: #fff;
  clip-path: polygon(0% 100%, 100% 100%, 100% 100%, 0% 100%);
}

.marquee-wrapper.t-1 {
  clip-path: polygon(0% 100%, 100% 100%, 100% 0%, 0% 0%);
}

h1 {
```

### sliders/9 — Curved threejs slider
- **Folder:** `files` · **LOC:** 344 · **Visual:** `assets/visuals/sliders/9.jpg`
- **Stack:** Three.js
- **Techniques:** GLSL shaders, rAF loop, Mouse tracking, Touch/drag, Custom cursor
- **Entry files:** `script.js` (218L), `style.css` (105L), `index.html` (21L)
- **Shader uniforms:** uRadius, uTexture
- **Events:** mousedown, mouseup, mousemove, touchstart, touchend, touchmove
- **Selectors:** `canvas.webgl`
- **Core snippet** (`script.js` L6):
```js
const textureLoader = new THREE.TextureLoader();
let textures = [img1, img2, img1, img2].map((url) => textureLoader.load(url));

// Canvas
const canvas = document.querySelector("canvas.webgl");

// Scene
const scene = new THREE.Scene();

// Geometry
const planeWidth = 2.4;
const planeHeight = 3;
const geometry = new THREE.PlaneGeometry(planeWidth, planeHeight, 40, 1);

```

### sliders/10 — Three Slider Preloader
- **Folder:** `files` · **LOC:** 911 · **Visual:** `assets/visuals/sliders/10.jpg`
- **Stack:** Three.js, Tweakpane/dat.gui
- **Techniques:** rAF loop, Mouse tracking, Touch/drag, Blend modes, Marquee/infinite, Easing curves, Custom cursor, Image distortion/displacement
- **Entry files:** `script.js` (636L), `style.css` (245L), `index.html` (30L)
- **Timing:** durations -; eases ['cubic-bezier(0.65, 0, 0.35, 1)']
- **Events:** mousemove, mousedown, mouseup, mouseleave, keydown, wheel
- **CSS keyframes:** noise-animation, fadeIn, fadeOut, pulse
- **Selectors:** `.circle-container`, `.initializing-progress`, `.preloader`, `#canvas, .particles, #titles-container, footer`, `particles`, `canvas`
- **Core snippet** (`script.js` L126):
```js
renderer.setSize(window.innerWidth, window.innerHeight);
renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));

const scene = new THREE.Scene();
scene.background = new THREE.Color(0x000000);
scene.fog = new THREE.FogExp2(0x000000, 0.08);

const camera = new THREE.PerspectiveCamera(50, window.innerWidth / window.innerHeight, 0.1, 100);
camera.position.z = 5;

scene.add(new THREE.AmbientLight(0x404040, 1));
const directionalLight = new THREE.DirectionalLight(0xffffff, 0.5);
directionalLight.position.set(0, 1, 1);
scene.add(directionalLight);
```

### sliders/11 — WebGL Carousel | Codrops
- **Folder:** `webgl-carousel-main` · **LOC:** 721 · **Visual:** `assets/visuals/sliders/11.jpg`
- **Stack:** GSAP, Three.js, R3F, postprocessing, React
- **Techniques:** GLSL shaders, Lerp/smoothing, Marquee/infinite, Easing curves, Custom cursor
- **Entry files:** `src/three/Carousel.js` (181L), `src/style/styles.css` (192L), `src/three/Plane.js` (98L), `src/three/CarouselItem.js` (90L), `public/index.html` (28L), `src/three/PostProcessing.js` (38L)
- **Timing:** durations ['2.5', '0.2', '0.5']; eases ['power3.out']
- **Shader uniforms:** uZoomScale, the, uProgress, uTex, uRes, uImageRes
- **CSS keyframes:** loaderAnim
- **Selectors:** `root`
- **Core snippet** (`src/three/Carousel.js` L66):
```js
  useFrame(() => {
    progress.current = Math.max(0, Math.min(progress.current, 100))

    const active = Math.floor((progress.current / 100) * ($items.length - 1))
    $items.forEach((item, index) => displayItems(item, index, active))
    speed.current = lerp(
      speed.current,
      Math.abs(oldProgress.current - progress.current),
      0.1
    )

    oldProgress.current = lerp(oldProgress.current, progress.current, 0.1)

    if ($post.current) {
```

### sliders/12 — Crossroads Slideshow
- **Folder:** `CrossroadsSlideshow-master` · **LOC:** 1142 · **Visual:** `assets/visuals/sliders/12.jpg`
- **Stack:** Barba, imagesLoaded
- **Techniques:** Lerp/smoothing, rAF loop, Mouse tracking, Blend modes, Marquee/infinite, Stagger, Easing curves, Page transitions (SPA), Custom cursor
- **Entry files:** `js/demo.js` (429L), `css/base.css` (546L), `index.html` (167L)
- **Events:** click, resize, mousemove, mouseenter, mouseleave
- **CSS keyframes:** loaderAnim
- **Selectors:** `.img`, `.content__item-header-title`, `.img--content`, `span`, `.number`, `.caption`
- **Core snippet** (`js/demo.js` L256):
```js
                left: document.querySelector('.grid__item--left'),
                center: document.querySelector('.grid__item--center'),
                right: document.querySelector('.grid__item--right')
            };
            
            this.setVisibleSlides();
            this.calculateGap();
            this.initEvents();

            let mouseMoveVals = {translation: 0, rotation: -8};
            const render = () => {
                //if ( !this.isAnimating ) {
                    mouseMoveVals.translation = MathUtils.lerp(mouseMoveVals.translation, MathUtils.lineEq(-15, 15, winsize.width, 0, mousePos.x), 0.03);
                    //mouseMoveVals.rotation = MathUtils.lerp(mouseMoveVals.rotation, MathUtils.lineEq(-8.5, -7.5, winsize.width, 0, mousePos.x), 0.03);
```

### sliders/13 — Shapes Slideshow | Demo 1
- **Folder:** `ShapesSlideshow-main` · **LOC:** 1663 · **Visual:** `assets/visuals/sliders/13.jpg`
- **Stack:** GSAP, imagesLoaded
- **Techniques:** clip-path, Marquee/infinite, Timeline sequencing, Stagger, Easing curves, Custom cursor
- **Entry files:** `src/js/demo1/slideshow.js` (171L), `src/css/base.css` (379L), `src/js/demo2/slideshow.js` (164L), `src/js/demo4/slideshow.js` (164L), `src/index3.html` (102L), `src/js/demo3/slideshow.js` (159L)
- **Timing:** durations ['1', '0.7', '0.5', '1.5', '0.2']; eases ['expo', 'expo.inOut', 'power3', 'power2.inOut', 'power3.in']
- **Events:** click, mouseenter, mouseleave
- **CSS keyframes:** loaderAnim
- **Selectors:** `.slide`, `.slideshow`, `.slides-nav`, `.slides-nav__button--next`, `.slides-nav__button--prev`, `.slides-nav__index-current`
- **Core snippet** (`src/js/demo1/slideshow.js` L31):
```js
        this.DOM.slides[this.current].classList.add('slide--current');
        // set the initial clip path
        gsap.set(this.slides[this.current].DOM.imgWrap, {clipPath: this.config.clipPath.initial});
        // when hovering over the "explore" link on each slide, we animate the clip path from this.config.clipPath.initial to this.config.clipPath.hover
        for (const slide of this.slides) {
            slide.DOM.link.addEventListener('mouseenter', () => {
                gsap.killTweensOf(slide.DOM.imgWrap);
                gsap.to(slide.DOM.imgWrap, {
                    duration: 1,
                    ease: 'expo',
                    clipPath: this.config.clipPath.hover
                });
            });
            slide.DOM.link.addEventListener('mouseleave', () => {
```

### sliders/14 — Ripple Displacement Slider
- **Folder:** `ripple-displacement-slider` · **LOC:** 505 · **Visual:** `assets/visuals/sliders/14.jpg`
- **Stack:** GSAP, SplitText, Three.js
- **Techniques:** GLSL shaders, rAF loop, Blend modes, Text splitting, Timeline sequencing, Stagger, Easing curves, Image distortion/displacement
- **Entry files:** `script.js` (266L), `shaders.js` (95L), `styles.css` (93L), `slides.js` (26L), `index.html` (25L)
- **Timing:** durations ['0.6', '0.5', '0.8', '3.0']; eases ['power2.out', 'power2.inOut']
- **Shader uniforms:** uTexCurrent, uTexNext, uProgress, uResolution, uImageRes, uWaveFreq, uWavePow, uWaveWidth
- **Events:** resize, click
- **Selectors:** `.slide-content`, `.slider`, `.slide-title h1`, `.slide-description p`
- **Core snippet** (`script.js` L151):
```js
  uBoostStrength: { value: rippleConfig.boostStrength },
  uCrossfadeWidth: { value: rippleConfig.crossfadeWidth },
  uMobile: { value: window.innerWidth <= 1000 ? 1.0 : 0.0 },
};

const material = new THREE.ShaderMaterial({
  vertexShader,
  fragmentShader,
  uniforms,
  transparent: true,
});

const plane = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), material);
scene.add(plane);
```

### sliders/15 — Component Demo
- **Folder:** `files` · **LOC:** 513 · **Visual:** `assets/visuals/sliders/15.jpg`
- **Stack:** Three.js
- **Techniques:** GLSL shaders, rAF loop, clip-path
- **Entry files:** `script.js` (355L), `style.css` (110L), `index.html` (48L)
- **Shader uniforms:** uScrollIntensity, uCurrentTexture, uNextTexture, uScrollPosition
- **Events:** resize, wheel
- **Selectors:** `.container`, `project-title`, `project-link`
- **Core snippet** (`script.js` L161):
```js

const geometry = new THREE.PlaneGeometry(
	dimensions.width,
	dimensions.height,
	32,
	32,
)

const material = new THREE.ShaderMaterial({
	vertexShader,
	fragmentShader,
	side: THREE.DoubleSide,
	uniforms: {
		uScrollIntensity: { value: scrollIntensity },
```

### sliders/16 — Component Demo
- **Folder:** `files` · **LOC:** 326 · **Visual:** `assets/visuals/sliders/16.jpg`
- **Stack:** GSAP, ScrollTrigger
- **Techniques:** rAF loop, Scroll-driven
- **Entry files:** `script.js` (218L), `style.css` (76L), `index.html` (32L)
- **Events:** wheel, DOMMouseScroll, scroll, resize
- **Selectors:** `.slide`, `.slider`, `.slide-title`, `.thumbnail-wheel`, `img`, `.thumbnail-item`
- **Core snippet** (`script.js` L171):
```js
	thumbnails.forEach(thumbnail => {
		const baseAngle = parseFloat(thumbnail.dataset.angle)
		const radius = isMobile ? 150 : 350
		const currentAngle = baseAngle + (currentRotationAngle * Math.PI) / 180

		const x = radius * Math.cos(currentAngle) + window.innerWidth / 2
		const y = radius * Math.sin(currentAngle) + window.innerHeight / 2 - 25

		gsap.set(thumbnail, {
			x: x,
			y: y,
			rotation: 0,
			transformOrigin: 'center center',
		})
```

### sliders/17 — Component Demo
- **Folder:** `files` · **LOC:** 484 · **Visual:** `assets/visuals/sliders/17.jpg`
- **Stack:** GSAP, SplitText, CustomEase
- **Techniques:** clip-path, SVG filter, Text splitting, Easing curves, Custom cursor
- **Entry files:** `script.js` (224L), `style.css` (191L), `index.html` (69L)
- **Timing:** durations ['1.5', '2', '2.5']; eases ['hop', 'power3.out', 'power1.out']
- **Events:** click, resize, DOMContentLoaded
- **Selectors:** `.word`, `.carousel`, `.carousel-images`, `.prev-btn`, `.next-btn`, `.title`
- **Core snippet** (`script.js` L181):
```js
	gsap.to(currentSlideImage, {
		x: direction === 'left' ? slideOffset : -slideOffset,
		duration: 1.5,
		ease: 'hop',
	})

	gsap.fromTo(
		newSlideImgContainer,
		{
			clipPath:
				direction === 'left'
					? 'polygon(0% 0%, 0% 0%, 0% 100%, 0% 100%)'
					: 'polygon(100% 0%, 100% 0%, 100% 100%, 100% 100%)',
		},
```

### sliders/18 — Voku Image Slider
- **Folder:** `files` · **LOC:** 208 · **Visual:** `assets/visuals/sliders/18.jpg`
- **Stack:** GSAP
- **Techniques:** rAF loop, Touch/drag
- **Entry files:** `script.js` (156L), `styles.css` (37L), `index.html` (15L)
- **Events:** wheel, touchstart, touchmove, resize
- **Selectors:** `.slider`, `slide-title`
- **Core snippet** (`script.js` L76):
```js
  };
}

function layoutSlides(scrollOffset) {
  slideElements.forEach((slideEl, i) => {
    const { x, y, width, height, zIndex } = computeSlideTransform(
      i,
      scrollOffset,
    );
    gsap.set(slideEl, { x, y, width, height, zIndex });
  });
}

layoutSlides(0);
```

### sliders/19 — Modular Carousel
- **Folder:** `modular-slider` · **LOC:** 275 · **Visual:** `assets/visuals/sliders/19.jpg`
- **Stack:** GSAP
- **Techniques:** clip-path, Blend modes, Stagger, Easing curves
- **Entry files:** `styles.css` (153L), `script.js` (82L), `index.html` (40L)
- **Timing:** durations ['2']; eases ['power4.out', 'cubic-bezier(0.075, 0.82, 0.165, 1)']
- **Events:** DOMContentLoaded, click
- **Selectors:** `.title`, `.img-top`, `.img-bottom`, `img`
- **Core snippet** (`styles.css` L106):
```css
  position: absolute;
  width: 100%;
  height: 100%;
  clip-path: polygon(85% 0%, 0% 0%, 0% 50%, 85% 50%);
  transition: clip-path 1s cubic-bezier(0.075, 0.82, 0.165, 1);
}

.img-bottom {
  position: absolute;
  width: 100%;
  height: 100%;
  clip-path: polygon(100% 50%, 15% 50%, 15% 100%, 100% 100%);
  transition: clip-path 1s cubic-bezier(0.075, 0.82, 0.165, 1);
}
```

### sliders/20 — ThreeJS Infinite Slider
- **Folder:** `files` · **LOC:** 416 · **Visual:** `assets/visuals/sliders/20.jpg`
- **Stack:** Three.js, Vite
- **Techniques:** rAF loop, Mouse tracking, Touch/drag, Custom cursor, Image distortion/displacement
- **Entry files:** `script.js` (342L), `styles.css` (42L), `index.html` (20L), `vite.config.js` (12L)
- **Events:** wheel, touchstart, touchmove, touchend, mousedown, mousemove
- **Selectors:** `canvas`, `p#slide-title`, `p#slide-count`
- **Core snippet** (`script.js` L36):
```js
const counterElement = document.querySelector("p#slide-count");

const renderer = new THREE.WebGLRenderer({
  canvas,
  antialias: true,
  preserveDrawingBuffer: true,
});
renderer.setSize(window.innerWidth, window.innerHeight);
renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));

const scene = new THREE.Scene();
scene.background = new THREE.Color(0x141414);

const camera = new THREE.PerspectiveCamera(
```

### sliders/21 — overlapping-swiper-master
- **Folder:** `overlapping-swiper-master` · **LOC:** 271 · **Visual:** `assets/visuals/sliders/21.jpg`
- **README:** This is a [Next.js](https://nextjs.org) project bootstrapped with [`create-next-app`](https://github.com/vercel/next.js/tree/canary/packages/create-next-app). ## Getting Started First, run the development server: ```bash
- **Stack:** Swiper, React, Next.js, Tailwind
- **Techniques:** rAF loop, Marquee/infinite
- **Entry files:** `src/components/Swiper.jsx` (144L), `README.md` (36L), `src/app/layout.js` (30L), `src/app/globals.css` (20L), `eslint.config.mjs` (16L), `src/app/page.js` (12L)
- **Events:** selectstart
- **Core snippet** (`src/components/Swiper.jsx` L36):
```js
    const slider = new Core(wrapper, {
      infinite: false,
      snap: false,
      variableWidth: true,
      lerpFactor: 0.02,
      speedDecay: 0.97,
      bounceLimit: 0,
      setOffset: ({ itemWidth, totalWidth}) =>{
        const gap = window.innerWidth * 0.02;
        const lastSlideOffset = (slidesData.length -1) * (itemWidth + gap);
        return totalWidth - lastSlideOffset;
      },
      onUpdate: (instance)=>{
        const vwOffset = window.innerWidth * .1
```

### sliders/22 — DetroitParis Infinite Slider
- **Folder:** `files` · **LOC:** 203 · **Visual:** `assets/visuals/sliders/22.jpg`
- **Stack:** vanilla HTML/CSS/JS
- **Techniques:** Lerp/smoothing, rAF loop, Mouse tracking, Touch/drag, Custom cursor
- **Entry files:** `script.js` (130L), `styles.css` (56L), `index.html` (17L)
- **Events:** wheel, touchstart, touchmove, touchend, pointerdown, pointermove
- **Selectors:** `.slider`, `img`
- **Core snippet** (`script.js` L1):
```js
const config = {
  totalSlides: 10,
  lerp: 0.075,
  scrollSpeed: 3.5,
  minSize: 0.1,
  growth: 0.25,
  aspect: 1 / 1.25,
  baseline: 0.0,
};

const slider = document.querySelector(".slider");

const growthRatio = Math.exp(config.growth);

```
