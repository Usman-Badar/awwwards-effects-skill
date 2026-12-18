# Hero Animations — deep notes (26 effects)

Written from the real source + visuals. Fields: What you see · Tags · Stack · How it works · Key code · Tunables/gotchas · Best for. Verify exact numbers in the browser.

### hero-animations/1 — Aurela Loader
- **What you see:** Letters slide up into view while an underlying box and growing image expand horizontally, revealing a full-screen hero image.
- **Tags:** loader, text-reveal, stagger, clip-path-reveal, growing-image, timeline-sequencing, easing-curves, landing-page
- **Stack:** GSAP
- **How it works:** 
  - GSAP timeline coordinates letter stagger (`yPercent: 100` to `0`), box expansion (`0em` to `1em`), and growing image width (`0%` to `100%`).
  - Uses `expo.inOut` easing with duration `1.25s`.
  - Container toggles visibility on timeline start.
- **Key code** (verbatim, `script.js`):
```js
  const tl = gsap.timeline({
    defaults: {
      ease: "expo.inOut",
    },
    onStart: () => {
      container.classList.remove("is--hidden");
    }
  });
```
- **Tunables / gotchas:** Adjust `stagger` and box width scaling for pacing; ensure parent containers have `overflow: hidden`.
- **Best for:** Brand intros, high-end agency loaders.

### hero-animations/2 — Aurelia Moreau
- **What you see:** Cycling title labels blur and slide vertically while a background tile strip and image veil animate smoothly.
- **Tags:** text-split, blur-slide, timeline-sequencing, staggers, veil-reveal, image-strip, clip-path, fashion-portfolio
- **Stack:** GSAP
- **How it works:**
  - Custom `splitWords` function wraps text in `.word-mask` spans with `.word` inners.
  - GSAP timeline coordinates word rises, blur filters, and veil transitions using `power3.inOut`.
  - Iterates through label arrays to coordinate cycling entry states.
- **Key code** (verbatim, `script.js`):
```js
	const tl = gsap.timeline({ delay: 0.5 })

	/* 1. Labels cycle — blur + slide version */
	labels.forEach((label, index) => {
		if (index === 0) return

		tl.to(
			labels[index - 1],
			{
				yPercent: -100,
				opacity: 0,
				filter: 'blur(8px)',
				duration: 0.6,
				ease: EASE,
			},
```
- **Tunables / gotchas:** Blur filter performance on mobile; ensure word-mask has proper line height and clipping.
- **Best for:** Fashion lookbooks, editorial portfolios.

### hero-animations/3 — Next Timeline
- **What you see:** Stacked grid images reveal sequentially via vertical `clip-path` inset clipping while logo and hero title words rise up.
- **Tags:** clip-path-inset, stagger, text-split, logo-reveal, timeline-sequencing, power-easing, image-grid
- **Stack:** GSAP
- **How it works:**
  - Sets initial image clip paths to `inset(0% 0% 100% 0%)`.
  - Animates `clip-path` to `inset(0% 0% 0% 0%)` with `power1.out` stagger `0.25`.
  - Splits logo and hero text into wrapped word spans, animating `yPercent` from `110` to `0`.
- **Key code:**
```js
gsap.set(images, { clipPath: "inset(0% 0% 100% 0%)" });
const introTl = gsap.timeline();
introTl.to(images, {
  clipPath: "inset(0% 0% 0% 0%)",
  duration: 1,
  delay: 0.35,
  stagger: { each: 0.25, ease: "power1.out" }
});
```
- **Tunables / gotchas:** Clip-path rendering bugs in older browsers; keep image aspect ratios consistent.
- **Best for:** Photography portfolios, creative studio entry screens.

### hero-animations/4 — AURELIA — Premium Motion Studio
- **What you see:** Central title spacing tightens, followed by a horizon peel shutter split where top and bottom cream bars slide away to reveal a background video and hero text.
- **Tags:** horizon-peel, shutter-split, video-background, text-spacing, timeline-sequencing, power-easing, studio-intro
- **Stack:** GSAP
- **How it works:**
  - Initial letter spacing (`0.3em`) snaps down while video scales from `1.15` to `1`.
  - Cream shutter halves slide up and down from the center seam.
  - Hero words rise into view inside overflow-hidden containers.
