# Sliders — deep notes (22 effects)

Written from the real source + visuals. Fields: What you see · Tags · Stack · How it works · Key code · Tunables/gotchas · Best for. Verify exact numbers in the browser.

### sliders/1 — Component Demo
- **What you see:** A continuous horizontal marquee/slider driven by mouse wheel where scrolling smoothly shifts items left, highlighting the active centered item and updating a side preview container with the active image.
- **Tags:** `horizontal-scroll`, `wheel-navigation`, `lerp-smoothing`, `active-item-highlight`, `vanilla-js`, `dynamic-dom`
- **Stack:** vanilla HTML/CSS/JS (`script.js`, `index.html`, `style.css`)
- **How it works:** 
  - Dynamically populates 100 carousel item DOM nodes with image sources on startup.
  - Listens to native `wheel` events to accumulate `lastScrollY` clamped by container `scrollWidth`.
  - Runs a requestAnimationFrame animation loop applying linear interpolation (`lerp`) with factor `0.075` to translate `.carousel-items`.
  - Iterates through items in `checkAndUpdateActiveItem()` using `getBoundingClientRect()` to detect the leftmost visible item, updating active classes and preview image sources.
- **Key code** (`script.js` L53):
```js
function animate() {
	currentX = lerp(currentX, lastScrollY, 0.075)
	carouselItems.style.transform = `translateX(-${currentX}px)`
	checkAndUpdateActiveItem()
	requestAnimationFrame(animate)
}
```
- **Tunables / gotchas:** Lerp factor (default `0.075`) controls momentum weight; wheel sensitivity multiplier on `e.deltaY`.
- **Best for:** Infinite-feeling image carousels, portfolio category feeds, fast horizontal browsing.

### sliders/2 — Atelier Nova Slider
- **What you see:** A sleek editorial slider with bold title typography and smooth clip-path image reveals, transitioning between featured profiles/projects with elegant GSAP timelines.
- **Tags:** `clip-path-reveal`, `editorial-slider`, `text-split`, `gsap-timeline`, `image-transition`, `clickable-navigation`
- **Stack:** GSAP (`script.js`, `style.css`, `index.html`)
- **How it works:**
  - Splits title strings into individual character spans for stagger animations.
  - Renders active slide and next slide preview using dynamic template strings into `.slider`.
  - Initialized with GSAP `.set()` defining polygon clip-paths (`polygon(50% 50%, ...)`) for incoming preview images.
  - `revealNextPreview()` animates clip-path to `polygon(0% 0%, 100% 0%, 100% 100%, 0% 100%)` using `power3.out`.
- **Key code** (`script.js` L77):
```js
function revealNextPreview() {
  gsap.to('.slide-next-img', {
    clipPath: 'polygon(0% 0%, 100% 0%, 100% 100%, 0% 100%)',
    duration: 0.7,
    ease: 'power3.out'
  })
}
```
- **Tunables / gotchas:** Clip-path polygon points, transition durations (`0.7s`), stagger delays on character spans.
- **Best for:** Luxury fashion portfolios, designer lookbooks, high-end agency showcases.

### sliders/3 — Stacked Cards Nature
- **What you see:** A 3D stacked deck of cards where clicking pops the top card down and away with smooth perspective scaling, revealing the next card underneath while titles stagger in.
- **Tags:** `stacked-cards`, `3d-perspective`, `custom-ease`, `card-deck`, `gsap-stagger`, `text-splitting`
- **Stack:** GSAP, CustomEase (`style.css`, `index.html`, `script.js`)
- **How it works:**
  - Registers custom cubic-bezier ease `CustomEase.create('stackEase', '0.83, 0, 0.17, 1')`.
  - `positionCards()` sets initial `y` and `z` translations on `.card` elements with negative stagger.
  - Click event pops top card from array, animates its title chars down (`y: 220`) and card down (`y: '+=160%'`).
  - On completion, prepends card to DOM, resets transforms, and triggers upcoming card title/meta animations.
- **Key code** (`script.js` L22):
```js
  gsap.to(cards, {
    y: index => `${-18 + 18 * index}%`,
    z: index => 18 * index,
    duration: 1,
    ease: 'stackEase',
    stagger: -0.08
  })
```
- **Tunables / gotchas:** Card offset percentages (`18%`), stack depth (`z`), stagger timing (`-0.08`).
- **Best for:** Feature highlights, interactive step guides, testimonial decks.

