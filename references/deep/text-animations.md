# Text Animations — deep notes (17 effects)

Written from the real source + visuals. Fields: What you see · Tags · Stack · How it works · Key code · Tunables/gotchas · Best for. Verify exact numbers in the browser.

### text-animations/1 — On-Scroll Text Motion
- **What you see:** Monospaced technical typography on black background with vertical marquee movement, fading titles, and responsive grid items appearing on scroll.
- **Tags:** scroll-driven, marquee, infinite-scroll, typography, stagger, custom-cursor, grid-reveal
- **Stack:** GSAP, ScrollTrigger, Flip
- **How it works:**
  - Uses GSAP ScrollTrigger `scrub: true` to tie text fade-ins and grid item animations directly to scroll progress.
  - DOM structure features a centered header (`.logo`), vertical grid lists, and marquee tracks.
  - Custom scroll triggers calculate `start: 'clamp(bottom bottom-=10%)', end: 'clamp(center center)'`.
  - Animates CSS properties (`opacity`, `transform: translateY`) on related items when transitioning view sections.
  - Resize event listener re-calculates triggers and layout positions to prevent stale bounding boxes.
- **Key code:**
```js
  gsap.to(logoEl, relatedConfig.logo.fadeOut);
  gsap.fromTo(
    relatedItems,
    relatedConfig.items.initial,
    relatedConfig.items.animate
  );
}

function animateRelatedLeave() {
  gsap.to(logoEl, relatedConfig.logo.fadeIn);
  gsap.to(relatedItems, relatedConfig.items.reverse);
}
```
- **Tunables / gotchas:** Adjust `scrub` smoothing or use `clamp()` in ScrollTrigger start/end to prevent jitter on fast scrolls.
- **Best for:** Technical portfolios, crypto/web3 landing pages, developer documentation sites.

### text-animations/2 — 3D Text Circle Animation | Codrops
- **What you see:** Circular layouts of serif text words spinning in 3D space with smooth mouse dragging and WebGL distortion shaders.
- **Tags:** 3d-text, webgl, threejs, circular-layout, orbit-controls, mouse-tracking, vertex-shader
- **Stack:** GSAP, Three.js, OrbitControls, Vite
- **How it works:**
  - Renders textured text planes arranged radially in a Three.js scene driven by a custom GLSL vertex shader (`text-vertex.glsl`).
  - Implements a lerped scrolling/dragging loop (`lerp(this.y.current, this.y.target, this.y.lerp)`) to calculate rotational velocity.
  - Uniforms (`uSpeed`, `uAmplitude`, `uOpacity`) dynamically warp the geometry vertices based on interaction speed.
  - Listens to pointer events (`mousedown`, `pointermove`, `mouseup`, touch equivalents) to update target offsets.
  - rAF loop continuously updates canvas textures and geometry uniforms.
- **Key code:**
```js
    this.y.current = lerp(this.y.current, this.y.target, this.y.lerp);

    this.scroll.y = this.y.current;

    this.speed.target = (this.y.target - this.y.current) * 0.001;
    this.speed.current = lerp(
      this.speed.current,
      this.speed.target,
      this.speed.lerp
    );
```
- **Tunables / gotchas:** `lerpFactor` (e.g. `0.1`) determines momentum weight; too high causes jitter, too low feels sluggish.
- **Best for:** Immersive agency showcases, interactive art installations, product carousels.

### text-animations/3 — sketch 492
- **What you see:** Physics-influenced typographic line layouts responding dynamically to mouse movement and viewport scaling.
- **Tags:** physics, matter-js, typescript, line-animation, interactive, mouse-tracking, rtf-loop
- **Stack:** GSAP, Three.js, Matter.js, Vite, TypeScript
- **How it works:**
  - Modular TypeScript architecture separating mouse management (`mouseMgr.ts`), display hierarchy (`myDisplay.ts`), and line rendering (`line.ts`).
  - Utilizes GSAP tweens for property interpolation (`gsap.set` + `gsap.to`) driven by custom value objects.
  - Handles responsive scaling via custom viewport height/width helpers (`.js-lvh`, `.js-svh`).
  - Event listeners track touch and mouse interactions across DOM headers and wrappers.
  - Custom animation utility orchestrates completion callbacks and easing curves.