- **Key code** (verbatim, `script.js`):
```js
    tl.to(halfTop, {
       yPercent: -100,
       duration: 1.3,
       ease: 'power3.inOut',
    }, '+=0.2')

    tl.to(halfBot, {
       yPercent: 100,
       duration: 1.3,
       ease: 'power3.inOut',
    }, '<')
```
- **Tunables / gotchas:** Shutter panel alignment on resize; ensure video autoplay and muted attributes are set.
- **Best for:** Motion design agencies, reel hero sections.

### hero-animations/5 — Awesome Preloader
- **What you see:** A full-screen SVG curved preloader shape morphs upward while multilingual greeting words cycle rapidly before revealing the page content.
- **Tags:** svg-preloader, path-morphing, word-cycle, svg-curve, delayed-call, page-reveal, international-greeting
- **Stack:** GSAP
- **How it works:**
  - Dynamically computes SVG quadratic bezier path `d` attribute based on window dimensions.
  - Cycles through greeting words array via `gsap.delayedCall`.
  - Animates SVG path curve flattening, hides preloader, and fades in page content.
- **Key code:**
```js
function getPaths() {
  const initialPath = `M0 0 L${dimension.width} 0 L${dimension.width} ${dimension.height} Q${dimension.width / 2} ${dimension.height + 300} 0 ${dimension.height} L0 0`;
  const targetPath = `M0 0 L${dimension.width} 0 L${dimension.width} ${dimension.height} Q${dimension.width / 2} ${dimension.height} 0 ${dimension.height} L0 0`;
  return { initialPath, targetPath };
}
```
- **Tunables / gotchas:** SVG path calculation on window resize; duration tuning for greeting word count.
- **Best for:** Multilingual agency websites, immersive brand loaders.

### hero-animations/6 — AWWARDS PAGE REVEAL
- **What you see:** Minimal corner typography elements fade and slide in from above before shifting positions into corner frames as the main content or video background reveals.
- **Tags:** layout-reveal, corner-typography, timeline-sequencing, stagger, power-easing, minimal-intro, awwwards-style
- **Stack:** GSAP
- **How it works:**
  - GSAP timeline initiates `.letter` elements with `y: -20` and `opacity: 0`.
  - Staggered entry animation with `power3.inOut` easing (`duration: 0.6`, `stagger: 0.1`).
  - Subsequent timeline steps reposition corner letters and reveal underlying panels.
- **Key code:**
```js
const tl = gsap.timeline();
tl.from(".letter", {
  y: -20,
  opacity: 0,
  duration: 0.6,
  ease: "power3.inOut",
  stagger: 0.1
});
```
- **Tunables / gotchas:** Absolute positioning of corner elements across screen sizes; z-index stacking of reveal panels.
- **Best for:** Minimalist portfolios, award submission entries.

### hero-animations/7 — Capsule 1v1 Preloader + Hero
- **What you see:** A loader with percentage and progress bar scales up, followed by staggered character reveals for the logo, footer, and a dramatic hero title. The background hero image zooms out while text slides up from masked containers.
- **Tags:** preloader, progress-bar, text-split, mask-reveal, hero-zoom, gsap, stagger
- **Stack:** GSAP
- **How it works:** 
  - Custom DOM helper functions (`splitCharsInline`, `splitLinesSimple`, `splitWordsToLines`) wrap text nodes in overflow-hidden masks.
  - GSAP sets initial hidden states (`xPercent: 100`, `yPercent: 100`, `scale: 1.5`).
  - A simulated stepped progress counter animation drives `.preloader-progress-bar` scaleX from 0 to 1 via `power3.out`.
  - Main timeline orchestrates scale transitions and character reveals (`xPercent: 0`, `yPercent: 0`) using `power4.inOut` and `power4.out`.
- **Key code:**
```js
  const tl = gsap.timeline({ delay: 0.35 });

  tl.to(".preloader-progress", {
      scale: 1,
      duration: 0.9,
      ease: "power4.out"
    })
    .to(logoChars, {
      xPercent: 0,
      stagger: 0.05,
      duration: 1,
      ease: "power4.inOut",
    }, "<");
```
- **Tunables / gotchas:** Adjust `counterSteps` and step duration for loader pacing; ensure container elements have `overflow: hidden` so masked text slides smoothly.
- **Best for:** High-end agency homepages and immersive landing pages with brand intros.