### sliders/4 — WebGL Slider Pack
- **What you see:** An advanced WebGL shader-driven slider with custom mouse interaction, displacement maps, dynamic canvas text splitting, and responsive raycasting.
- **Tags:** `webgl-slider`, `glsl-shaders`, `threejs`, `raycasting`, `mouse-displacement`, `custom-cursor`, `splitter`
- **Stack:** GSAP, Three.js (`script.js`, `index.html`, `style.css`)
- **How it works:**
  - Instantiates Three.js WebGL renderer, plane geometry (`32x32`), and custom vertex/fragment shader material.
  - Implements custom `Splitter` class measuring text via 2D canvas context for precise multi-line word wrapping.
  - Mouse tracking (`mousemove`) updates normalized vector `nMouse` and raycaster intersection coordinates.
  - Animation loop lerps mouse amplitude uniforms (`uMouseOverAmp`, `uMousePos`) to drive procedural distortion in GLSL.
- **Key code** (`script.js` L316):
```js
		let m = mouseOver ? nMouse : new THREE.Vector2(0, 0);
		this.mouse.lerp(m, this.mouseLerpAmount);
		this.raycaster.setFromCamera(this.mouse, Gl.camera);
		let intersects = this.raycaster.intersectObject(this.mesh);
		if (intersects.length > 0) {
			this.material.uniforms.uMousePos.value = [intersects[0].uv.x, intersects[0].uv.y];
		}
```
- **Tunables / gotchas:** Mesh subdivision density (`32x32`), lerp smoothing weights (`0.08`, `0.1`), shader uniform amplitudes.
- **Best for:** Immersive WebGL showcases, art direction portfolios, interactive experimental experiences.

### sliders/5 — Project Showcase - Scramble Only
- **What you see:** A dark mode project showcase slider featuring cryptographic text scramble animations on titles alongside Three.js / GSAP visual transitions.
- **Tags:** `text-scramble`, `dark-mode`, `project-showcase`, `gsap`, `threejs`, `glitch-effect`
- **Stack:** GSAP, Three.js (`index.html`, `script.js`, `style.css`)
- **How it works:**
  - `scrambleTextAnimation` updates element text nodes on update ticks by replacing unresolved character indices with random glyphs from a preset string.
  - Uses a progress state object `p` driven by GSAP from `0` to `1` with `power2.inOut` easing.
  - Coordinates slide transitions with throttle and touch detection.
- **Key code** (`script.js` L10):
```js
function scrambleTextAnimation(element, finalString, duration = 1.5) {
  const chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()_+-=[]{}|;:,.<>?";
  const state = { p: 0 };

  return gsap.to(state, {
    duration,
    p: 1,
    ease: "power2.inOut",
    onUpdate: () => {
      const len = finalString.length;
      const revealCount = Math.floor(state.p * len);
      let result = "";

      for (let i = 0; i < len; i++) {
        result += i < revealCount
          ? finalString[i]
          : chars[Math.floor(Math.random() * chars.length)];
      }

      element.textContent = result;
    },
    ...
```
- **Tunables / gotchas:** Character set pool length, scramble duration (`1.5s`), throttle delay (`1000ms`).
- **Best for:** Cyberpunk themes, hacker-aesthetic portfolios, tech product launches.

### sliders/6 — Component Demo
- **What you see:** A momentum-based draggable and wheel-controlled horizontal project card slider with responsive sizing, title overlays, and interactive hover states.
- **Tags:** `momentum-scroll`, `draggable-slider`, `mouse-velocity`, `card-carousel`, `touch-support`, `vanilla-js`
- **Stack:** vanilla HTML/CSS/JS (`script.js`, `index.html`, `style.css`)
- **How it works:**
  - Maintains state for `currentX`, `targetX`, `velocity`, and drag coordinates.
  - Dynamically constructs slide elements with image containers, overlays, and project titles from `sliderData`.
  - Handles pointer/touch drag events to update `targetX` offset based on displacement velocity.
  - rAF loop applies `LERP_FACTOR` (`0.05`) to smoothly interpolate `currentX` toward `targetX` and applies `translateX`.