- **Key code:**
```js
    const from: any = {};
    const to: any = {};

    from['val'] = 0;
    gsap.set(target, from);

    to['duration'] = duration;
    if (onComplete != undefined) {
      to['onComplete'] = onComplete;
    }
    to['val'] = 1;

    gsap.to(target, to);
```
- **Tunables / gotchas:** TypeScript strict types require careful casting (`any`) when passing dynamic tween dictionaries to GSAP.
- **Best for:** Experimental design portfolios, interactive typography experiments.

### text-animations/4 — Component Demo
- **What you see:** Minimalist text blocks with subtle cursor tracking and split-word reveal animations on clean white background.
- **Tags:** text-reveal, split-text, minimal, cursor-tracking, scroll-trigger, lightweight
- **Stack:** GSAP, ScrollTrigger, SplitText
- **How it works:**
  - Splits paragraphs into words/chars using GSAP SplitText for granular control.
  - Triggered via ScrollTrigger or pointer events (`pointermove`, `pointerenter`, `pointerleave`).
  - Clean HTML structure with semantic `.text-block` wrappers.
  - Smooth easing without heavy external rendering loops.
- **Key code:**
```html
               Similique pariatur dignissimos porro eius quam doloremque
               et enim velit nobis maxime.
            </p>
         </div>
      </div>
```
- **Tunables / gotchas:** Ensure fonts are fully loaded before initializing SplitText to prevent incorrect line wrapping calculations.
- **Best for:** Editorial articles, luxury brand sites, minimalist portfolios.

### text-animations/5 — On-Scroll Typygraphy Animations | Set 2
- **What you see:** Large headings with 3D perspective tilts, character-by-character reveals, and smooth inertial scrolling powered by Lenis.
- **Tags:** lenis, smooth-scroll, perspective-3d, text-splitting, scroll-driven, stagger, codrops
- **Stack:** GSAP, ScrollTrigger, SplitType, Lenis
- **How it works:**
  - Instantiates Lenis smooth scrolling with `lerp: 0.2` and binds `lenis.on('scroll', ScrollTrigger.update)`.
  - Splits titles into `.char` and `.word` elements for complex staggered timeline animations.
  - Uses CSS 3D perspective (`perspective: 1000px`) combined with rotateX/rotateY scroll triggers.
  - Scrub-enabled ScrollTriggers tie timeline progress directly to scroll position (`start: 'top bottom'`, `end: 'top top'`).
- **Key code:**
```js
    lenis = new Lenis({
		lerp: 0.2,
		smooth: true
	});

    lenis.on('scroll', () => ScrollTrigger.update());

	const scrollFn = (time) => {
		lenis.raf(time);
		requestAnimationFrame(scrollFn);
	};
	
    requestAnimationFrame(scrollFn);
```
- **Tunables / gotchas:** Lenis requires `gsap.ticker` integration or manual rAF calls to avoid stuttering on high-refresh-rate displays.
- **Best for:** High-end typography showcases, landing pages, editorial storytelling.

### text-animations/6 — On-Scroll Typygraphy Animations | Set 2 | Codrops
- **What you see:** Alternate page layouts featuring advanced Codrops typography scroll effects with synchronized smooth scrolling and character rotations.
- **Tags:** codrops, scroll-driven, lenis, character-split, 3d-perspective, stagger, typography
- **Stack:** GSAP, ScrollTrigger, SplitType, Lenis
- **How it works:**
  - Identical architectural setup to Set 2 (`index2.html`, `js/index2.js`, `utils.js`).
  - Applies effect variants (`data-effect16` through `data-effect19`) to control specific transform matrices per character.
  - Utilizes utility helpers for DOM querying and math clamping.
  - Synchronizes ScrollTrigger ticks with Lenis rAF loop.