### hero-animations/8 — Component Demo
- **What you see:** A preloader counting up with vertical slot-machine digit columns, followed by a growing progress bar and a polygon clip-path expansion revealing background hero imagery. Navigation and headline letters slide into view as the preloader hides.
- **Tags:** preloader, slot-machine-counter, clip-path-reveal, image-scale, stagger, gsap
- **Stack:** GSAP
- **How it works:**
  - Dynamically builds digit DOM elements (`.num`) inside `.digit-3` for vertical slot-machine scrolling.
  - Uses `gsap.to` on digit containers with `power2.inOut` to scroll numbers upward.
  - Animates `.progress-bar` width and opacity to signal completion before setting preloader `display: none`.
  - Expands image container via `clip-path: polygon(...)` and scales hero wrapper (`scale: 1.3`).
- **Key code:**
```js
	gsap.to('.hero-imgs > img', {
		clipPath: 'polygon(100% 0%, 0% 0%, 0% 100%, 100% 100%)',
		duration: 1,
		ease: 'power4.inOut',
		stagger: 0.25,
		delay: 9,
	})
```
- **Tunables / gotchas:** Coordinate exact delays between the number roll, progress bar completion, and hero entrance; ensure image aspect ratios fit the polygon clip region.
- **Best for:** Product launch reveals, interactive UI components, and branded portfolios.

### hero-animations/9 — Component Demo
- **What you see:** A numeric percentage preloader increments to 100 while background framing scales. Once complete, the counter digits slide away, and a polygon clip-path on the `.hero-bg` opens up from a centered box to full screen while background imagery zooms.
- **Tags:** preloader, numeric-counter, clip-path-zoom, custom-ease, split-text, gsap
- **Stack:** GSAP, ScrollTrigger, SplitText, CustomEase
- **How it works:**
  - Registers `CustomEase.create('hop', '0.9, 0, 0.1, 1')` for signature bouncy deceleration.
  - Animate counter object value from 0 to 100 using `onUpdate` to update text content.
  - Splits text elements into characters and words using `SplitText.create`.
  - Animates `.hero-bg` through multiple `clip-path` polygon states combined with image scaling under the `hop` ease.
- **Key code:**
```js
	tl.to(
		'.hero-bg',
		{
			clipPath: 'polygon(35% 35%, 65% 35%, 65% 65%, 35% 65%)',
			duration: 1.5,
			ease: 'hop',
		},
		4.5,
	)
```
- **Tunables / gotchas:** CustomEase syntax requires `gsap.registerPlugin(CustomEase)`; clip-path polygon coordinates must be valid percentages to avoid layout distortion.
- **Best for:** Editorial showcases, immersive hero sections, and high-impact agency sites.

### hero-animations/10 — Component Demo
- **What you see:** Sophisticated split-text preloader where characters morph and slide between intro and outro titles using custom easing. Tags and structural elements animate smoothly into place as the overlay transitions.
- **Tags:** text-morph, split-text, custom-ease, preloader, overlap-transition, gsap
- **Stack:** GSAP, ScrollTrigger, SplitText, CustomEase
- **How it works:**
  - Creates custom ease `'hop'` (`.8, 0, .3, 1`) for snappy transitions.
  - Iterates over title and tag selectors, applying `SplitText` to generate nested `.word` and `.char` spans.
  - Sets initial transformed states for `.first-char` and `.char` elements (position, scale, font weight).
  - Orchestrates main timeline sequences to reveal, hide, and reposition character spans with precise staggers.
- **Key code:**
```js
	const tl = gsap.timeline({ defaults: { ease: 'hop' } })
	const tags = gsap.utils.toArray('.tag')

	tags.forEach((tag, index) => {
		tl.to(
			tag.querySelectorAll('p .word'),
			{
				y: '0%',
				duration: 0.75,
			},
			0.5 + index * 0.1,
		)
	})
```
- **Tunables / gotchas:** `SplitText` requires a paid GSAP Club membership in production environments; responsive checks (`window.innerWidth <= 1000`) adjust font sizes and transforms for mobile layouts.
- **Best for:** Typography-heavy landing pages, creative developer portfolios, and brand storytelling.