- **Key code** (verbatim, `script.js`):
```js
function animate() {
	state.currentX += (state.targetX - state.currentX) * config.LERP_FACTOR

	updateMovingState()
	updateSlidePositions()
	updateParallax()

	requestAnimationFrame(animate)
}
```
- **Tunables / gotchas:** Lerp factor (`0.05`), max velocity clamp (`150`), mobile vs desktop slide dimensions.
- **Best for:** Agency work carousels, horizontal project showcases, e-commerce product rows.

### sliders/7 — WebGL Slideshow Experimentation
- **What you see:** A full-screen WebGL image slideshow with smooth distortion effects, fluid transitions between slides, and synchronized text animations.
- **Tags:** webgl, threejs, slideshow, image-distortion, glsl, postprocessing, cursor-follow, horizontal-scroll
- **Stack:** Three.js, GSAP, Sass, Vanilla JS
- **How it works:** 
  - Modular class architecture (`App.js`, `Slideshow.js`, `Slide.js`, `Text.js`) managing WebGL planes and DOM overlays.
  - Custom vertex (`vertex.vert`) and fragment (`fragment.frag`) shaders handle UV distortion and transition waves.
  - Post-processing pipeline (`postfx/fragment.frag`) adds screen-space effects during slide changes.
  - Uniform updates via rAF loop driven by lerped mouse coordinates and progress values.
- **Key code** (verbatim, `src/js/components/Slideshow.js`):
```js
  update() {
    this.scroll =
      Math.abs(this.scroll) > LERP_THRESHOLD
        ? lerp(this.scroll, 0, LERP_FRICTION)
        : 0;

    if (!this.activeSlide) {
      this.slides.forEach((slide) => {
        slide.updateTranslation(this.scroll);
        slide.respawn(this.scrollDirection, this.viewportWidth, this.width);
      });
    }
```
- **Tunables / gotchas:** Adjust lerp damping factors in animation loops for snappy or floaty slide momentum; watch canvas sizing on mobile retinas.
- **Best for:** Immersive portfolio showcases, high-end agency homepages, experimental art galleries.

### sliders/8 — Home Page
- **What you see:** A clean, modern HTML/CSS landing page layout with structured typographic hierarchy and responsive containers.
- **Tags:** homepage, landing-page, html5, css3, flexbox, grid, responsive, typography
- **Stack:** HTML5, CSS3
- **How it works:**
  - Semantic HTML structure (`index.html`) with modular section wrappers.
  - Custom CSS styling (`css/dev/app.css`) defining grid/flexbox layouts and variable typography.
  - Clean separation of presentation and layout markup without heavy external JS frameworks.
- **Key code** (verbatim, `css/dev/app.css`):
```css
.marquee-wrapper {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: #fff;
  clip-path: polygon(0% 100%, 100% 100%, 100% 100%, 0% 100%);
}
```
- **Tunables / gotchas:** Static template requires manual wiring if interactive slider behavior is added later.
- **Best for:** Base boilerplate for creative agency sites, marketing pages, portfolio templates.

### sliders/9 — Curved Three.js Slider
- **What you see:** An interactive 3D slider where image planes are curved along a cylindrical or arched path in Three.js space, responding to drag/scroll.
- **Tags:** threejs, curved-slider, 3d-carousel, webgl, drag-interaction, shader-distortion, raf
- **Stack:** Three.js, Vanilla JS, CSS3
- **How it works:**
  - Setup of Three.js Scene, PerspectiveCamera, and WebGLRenderer (`script.js`).
  - Meshes arranged along a curved arc using trigonometric positioning (sine/cosine math).
  - Mouse/touch drag events update uniforms and mesh offsets with linear interpolation (lerp).
  - Custom fragment shader or vertex displacement bends flat textures into curved ribbons.
- **Key code:**
```js
function animate() {
  requestAnimationFrame(animate);
  currentScroll = lerp(currentScroll, targetScroll, 0.1);
  renderer.render(scene, camera);
}
```
- **Tunables / gotchas:** Fine-tune camera FOV and arc radius parameters to prevent mesh clipping at extreme scroll offsets.
- **Best for:** Product carousels, immersive photography portfolios, interactive exhibition galleries.