- **Key code:**
```js
    lenis = new Lenis({
		lerp: 0.2,
		smooth: true
	});

    lenis.on('scroll', () => ScrollTrigger.update());

	const scrollFn = (time) => {
		lenis.raf(time);
		requestAnimationFrame(scrollFn);
	};
	
    requestAnimationFrame(scrollFn);
```
- **Tunables / gotchas:** High DOM node counts from character splitting can impact mobile performance if too many elements animate simultaneously.
- **Best for:** Design agency homepages, interactive editorial spreads.

### text-animations/7 — Matrix Text Matrix Rain Grid Generator
- **What you see:** A dynamic grid of random alphanumeric characters and navigation keywords appearing across multiple streaming text lines on a dark background.
- **Tags:** `text-scramble`, `matrix-rain`, `grid-generator`, `random-characters`, `typewriter`, `canvas-effect`, `dom-manipulation`, `typography`
- **Stack:** Vite, TypeScript, GSAP, Custom display classes
- **How it works:**
  - Creates 30 `.l-line` DOM elements inside `.l-wrapper` via TypeScript main loop.
  - Each line populates `span` elements with random character sequences or navigation keywords.
  - Uses custom `Val` and `Tween` classes with GSAP tweens to animate show rates.
  - Renders dynamically via requestAnimationFrame loop managing text character updates.
- **Key code:**
  ```ts
  const wrapper = document.querySelector('.l-wrapper') as HTMLElement;
  const num = 30;
  for (let i = 0; i < num; i++) {
    const el = document.createElement('div');
    el.classList.add('l-line');
    wrapper.appendChild(el);
    const line = new Line({ el: el }, i == num - 1);
    line.show(1 + i * 0.1);
  }
  ```
- **Key code** (verbatim, `src/line.ts`):
```ts
  public show(d: number = 0): void {
    const t = 1
    Tween.a(this._showRateA, {
      val: [0, 1]
    }, t, d, Tween.ExpoEaseOut)

    Tween.a(this._showRateB, {
      val: [0, 1]
    }, t, d + t * 0.75, Tween.ExpoEaseInOut, null, null, () => {
      this.hide(2)
    }) 
  }
```
- **Tunables / gotchas:** Line count (`num`), character set (`_allTexts`), show delay interval (`i * 0.1`).
- **Best for:** Cyberpunk headers, hacker terminal aesthetics, sci-fi intro screens.

### text-animations/8 — Animated Verbs Headline Effects
- **What you see:** Clean typography headlines (`yelling`, `ghosting`, `sailing`, `shivering`, `fading`, `rocking`) featuring distinct CSS keyframe animations per word/character.
- **Tags:** `text-splitting`, `css-animations`, `keyframes`, `typography`, `hover-effects`, `scoping`, `variable-fonts`, `creative-headings`
- **Stack:** SCSS, SplitType / Splitting.js
- **How it works:**
  - Splits headline text into characters using `data-splitting` attribute and `Splitting()` initialization.
  - Applies CSS custom properties (`--color`, `--dur`, `--del`, `--td`) dynamically via SCSS loops over color palettes.
  - Defines specific `@keyframes` (`fade`, `rise`, `ghost`, `rock`, `sail`) targeting `.char` elements.
  - Uses pseudo-elements (`:after` with `attr(data-char)`) for multi-layered ghosting and sailing distortion effects.
- **Key code:**
  ```scss
  .headline--fade {
    .char {
      --name: fade;
      --dur: 2s;
      --del: calc(var(--distance-percent) * 0.15s);
      --td: ease-in-out;
      transform-origin: 0 100%;
    }
    @keyframes fade {
      50% { opacity: 0; }
    }
  }
  ```
- **Tunables / gotchas:** `--dur`, `--del` multiplier, custom bezier curves, transform origins.
- **Best for:** Typography-heavy landing pages, creative portfolios, bold hero section titles.