### hero-animations/11 — Entrance Animation for Images | Demo 3
- **What you see:** Images fan out or stack in 3D circular/card formations with blur transition effects and rotating layouts.
- **Tags:** image-trail, 3d-perspective, card-stack, stagger, rotation, entrance-animation, cursor-follow, gsap-flip
- **Stack:** GSAP, Flip, imagesLoaded
- **How it works:** 
  - Initializes card arrangements in spatial coordinates with CSS 3D perspective.
  - GSAP timelines orchestrate entrance blur and scale transformations.
  - Random intervals trigger 3D card rotations (`rotateY: "+=180"`).
  - Uses `imagesLoaded` to guarantee asset readiness before sequence start.
- **Key code:**
```js
        .to(cardList, {
          repeat: -1,
          duration: 2,
          onRepeat: () => {
            gsap.to(cardList[Math.floor(Math.random() * count)], {
              rotateY: "+=180",
            });
          }
        });
```
- **Tunables / gotchas:** Watch out for heavy 3D rendering on mobile devices; tune blur radius and stagger interval.
- **Best for:** High-fashion landing pages, portfolio splash screens, and creative agency hero sections.

### hero-animations/12 — Repetitive Typography Animation | Codrops
- **What you see:** Multiple rows of scrolling/marquee typography intersecting with centered titles and interactive image items.
- **Tags:** typography, marquee, infinite-scroll, text-split, hover-scale, editorial, grid
- **Stack:** GSAP, SplitType, imagesLoaded
- **How it works:**
  - Splits text into characters/words using SplitType for fine-grained entrance control.
  - Builds continuous marquee strips for repetitive background text loops.
  - Attaches `mouseenter` and `mouseleave` listeners to image items to scale up active thumbnails with `expo` easing.
  - Enforces timeline progress gates before interactive hover states unlock.
- **Key code:**
```js
    photo.addEventListener('mouseenter', () => {
        if ( introTimeline.progress() < 0.6 ) return;
        gsap.killTweensOf(photo);
        gsap.set(photo, {zIndex: 9999})
        gsap.to(photo, {
            duration: 0.8,
            ease: 'expo',
            scale: 1.15
        });
    });
```
- **Tunables / gotchas:** Ensure container overflow is hidden and marquee speeds match font sizing.
- **Best for:** Editorial showcases, typography-focused portfolios, and immersive brand sites.

### hero-animations/13 — Rapid Image Layers Animation
- **What you see:** Multi-layered stacked images rapidly animating upward/downward on trigger, clearing to reveal a clean minimalist portfolio grid below with smooth cursor tracking.
- **Tags:** image-layers, stacking-reveal, clip-animation, cursor-follow, grid-reveal, portfolio-intro
- **Stack:** GSAP
- **How it works:** 
  - DOM structure features `.layers__item` containing absolute positioned images and a `.grid` layout hidden initially.
  - GSAP timeline staggers image layers using `Power2.easeInOut` with fractional panel delays.
  - At label `'halfway'`, intermediate layers are hidden via `opacity: 0` while the final layer animates out (`y: 101%` / `-101%`).
  - Grid items simultaneously animate into place with `Expo.easeOut` and random vertical offsets.
- **Key code:**
```js
        for (let i = 0, len = this.layersTotal; i <= len-1; ++i) {
            this.tl.to([this.layers[i].DOM.el, this.layers[i].DOM.image], {
                duration: this.options.duration,
                ease: 'Power2.easeInOut',
                y: 0
            }, this.options.panelDelay*i);
        }
```
- **Tunables / gotchas:** Adjust `panelDelay` for overlap speed; ensure preloading prevents layout pops during fast transitions.
- **Best for:** High-impact agency landing page intros and portfolio transitions.

### hero-animations/14 — Hover Motion & Transition Image Grid
- **What you see:** A sprawling 3D image grid that smoothly zooms and transitions into full-screen views on click.
- **Tags:** image-grid, smooth-scroll, lenis, scroll-trigger, flip-transition, zoom, interactive
- **Stack:** GSAP, ScrollTrigger, Flip, Lenis, imagesLoaded
- **How it works:**
  - Integrates Lenis smooth scrolling with GSAP ticker for synchronized scroll-driven animations.
  - Manages grid item layouts and states during zoom/transition flows.
  - Handles touch and mouse interactions for responsive grid dragging and scaling.
  - Uses ScrollTrigger for scroll-linked appearance properties.
- **Key code:**
```js
const initSmoothScrolling = () => {
  const lenis = new Lenis({ lerp: 0.15 });
  gsap.ticker.add(time => {
      lenis.raf(time * 1000);
  });
  gsap.ticker.lagSmoothing(0);
};
```
- **Tunables / gotchas:** Lenis lerp values must be balanced with GSAP ticker lag smoothing to avoid stutter.
- **Best for:** Large photography portfolios, e-commerce lookbooks, and gallery showcases.