### sliders/10 — Three Slider Preloader
- **What you see:** A sleek preloader animation preceding a Three.js slider experience, transitioning smoothly from a loading counter/bar into the main 3D scene.
- **Tags:** preloader, loading-screen, threejs, animation, transition, progress-bar, webgl, gsap
- **Stack:** Three.js, GSAP, Vanilla JS, CSS3
- **How it works:**
  - Loading manager tracks texture loading progress and updates DOM progress indicator.
  - GSAP timeline coordinates fade-out of preloader overlay upon `onComplete`.
  - Initialization of Three.js renderer and scene graphs triggered synchronously after load completion.
- **Key code** (verbatim, `script.js`):
```js
const animate = (time = 0) => {
  requestAnimationFrame(animate);
  const deltaTime = lastTime ? (time - lastTime) / 1000 : 0.016;
  lastTime = time;
  globalTime += deltaTime;

  pointLight.color.set(0xffffff);
  const prevPos = currentPosition;

  if (isScrolling) {
    targetPosition += autoScrollSpeed;
    const speedBasedDecay = 0.97 - Math.abs(autoScrollSpeed) * 0.5;
    autoScrollSpeed *= Math.max(0.92, speedBasedDecay);
    if (Math.abs(autoScrollSpeed) < 0.001) autoScrollSpeed = 0;
  }
```
- **Tunables / gotchas:** Ensure fallback timeouts if assets fail to load or fire progress events prematurely.
- **Best for:** Heavy WebGL experiences, immersive sites requiring asset preloading before rendering 3D scenes.

### sliders/11 — WebGL Carousel | Codrops
- **What you see:** A sophisticated WebGL carousel featuring interactive image planes, post-processing effects, and smooth momentum scrolling.
- **Tags:** codrops, webgl, threejs, carousel, postprocessing, modular-js, image-planes
- **Stack:** Three.js, Vanilla JS, CSS
- **How it works:**
  - Modular architecture (`Carousel.js`, `CarouselItem.js`, `Plane.js`, `PostProcessing.js`).
  - `Carousel.js` orchestrates item positioning, raycasting, and scroll offsets.
  - `PostProcessing.js` integrates custom pass shaders (e.g., RGB shift, bloom, or distortion) over the main render target.
- **Key code** (verbatim, `src/three/Carousel.js`):
```js
  const displayItems = (item, index, active) => {
    const piramidalIndex = getPiramidalIndex($items, active)[index]
    gsap.to(item.position, {
      x: (index - active) * (planeSettings.width + planeSettings.gap),
      y: $items.length * -0.1 + piramidalIndex * 0.1
    })
  }
```
- **Tunables / gotchas:** Keep post-processing pass count minimal to maintain stable 60fps performance on mobile GPUs.
- **Best for:** Design showcases, interactive portfolios, editorial image galleries.

### sliders/12 — Crossroads Slideshow
- **What you see:** A grid-based or crossroad-themed image transition slideshow with stylized CSS layout and interactive JavaScript control.
- **Tags:** slideshow, crossroads, grid-layout, css-transitions, dom-animation, interactive, vanilla-js
- **Stack:** Vanilla JS, CSS (Base), HTML5
- **How it works:**
  - DOM-based slideshow controller (`js/demo.js`) listening to navigation click events.
  - CSS base styles (`css/base.css`) establish grid placement and crossfade transitions.
  - State management tracks active slide index and toggles active classes on elements.
- **Key code** (verbatim, `js/demo.js`):
```js
                new TimelineMax({onComplete: resolve})
                .to(this.DOM.imgWrap, duration, {
                    x: tx,
                    ease: Quart.easeInOut
                }, 0)
                .to(this.DOM.imgWrap, duration*.5, {
                    scaleX: 1.3,
                    ease: Quart.easeIn
                }, 0)
                .to(this.DOM.imgWrap, duration*.5, {
                    scaleX: 1,
                    ease: Quart.easeOut
                }, duration*.5) 
```
- **Tunables / gotchas:** Lightweight DOM approach works best for small image sets; avoid heavy DOM reflows with CSS transforms where possible.
- **Best for:** Editorial layouts, simple product showcases, lightweight portfolio transitions.