### text-animations/9 — SVG Morph Path Animation
- **What you see:** Geometric shapes (triangle, square, circle) smoothly morphing into each other within an SVG container using GSAP timelines.
- **Tags:** `svg-morph`, `morph-svg`, `vector-animation`, `path-morphing`, `geometric-shapes`, `timeline-sequencing`, `yoyo`
- **Stack:** GSAP, MorphSVGPlugin
- **How it works:**
  - Registers `MorphSVGPlugin.convertToPath("circle, rect, polygon")` to convert basic SVG shapes to paths.
  - Constructs a repeating, yoyo-enabled GSAP timeline (`repeat: 20`, `repeatDelay: 0.5`, `yoyo: true`).
  - Sequentially morphs `#triangle`, `#square`, and `#circle` elements into target paths (`#a`, `#b`, `#c`).
  - Applies global defaults with `power2.inOut` easing across all timeline steps.
- **Key code:**
  ```js
  const tl = gsap.timeline({
    repeat: 20, repeatDelay: 0.5, delay: 0.5, yoyo: true,
    defaults: { ease: "power2.inOut" }
  })
  .to("#triangle", { morphSVG: "#a" })
  .to("#square", { morphSVG: "#b" })
  .to("#circle", { morphSVG: "#c" });
  ```
- **Tunables / gotchas:** Repeat count, repeat delay, easing curves, path node consistency in SVG.
- **Best for:** Animated logos, iconography transitions, loading spinners, abstract UI loaders.

### text-animations/10 — Scroll-Driven Flex Gap Expansion
- **What you see:** Rows of text/elements expanding and contracting their flex gap dynamically based on scroll progress via ScrollTrigger and sticky header positioning.
- **Tags:** `scroll-trigger`, `flex-gap`, `sticky-header`, `scroll-driven`, `dynamic-spacing`, `scrub`, `layout-animation`
- **Stack:** GSAP, ScrollTrigger
- **How it works:**
  - Calculates `.sticky-bar` vertical center offset dynamically via `getStickyBarCenter()`.
  - Creates multiple `ScrollTrigger` instances per `.row` with scrub enabled for bidirectional scroll progress mapping.
  - Dynamically computes flex `gap` in `em` units inside `onUpdate` based on `self.progress` and viewport width breakpoints.
  - Adjusts spacing smoothly between minimum and maximum gaps during scroll scrubbing.
- **Key code:**
  ```js
  ScrollTrigger.create({
    trigger: row,
    start: () => `top+=${getStickyBarCenter() - 650} center`,
    end: () => `top+=${getStickyBarCenter() - 450} center`,
    scrub: true,
    onUpdate: (self) => {
      const progress = self.progress;
      const currentGap = 1 + (15 - 1) * progress;
      row.style.gap = `${currentGap}em`;
    }
  });
  ```
- **Tunables / gotchas:** Offset calculations (`-650`, `-450`), min/max gap values, viewport width thresholds (`< 900`).
- **Best for:** Editorial layouts, scrollytelling showcases, dynamic typography pacing, immersive storytelling.

### text-animations/11 — Physics Text Fall-Apart on Scroll
- **What you see:** Text blocks transition from colored staggered highlighting into a pinned scroll section where specific highlighted words break apart into individual characters falling with Matter.js gravity.
- **Tags:** text-splitting, matter-js, physics-drop, scroll-trigger, lenis-smooth-scroll, gsap-timeline, character-animation, sticky-scroll, interactive-typography
- **Stack:** GSAP, ScrollTrigger, SplitType, Lenis, Matter.js
- **How it works:**
  - SplitType `.sticky p` into words; specific `highlightWords` are split into character spans with absolute positioning.
  - Matter.js engine runs with zero gravity initially; ScrollTrigger pins `.sticky` for `4 * window.innerHeight`.
  - At scroll progress >= 0.6, gravity becomes 1 and bodies switch to dynamic, falling toward a static floor.
  - `afterUpdate` event syncs Matter.js body positions back to DOM character element transforms (`translate` and `rotate`).