### hero-animations/15 — Intro Image Trail Animation
- **What you see:** An image trail effect during the intro sequence where hovering or progressing reveals multiple trailing copies of an image along with multi-line text reveals and GSAP Flip animations.
- **Tags:** image-trail, flip-animation, text-lines-reveal, gsap, stagger, perspective, sequence, preloader
- **Stack:** GSAP, GSAP Flip
- **How it works:** 
  - DOM structure features `.intro-image`, `.intro-content__title--up`/`--down`, and content wrappers.
  - CSS sets up perspective and initial hidden states for trail elements.
  - JS instantiates `TrailImage` and `TrailText` classes managing multiple DOM elements for trailing effects.
  - GSAP Flip plugin animates image transition into place (`Flip.getState` and `Flip.from`).
  - Text lines reveal via custom `TextLinesReveal` wrapper and stagger tweens.
- **Key code:**
```js
const state = Flip.getState(trailImage.DOM.trailElems);
intro.image.appendChild(trailImage.DOM.el);
Flip.from(state, {
    duration: animationDefaults.duration,
    ease: animationDefaults.ease,
    stagger: -0.03,
    scale: true
});
```
- **Tunables / gotchas:** Adjust `totalTrailElements` and stagger timing; ensure proper container sizing for perspective.
- **Best for:** Immersive agency intros and portfolio landing pages.

### hero-animations/16 — Circular Text Effect | Demo 3 |
- **What you see:** Concentric SVG circular text elements rotating and scaling dynamically on mouse hover, unfolding into an interactive experience upon click.
- **Tags:** circular-text, svg-animation, radial-transform, hover-elastic, svg-rotator, interactive-button
- **Stack:** GSAP
- **How it works:**
  - SVG elements containing `<text>` paths styled circularly with `transformOrigin: '50% 50%'`.
  - Mouseenter triggers background circle scaling and circular text rotation/scaling with negative stagger.
  - Mouseleave uses elastic easing (`elastic.out(1, 0.4)`) to spring back to resting state.
- **Key code:**
```js
        gsap.to(this.DOM.circleText, {
            duration: 0.5,
            ease: 'expo',
            rotation: '+=120',
            scale: 0.5,
            opacity: 0.2,
            stagger: { amount: -0.15 }
        });
```
- **Tunables / gotchas:** Ensure SVG viewBox parameters match scaling expectations; keep text path lengths consistent across rings.
- **Best for:** Music/audio brand headers, creative agency hero call-to-actions, and interactive landing page entry buttons.

### hero-animations/17 — Camillemormal.com Rebuild
- **What you see:** Multi-column grid of portfolio images sliding smoothly into view from off-screen with staggered vertical motion.
- **Tags:** grid-reveal, multi-column, stagger, smooth-scroll, portfolio, gsap, power4, entrance
- **Stack:** GSAP
- **How it works:** 
  - DOM structure features multiple columns (`.col c-1` to `c-5`) containing `.item` image wrappers.
  - CSS uses absolute/fixed positioning and overflow hidden for grid alignment.
  - JS timeline sequences container top translation and individual item vertical positions.
  - GSAP applies `power4.inOut` easing with staggered delays for staggered column reveals.
  - Overlapping timeline positioning (`-=2`) synchronizes column motion.
- **Key code:**
```js
let tl = gsap.timeline({ delay: 0 });
tl.to(".col", { top: "0", duration: 3, ease: "power4.inOut" });
tl.to(".c-1 .item", { top: "0", stagger: 0.25, duration: 3, ease: "power4.inOut" }, "-=2");
```
- **Tunables / gotchas:** Stagger timing and column durations control the wave effect; image aspect ratios must match item containers.
- **Best for:** High-end photography portfolios and fashion editorial sites.