### sliders/13 — Shapes Slideshow
- **What you see:** A full-screen slideshow where slide images transition with circular clip-path reveals and vertical translation, accompanied by animated titles and numbers.
- **Tags:** slideshow, clip-path, circle-mask, gsap-timeline, image-transition, typography-split, navigation, horizontal-scroll, interactive-hover
- **Stack:** GSAP, imagesLoaded
- **How it works:**
  - Instantiates `Slide` objects from `.slide` elements inside `.slideshow`.
  - On navigation, runs GSAP timelines setting upcoming slide wrapper `y` position and `clipPath` initial state.
  - Hovering slide links animates `clipPath` circles from initial to hover states using expo easing.
  - Coordinates active slide classes and index counters.
- **Key code:**
```js
gsap.timeline({
    onStart: () => upcomingSlide.DOM.el.classList.add('slide--current'),
    onComplete: () => {
        this.isAnimating = false;
        currentSlide.DOM.el.classList.remove('slide--current');
    }
}).set(upcomingSlide.DOM.imgWrap, {
    y: direction === 'next' ? '100%':'-100%',
    clipPath: this.config.clipPath.final
}, 'start')
```
- **Tunables / gotchas:** `clipPath` radius and center percentages; adjust stagger and durations for pacing.
- **Best for:** Editorial showcases, lookbooks, agency portfolio headers.

### sliders/14 — Ripple Displacement Slider
- **What you see:** A WebGL slider where transitions between images distort via liquid ripple shaders, accompanied by split-text sliding titles and descriptions.
- **Tags:** webgl, ripple-effect, shader-displacement, threejs, gsap-splittext, image-distortion, slide-transition, smooth-cursor
- **Stack:** GSAP, SplitText, Three.js
- **How it works:**
  - Renders a full-screen Three.js plane with custom vertex and fragment shaders handling texture crossfading.
  - Uses `SplitText` to split titles into chars/words and descriptions into lines for staggered entrance/exit animations.
  - Uniforms manage `uProgress`, `uWaveFreq`, `uWavePow`, and texture samplers.
  - Click events trigger crossfade progression and text slide animations.
- **Key code** (verbatim, `script.js`):
```js
  rippleTween = gsap.to(uniforms.uProgress, {
    value: rippleConfig.endValue,
    duration: rippleConfig.duration,
    ease: rippleConfig.ease,
    delay: 0.3,
    onUpdate() {
      if (!clickUnlocked && uniforms.uProgress.value > 0.7) {
        clickUnlocked = true;
        currentIndex = nextIndex;
        isTransitioning = false;
      }
    },
    onComplete() {
```
- **Tunables / gotchas:** Wave frequency and amplitude uniforms; texture loading async handling.
- **Best for:** Immersive art direction, high-end portfolio hero sections, digital agency sites.

### sliders/15 — Chromatic Loopscape Slider
- **What you see:** A WebGL scroll-driven slider applying vertical sine wave vertex distortion and modular fractional texture slicing across slide changes.
- **Tags:** webgl, vertex-shader, fragment-shader, scroll-driven, texture-slicing, threejs, distortion, infinite-loop
- **Stack:** Three.js
- **How it works:**
  - Creates a plane geometry (32x32) with a custom vertex shader displacing `pos.z` using `sin(uv.y * 3.14159) * uScrollIntensity`.
  - Fragment shader samples `uCurrentTexture` and `uNextTexture` based on fractional scroll position `fract(uScrollPosition)`.
  - Wheel events update scroll position intensity which drives shader uniforms.
- **Key code:**
```glsl
void main() {
  float normalizedPosition = fract(uScrollPosition);
  vec2 currentUv = vec2(vUv.x, mod(vUv.y - normalizedPosition, 1.0));
  vec2 nextUv = vec2(vUv.x, mod(vUv.y + 1.0 - normalizedPosition, 1.0));
  if (vUv.y < normalizedPosition) {
    gl_FragColor = texture2D(uNextTexture, nextUv);
  } else {
    gl_FragColor = texture2D(uCurrentTexture, currentUv);
  }
}
```
- **Tunables / gotchas:** Mesh subdivision density; scroll sensitivity and dampening factor.
- **Best for:** Experimental web art, audio-visual experiences, immersive storytelling.