- **Key code** (verbatim, `script.js`):
```js
	const tl = gsap.timeline({
		scrollTrigger: {
			trigger: '.sticky',
			start: 'top top',
			end: `+=${window.innerHeight * 4}px`,
			pin: true,
			scrub: true,
			onUpdate: self => {
				const isScrollingDown = self.progress > lastProgress
				lastProgress = self.progress
```
- **Tunables / gotchas:** Restitution/friction in Matter bodies; scroll length multiplier (`4 * window.innerHeight`).
- **Best for:** Immersive editorial landing pages, creative storytelling headers.

### text-animations/12 — Next.js 3D Skew Character Reveal
- **What you see:** Characters stagger in with a 3D skew and horizontal translation, triggered either on mount, on scroll enter, or scrubbed via ScrollTrigger.
- **Tags:** text-reveal, nextjs-component, gsap-splittext, scroll-trigger, skew-animation, stagger-effect, react-gsap, 3d-typography
- **Stack:** GSAP, SplitText, ScrollTrigger, `@gsap/react`, Lenis, React
- **How it works:**
  - `AnimatedHeader` wraps children with `ref`, using `SplitText.create` with `lines,words,chars`.
  - Initial state sets chars at `x: 100`, `opacity: 0`, `skewX: 20`.
  - Staggered timeline animates characters back to `x: 0`, `opacity: 1`, `skewX: 0` with `power3.out`.
  - Supports `animateOnScroll` (restart on enter) and `scrub` (tied to scroll position).
- **Key code** (verbatim, `src/components/AnimatedHeader/AnimatedHeader.jsx`):
```js
          tl.to(
            char,
            {
              x: 0,
              opacity: 1,
              skewX: 0,
              ease: "power3.out",
              duration,
            },
            charIndexInLine * stagger,
          );
        });
```
- **Tunables / gotchas:** `stagger` (default 0.05), `duration` (0.65), `skewX` amount; requires `"use client"` in Next.js.
- **Best for:** Reusable design system headers, headline reveals in React applications.

### text-animations/13 — SeventeenAgency Scroll Animation
- **What you see:** Infinite scrolling contact list with dynamic row gap scaling and cycling icon updates triggered by scroll position.
- **Tags:** scroll-driven, marquee, infinite-scroll, dynamic-gap, cursor-follow, icon-cycle, gsap-scrolltrigger, lenis
- **Stack:** GSAP, ScrollTrigger, Lenis
- **How it works:** 
  - Clones container elements to form an infinite vertical ticker via Lenis.
  - Registers multiple `ScrollTrigger` instances per row to scale row gap dynamically based on scroll progress (`onUpdate`).
  - Calculates viewport center distance to swap icons in sequence (`contactIcon.src`) when rows align with the center.
- **Key code:**
```js
ScrollTrigger.create({
  trigger: row,
  start: () => `top+=${getVisualCenter() - 550} center`,
  end: () => `top+=${getVisualCenter() - 450} center`,
  scrub: true,
  onUpdate: (self) => { row.style.gap = `${1 + 9 * self.progress}rem`; },
});
```
- **Tunables / gotchas:** Gap multiplier, trigger offsets, icon array length. Watch for layout thrashing during continuous cloning.
- **Best for:** Creative agency contact sections, footer marquees, portfolio lists.

### text-animations/14 — Progressive Word Transition & Marquee
- **What you see:** Scroll-driven overlapping word transitions in text blocks paired with a velocity-reactive infinite marquee.
- **Tags:** scroll-driven, text-splitting, word-reveal, marquee, velocity-reactive, gsap, splittext, observer
- **Stack:** GSAP, ScrollTrigger, SplitText, Observer
- **How it works:**
  - Uses `Observer` to track wheel/touch scroll velocity and drive marquee tracking speed.
  - Splits paragraphs into words via `SplitText`, staggering word progress over phase intervals (`getWordProgress`).
  - Animates `yPercent` of words across sequential phases tied to global `ScrollTrigger` progress.