### hero-animations/18 — Component Demo
- **What you see:** A cinematic hero reveal where a clip-path polygon expands across the screen while a progress bar fills and counter ticks to 100%, followed by scaling video container and sliding text characters.
- **Tags:** clip-path, polygon, progress-counter, custom-ease, hero-reveal, text-slide, stagger, cinematic
- **Stack:** GSAP, CustomEase
- **How it works:** 
  - DOM structure includes `.hero`, `.video-container`, `.progress-bar`, `#counter`, and split heading characters.
  - CSS defines initial clip-paths and hidden text states.
  - JS registers `CustomEase` (`.87,0,.13,1`) and sequences multiple GSAP timelines.
  - Clip-path polygon morphs progressively from narrow strip to full viewport.
  - Counter increments via `innerHTML` snap while progress bar scales to `100vw`.
- **Key code:**
```js
const customEase = CustomEase.create('custom', '.87,0,.13,1');
gsap.to('.hero', {
	clipPath: 'polygon(0% 45%, 100% 45%, 100% 55%, 0% 55%)',
	duration: 2,
	ease: customEase,
	delay: 3
});
```
- **Tunables / gotchas:** CustomEase point coordinates require GSAP CustomEase plugin registration; progress counter needs correct element selector.
- **Best for:** Award-winning brand landing pages and immersive video intros.

### hero-animations/19 — By-Kin Landing Page Concept
- **What you see:** A striking editorial landing page reveal featuring layered image masks opening with custom clip-path polygons, followed by fluid text splitting and staggered hero element entries.
- **Tags:** clip-path-reveal, custom-ease, image-reveal, staggered-entrance, text-splitting, landing-page, editorial-layout
- **Stack:** GSAP, CustomEase, SplitType
- **How it works:** 
  - Sets up overlapping image containers and clip-path polygon reveal layers in HTML/CSS.
  - Registers custom easing functions (`hop`, `hop2`) via GSAP CustomEase.
  - Orchestrates multiple parallel timelines (`mainTl`, `revealerTl`, `scaleTl`) for clip-path mask contraction and image scaling.
  - Uses SplitType to break header headings into lines and characters for staggered slide-up reveals.
  - Employs `gsap.timeline()` with default scrub or delay properties for synchronizing preloader and hero content.
- **Key code:**
```js
  const revealerTl = gsap.timeline();
  revealerTl
    .to(".r-1", {
      clipPath: "polygon(0% 0%, 100% 0%, 100% 0%, 0% 0%)",
      duration: 1.5,
      ease: "hop",
    })
    .to(".r-2", {
      clipPath: "polygon(0% 100%, 100% 100%, 100% 100%, 0% 100%)",
      duration: 1.5,
      ease: "hop",
    }, 0);
```
- **Tunables / gotchas:** Adjust `CustomEase` string definition points for sharper or bouncier reveal curves; ensure clip-path coordinate syntax matches browser prefixes if supporting legacy.
- **Best for:** Luxury brand landing pages, design agency portfolios, and editorial concept showcases.

### hero-animations/20 — Cinematic Loader Entrance
- **What you see:** Split-screen top and bottom clip bars slide open while infinite horizontal text marquees scroll past across center and edge tracks, before collapsing into full screen.
- **Tags:** loader, marquee, clip-path, split-screen, cinematic, text-animation, keyframes, entrance
- **Stack:** GSAP
- **How it works:**
  - Uses GSAP tween sequences targeting `.clip-top`, `.clip-bottom`, and `.marquee` containers.
  - Expands/contracts heights (`50vh`), animates left offsets (`100%` to `-100%`), and adjusts clip paths (`inset`).
  - Fades background opacity to transparent on completion and hides the loader element.
- **Key code:**
```js
gsap.from(".clip-top, .clip-bottom", 2, { delay: 1, height: "50vh", ease: "power4.inOut", });
gsap.to(".marquee", 3.5, { delay: 0.75, top: "50%", ease: "power4.inOut", });
gsap.from(".clip-top .marquee, .clip-bottom .marquee", 5, { delay: 1, left: "100%", ease: "power3.inOut", });
```
- **Tunables / gotchas:** Delays and durations must be synchronized across marquee tracks to avoid visual clipping glitches.
- **Best for:** Cinematic brand intros, immersive portfolio pre-loaders, and editorial showcases.

### hero-animations/21 — Gallery of Fame Rebuild
- **What you see:** A burst of thumbnail images expands outward from the center point of the screen into a scattered grid layout while header titles slide and fade out.
- **Tags:** image-grid, scatter-animation, stagger, landing-page, gallery, scale-reveal, gsap
- **Stack:** GSAP
- **How it works:**
  - Sets initial image positions to center (`top: 45%, left: 50%`) with zero scale.
  - Animates scale and dimensions to intermediate preview size (`300px` by `400px`) with a stagger effect.
  - Triggers `scatterAndShrink()` callback to transition images into absolute layout coordinate positions (`positions` array) with smaller dimensions (`75px` by `100px`).