### sliders/16 — Circular Thumbnail Wheel Slider
- **What you see:** A 3D circular thumbnail wheel rotating around the viewport center as the user scrolls or drags, updating the active main slide presentation.
- **Tags:** circular-wheel, thumbnail-slider, gsap-set, scroll-driven, math-trig, interactive-wheel, transform-origin
- **Stack:** GSAP, ScrollTrigger
- **How it works:**
  - Calculates polar coordinates (`x = radius * cos(angle) + cx`, `y = radius * sin(angle) + cy`) for thumbnail items.
  - Wheel and touch events update `currentRotationAngle` in a requestAnimationFrame loop.
  - GSAP positions items dynamically along the circular path with responsive radius sizing.
- **Key code** (verbatim, `script.js`):
```js
function animate() {
	currentX += (targetX - currentX) * 0.1

	const totalWidth = totalSlides * slideWidth
	if (currentX > 0) {
		currentX -= totalWidth
		targetX -= totalWidth
	} else if (currentX < -totalWidth) {
		currentX += totalWidth
		targetX += totalWidth
	}
```
- **Tunables / gotchas:** Wheel radius for mobile vs desktop; scroll inertia and damping.
- **Best for:** Image archives, photo galleries, distinctive menu systems.

### sliders/17 — Hop Carousel with SVG/ClipPath
- **What you see:** A high-end editorial carousel featuring custom custom-ease ("hop") slide transitions, dynamic clip-path reveals, and SplitText title animations.
- **Tags:** editorial-carousel, clip-path, custom-ease, splittext, gsap-timeline, slide-transition, typography-animation
- **Stack:** GSAP, CustomEase, SplitText
- **How it works:**
  - Registers custom `hop` easing bezier curve for organic spring physics.
  - Uses `SplitText` on titles to animate characters/words on slide changes.
  - Applies `clip-path` polygon masks expanding from left or right during slide transitions.
- **Key code:**
```js
CustomEase.create('hop', 'M0,0 C0.071,0.505 0.192,0.726 0.318,0.852 0.45,0.984 0.504,1 1,1');
gsap.to(currentSlideImage, {
  x: direction === 'left' ? slideOffset : -slideOffset,
  duration: 1.5,
  ease: 'hop'
});
```
- **Tunables / gotchas:** `slideOffset` scaling on mobile; custom ease control points.
- **Best for:** Luxury brand showcases, architecture portfolios, high-fashion presentations.

### sliders/18 — Voku Image Slider
- **What you see:** A stacked arch-layout image slider where slides scale and shift along an arc as the user scrolls or drags.
- **Tags:** arch-slider, stacked-cards, scroll-driven, gsap-set, touch-drag, transform-scaling, layout-computation
- **Stack:** GSAP
- **How it works:**
  - Computes slide transforms dynamically based on `scrollOffset` and modular gap math.
  - Calculates normalized distance from center to scale down and reposition side cards.
  - Updates element properties (`x`, `y`, `width`, `height`, `zIndex`) via `gsap.set`.
- **Key code:**
```js
function computeSlideTransform(slideIndex, scrollOffset) {
  let wrappedOffsetX = (((slideIndex * SLIDE_GAP - scrollOffset) % trackWidth) + trackWidth) % trackWidth;
  if (wrappedOffsetX > trackWidth / 2) wrappedOffsetX -= trackWidth;
  const scaleFactor = Math.max(1 - Math.abs(wrappedOffsetX / windowWidth), 0.25);
  return { x: wrappedOffsetX, scale: scaleFactor };
}
```
- **Tunables / gotchas:** `SLIDE_GAP`, `ARC_DEPTH`, and `SCROLL_LERP` tuning.
- **Best for:** Card stacks, product showcases, interactive portfolios.

### sliders/19 — Modular Carousel
- **What you see:** A sleek carousel where slide titles and split polygon clip-path images animate across the screen with smooth easing and blend modes.
- **Tags:** carousel, clip-path, gsap, modular, image-reveal, blend-mode, horizontal-scroll
- **Stack:** GSAP
- **How it works:** 
  - DOM structure features `.slide-titles` container and split top/bottom image layers (`.img-top`, `.img-bottom`).
  - CSS uses `clip-path: polygon(...)` to diagonally split image wrappers.
  - JS sequence uses GSAP `gsap.to` for horizontal translation and dynamic image updates.
  - Easing uses custom cubic-bezier curves for smooth staggered reveals.