- **Key code:**
```js
const animateBlock = (outBlock, inBlock, phaseProgress) => {
  outBlock.words.forEach((word, i) => {
    const p = getWordProgress(phaseProgress, i, outBlock.words.length);
    gsap.set(word, { yPercent: p * 100 });
  });
};
```
- **Tunables / gotchas:** Overlap count, base marquee speed, observer sensitivity. Ensure SplitText cleanup on resize.
- **Best for:** Editorial storytelling, hero intro texts, dynamic feature highlights.

### text-animations/15 — Block Revealer Text Animation (Next.js)
- **What you see:** Solid color block sweep (`block-revealer`) sliding across text lines to reveal them sequentially on scroll.
- **Tags:** text-reveal, clip-path, block-revealer, scroll-driven, nextjs, react, gsap, splittext
- **Stack:** GSAP, ScrollTrigger, SplitText, React, Next.js
- **How it works:**
  - Splits text into lines and wraps each in `.block-line-wrapper` with a sliding `.block-revealer` div.
  - Sets initial state: lines opacity 0, blocks scaleX 0 with left origin.
  - Uses GSAP timeline (`power4.inOut`) to scale block to 1, reveal line, pivot origin to right, and scale block back to 0.
- **Key code:**
```js
const tl = gsap.timeline({ delay: delay + index * stagger });
tl.to(block, { scaleX: 1, duration: duration, ease: "power4.inOut" });
tl.set(line, { opacity: 1 });
tl.set(block, { transformOrigin: "right center" });
tl.to(block, { scaleX: 0, duration: duration, ease: "power4.inOut" });
```
- **Tunables / gotchas:** Stagger timing, block color, transform origin flipping. Make sure SSR wrapper refs are handled correctly.
- **Best for:** Editorial headlines, bold brand statements, landing page intros.

### text-animations/16 — MenuXL Text Displacement Animation
- **What you see:** Words and letters magnetically displace and spring away from the cursor on mouse movement with smooth lerping.
- **Tags:** cursor-follow, magnetic-text, text-displacement, mouse-interaction, interactive-typography, vanilla-js
- **Stack:** vanilla HTML/CSS/JS
- **How it works:**
  - Splits text containers into individual word or letter spans (`.word`, `.letter`).
  - Measures initial bounding rect centers (`originalX`, `originalY`) after a timeout.
  - On `mousemove`, calculates distance to cursor within radius, computing target displacement force and lerping `currentX`/`currentY` in an rAF loop.
- **Key code:**
```js
animatedElements.forEach((element) => {
  element.currentX += (element.targetX - element.currentX) * 0.1;
  element.currentY += (element.targetY - element.currentY) * 0.1;
  element.element.style.transform = `translate(${element.currentX}px, ${element.currentY}px)`;
});
```
- **Tunables / gotchas:** Radius, max displacement, lerp factor. Resize recalibration is necessary if layout shifts.
- **Best for:** Interactive navigation menus, hero headers, portfolio headers.

### text-animations/17 — Smooth Line Reveal Animation (Next.js)
- **What you see:** Clean vertical slide-up reveal of text lines from beneath overflow hidden containers on scroll.
- **Tags:** text-reveal, line-reveal, scroll-driven, overflow-hidden, nextjs, react, gsap, splittext
- **Stack:** GSAP, ScrollTrigger, SplitText, React, Next.js
- **How it works:**
  - Uses `SplitText` with `type: "lines", mask: "lines"` to wrap text lines in clipping containers.
  - Sets initial state of lines to `y: "100%"`.
  - Triggers a GSAP tween (`y: "0%"`, `power4.out`, stagger) once container reaches scroll threshold (`start: "top 75%"`).
- **Key code:**
```js
gsap.to(lines.current, {
  y: "0%",
  duration: 1,
  stagger: 0.1,
  ease: "power4.out",
  scrollTrigger: { trigger: containerRef.current, start: "top 75%", once: true }
});
```
- **Tunables / gotchas:** Stagger duration, ease curves, text-indent preservation on first lines. Revert split on component unmount.
- **Best for:** Corporate landing pages, feature descriptions, article headings.