- **Key code:**
```js
      function scatterAndShrink() {
        gsap.to(".img", {
          top: (i) => positions[i].top,
          left: (i) => positions[i].left,
          transform: "none",
          width: "75px",
          height: "100px",
          stagger: 0.075,
          duration: 0.75,
          ease: "power2.out",
        });
      }
```
- **Tunables / gotchas:** Array coordinate mapping in `positions` must match the exact DOM count of `.img` elements.
- **Best for:** Photography portfolio grids, digital agency showcase pages, and asset vaults.

### hero-animations/22 — Steelworks Landing Page Reveal
- **What you see:** A heavy industrial preloader bar scaling across the screen with custom glide easing, revealing split headline text lines and featured imagery.
- **Tags:** preloader-bar, scale-reveal, text-splitting, custom-ease, industrial-design, landing-page-reveal
- **Stack:** GSAP, CustomEase
- **SplitText:** Used to split titles into `.line` wrappers for staggered upward reveals.
- **How it works:**
  - Sets initial state of text lines to `y: "125%"` with overflow hidden.
  - Animates a preloader element with `scaleX: 1` using a custom `glide` easing curve.
  - Shifts transform origin to the right upon preloader completion before sliding it out.
  - Triggers master timeline (`tl`) with a 1-second initial delay.
  - Sequences line reveals and intro image scaling cleanly.
- **Key code:**
```js
    gsap.set(".line", { y: "125%" });
    const tl = gsap.timeline({ delay: 1 });
    tl.to(".preloader", {
      scaleX: 1,
      duration: 1.5,
      ease: "glide",
      onComplete: () => {
        gsap.set(".preloader", { transformOrigin: "right" });
      },
    });
```
- **Tunables / gotchas:** Custom ease definitions like `"glide"` must be registered via `CustomEase.create()` before timeline initialization.
- **Best for:** Industrial manufacturing sites, architecture studios, and bold corporate brand reveals.

### hero-animations/23 — Landing Page Reveal Animation
- **What you see:** A navigation bar sliding down from top, letter wrappers rising from bottom, and feature items shifting into position with balanced spacing.
- **Tags:** navigation-reveal, letter-animation, staggered-entrance, header-transition, landing-page
- **Stack:** GSAP
- **How it works:**
  - Initialises hidden layout states: navigation at `y: -100`, letter wrappers at `y: 400`, and item copy paragraphs at `y: 50`.
  - Configures global GSAP defaults (`duration: 1, ease: "power3.out"`).
  - Creates a paused master timeline (`tl`) triggered after a 0.5s delay.
  - Animates `.letter-wrapper` elements with 0.1s staggering to create wave-like title entries.
  - Repositions header items (`left: "12vw"`) to establish dynamic asymmetry.
- **Key code:**
```js
  gsap.set("nav", { y: -100 });
  gsap.set(".letter-wrapper", { y: 400 });
  gsap.defaults({ duration: 1, ease: "power3.out" });
  const tl = gsap.timeline({ paused: true, delay: 0.5 });
  tl.to(".letter-wrapper", { y: 0, stagger: 0.1 })
    .to(".header-item-1", { left: "12vw" }, "-=0.5");
```
- **Tunables / gotchas:** Overlap tweens using position parameters (`"-=0.5"`) to maintain momentum across structural shifts.
- **Best for:** SaaS landing pages, digital product launches, and agency homepages.

### hero-animations/24 — Nite Riot Landing Page Reveal Animation
- **What you see:** A dark cinematic loading overlay featuring flashing gradient logos, sliding project lists, and location metadata, which then dissolves to reveal a 3x3 image grid that shuffles thumbnails, zooms into a hero frame, fans out side banner images, and reveals bold italic typography.
- **Tags:** cinematic-loader, image-shuffle, split-type, custom-ease, grid-expansion, banner-reveal, gsap
- **Stack:** gsap, custom-ease, split-type
- **How it works:**
  - Dynamic content population injects project and director items into `.projects` and `.locations` containers from an external data array.
  - SplitType splits `.intro-copy h3` and `.title h1` text into individual word spans for granular stagger reveals.
  - An image shuffling loop rapidly updates grid image sources over multiple cycles before locking onto the final hero image.
  - Three distinct GSAP timelines (`overlayTimeline`, `imagesTimeline`, `textTimeline`) sequence the black overlay fadeout, grid expansion via custom `"hop"` ease (`"0.9, 0, 0.1, 1"`), hero image scaling, and final headline word reveals.