- **Key code:** (`styles.css` L106):
```css
.img-top {
  position: absolute;
  width: 100%;
  height: 100%;
  clip-path: polygon(85% 0%, 0% 0%, 0% 50%, 85% 50%);
  transition: clip-path 1s cubic-bezier(0.075, 0.82, 0.165, 1);
}
```
- **Tunables / gotchas:** Adjust `clip-path` polygon coordinates for different split angles; ensure image aspect ratios match container bounds.
- **Best for:** Design portfolios, architectural showcases, luxury brand carousels.

### sliders/20 — ThreeJS Infinite Slider
- **What you see:** An infinite WebGL 3D slider with smooth inertia scrolling, image distortion, mouse interaction, and live counter updates.
- **Tags:** threejs, webgl, infinite-slider, drag-scroll, image-distortion, custom-cursor, 3d
- **Stack:** Three.js, Vite
- **How it works:**
  - Sets up a Three.js perspective camera, scene, and WebGLRenderer with custom shader materials.
  - Handles wheel and touch/drag inputs to update scroll position with lerp smoothing.
  - Dynamically updates mesh positions in an infinite looping array based on offset calculations.
  - Custom vertex/fragment shaders apply wave and mouse displacement effects.
- **Key code:** (`script.js` L36):
```js
const renderer = new THREE.WebGLRenderer({
  canvas,
  antialias: true,
  preserveDrawingBuffer: true,
});
renderer.setSize(window.innerWidth, window.innerHeight);
```
- **Tunables / gotchas:** Tune `smoothing`, `wheelSpeed`, and shader uniform values (`distortionStrength`) for desired physics.
- **Best for:** Immersive web experiences, interactive art galleries, high-end agency portfolios.

### sliders/21 — Overlapping Swiper React
- **What you see:** A React/Next.js card slider component featuring smooth momentum scrolling, variable widths, and overlapping card layouts.
- **Tags:** react, nextjs, tailwind, swiper, smooth-scroll, variable-width, cards
- **Stack:** React, Next.js, Swiper, smooothy, Tailwind
- **How it works:**
  - Uses `smooothy` core physics engine wrapped in a client-side React component (`Swiper.jsx`).
  - Sets up ref-based container manipulation with custom lerp factors and bounce limits.
  - Responsive slide sizing based on window width and dynamic offset calculations.
  - Prevents unwanted text selection during drag/scroll interactions.
- **Key code:** (`src/components/Swiper.jsx` L36):
```js
    const slider = new Core(wrapper, {
      infinite: false,
      snap: false,
      variableWidth: true,
      lerpFactor: 0.02,
      speedDecay: 0.97,
```
- **Tunables / gotchas:** Adjust `lerpFactor` and `speedDecay` for momentum feel; ensure Tailwind CSS globals are loaded correctly.
- **Best for:** Testimonial carousels, feature cards, modern SaaS landing pages.

### sliders/22 — DetroitParis Infinite Slider
- **What you see:** An infinite horizontal image slider with exponential sizing growth where slides scale up and flow across the viewport.
- **Tags:** infinite-slider, lerp, exponential-scaling, horizontal-scroll, mouse-tracking, touch-drag
- **Stack:** vanilla HTML/CSS/JS
- **How it works:**
  - Configures exponential growth math (`Math.exp`, `edgeX`) to dynamically size and position slides.
  - Implements rAF animation loop with `lerp` smoothing for scroll and touch inputs.
  - Wraps slide indices continuously for seamless infinite wrapping.
  - Updates DOM element transforms on every frame.
- **Key code** (verbatim, `script.js`):
```js
const left = Math.round(edgeX(streamIndex + scroll, sliderWidth));
const right = Math.round(edgeX(streamIndex + scroll + 1, sliderWidth));
const width = right - left;
const height = width / config.aspect;

setSlideImage(slide, wrap(streamIndex, config.totalSlides) + 1);

slide.style.width = `${width}px`;
slide.style.height = `${height}px`;
slide.style.zIndex = Math.round(right);
slide.style.transform = `translate(${left}px, ${-baselineOffset}px)`;
```
- **Tunables / gotchas:** Adjust `growth` ratio and `minSize` to control scaling curve depth; watch performance with high slide counts.
- **Best for:** Editorial layouts, photography exhibitions, minimal typography sites.