- **Key code:**
  ```javascript
  CustomEase.create("hop", "0.9, 0, 0.1, 1");
  imagesTimeline.to(".img", {
    clipPath: "polygon(0% 0%, 100% 0%, 100% 100%, 0% 100%)",
    duration: 1, stagger: 0.05, ease: "hop"
  });
  ```
- **Tunables / gotchas:** Custom ease parameters (`0.9, 0, 0.1, 1`) provide a snappy elastic-like acceleration; image asset paths and array lengths must match expected grid slots to prevent broken image references during shuffling.
- **Best for:** Music festivals, fashion lookbooks, immersive portfolio intros, and cinematic brand experiences.

### hero-animations/25 — loader
- **What you see:** A full-screen interactive WebGL canvas loader displaying a pixelated Perlin noise transition effect with a glowing neon border and a "CLICK TO REVEAL" prompt that dissolves on interaction.
- **Tags:** webgl, threejs, perlin-noise, pixelation, shader-transition, loader, interactive, gsap, post-processing, canvas
- **Stack:** three, gsap
- **How it works:**
  - Orthographic camera with a full-screen `PlaneGeometry(2, 2)` rendered via custom WebGL shader material.
  - Fragment shader combines a pixelation grid (`floor(vUv * grid) / grid`), aspect-corrected coordinates, and 3D Perlin noise (`cnoise`).
  - Radial gradient calculation (`normalizedDistance * 12.5 + (1.0 - uTransition) * 2.0 - 15.0 * uTransition`) controls smooth circular reveal threshold.
  - GSAP timeline animates `uniforms.uTransition.value` from `0.0` to `1.0` over `3.0s` on window click, while fading out prompt.
  - Dynamic edge glow derived from `uBorderColor` uniform with pulsing sine wave modulation.
- **Key code:**
  ```javascript
  window.addEventListener('click', ()=>{
      if (isRevealed) return;
      isRevealed = true;
      gsap.to(uniforms.uTransition, {
          value: 1.0, duration: 3.0, ease: 'power2.inOut',
          onComplete: ()=>{ loader.style.pointerEvents = 'none'; }
      })
  })
  ```
- **Tunables / gotchas:** Adjust `pixelSize` in shader for coarser/finer retro blocks; ensure depthTest/depthWrite are false for proper alpha blending.
- **Best for:** Immersive portfolio preloaded intros, WebGL landing page entry experiences.

### hero-animations/26 — Outfit Landing Page Reveal Animation
- **What you see:** An editorial preloader sequence featuring staggered floating image card expansion with clip-paths, rolling counter (000 to 100), and a dramatic wipe revealing the main landing page headline and navigation.
- **Tags:** preloader, gsap, split-text, clip-path, landing-page, stagger, custom-ease, image-reveal, typography
- **Stack:** gsap, split-text, custom-ease
- **How it works:**
  - GSAP `SplitText` splits header characters, nav words, and footer text into masked containers with `translateY(100%)`.
  - Initial rotations (`preloaderImgInitRotations`) applied to preloader images, which scale up from `0` to `1` with custom `hop` ease and polygon clip-paths.
  - Counter increments via numeric proxy object with `onUpdate` text formatting (`padStart(3, '0')`).
  - Preloader wrapper clips upward via `clip-path: polygon(0% 0%, 100% 0%, 100% 0%, 0% 0%)`, followed by staggered hero headline and nav reveals.
- **Key code:**
  ```javascript
  const tl = gsap.timeline({ delay: 0.5 });
  tl.to(".preloader-img", {
    scale: 1, clipPath: "polygon(0% 0%, 100% 0%, 100% 100%, 0% 100%)",
    duration: 1, ease: "hop", stagger: 0.2,
  });
  ```
- **Tunables / gotchas:** Custom eases (`hop`, `hop2`) must be registered via `CustomEase.create`; ensure fonts are fully loaded before splitting text to prevent layout shifts.
- **Best for:** High-end fashion e-commerce, branding portfolios, and editorial landing pages.
