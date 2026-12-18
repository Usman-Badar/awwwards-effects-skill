# Hero Animations — per-effect notes (26 effects)

Auto-extracted facts from the real source (stack, timing, triggers, snippet). Visual: `assets/visuals/<id>.jpg` (2x2 contact sheet of the demo video, time order). Full code: `assets/source/<id>/`.

### hero-animations/1 — Aurela Loader
- **Folder:** `files` · **LOC:** 496 · **Visual:** `assets/visuals/hero-animations/1.jpg`
- **Stack:** GSAP
- **Techniques:** Timeline sequencing, Stagger, Easing curves
- **Entry files:** `style.css` (306L), `index.html` (75L), `script.js` (115L)
- **Timing:** durations ['1.25', '2', '0.05']; eases ['expo.out', 'expo.inOut', 'none']
- **Events:** DOMContentLoaded
- **Selectors:** `.willem-header`, `.willem__letter`, `.willem-loader__box`, `.willem__growing-image`, `.willem__h1-start`, `.willem__h1-end`
- **Core snippet** (`script.js` L6):
```js
  const headingStart = container.querySelectorAll(".willem__h1-start");
  const headingEnd = container.querySelectorAll(".willem__h1-end");
  const coverImageExtra = container.querySelectorAll(".willem__cover-image-extra");
  const headerLetter = container.querySelectorAll(".willem__letter-white");
  const navLinks = container.querySelectorAll(".willen-nav .willem-nav__link, .osmo-credits__p");

  gsap.set(headerLetter, { yPercent: 110 });
  gsap.set(navLinks, { yPercent: 110 });

  const tl = gsap.timeline({
    defaults: {
      ease: "expo.inOut",
    },
    onStart: () => {
```

### hero-animations/2 — Aurelia Moreau
- **Folder:** `files` · **LOC:** 475 · **Visual:** `assets/visuals/hero-animations/2.jpg`
- **Stack:** GSAP
- **Techniques:** clip-path, Timeline sequencing, Stagger, Easing curves
- **Entry files:** `script.js` (229L), `style.css` (194L), `index.html` (52L)
- **Timing:** durations ['1', '0.6', '1.1', '0.35', '0.75']; eases ['power3.out', 'power2.out']
- **Events:** DOMContentLoaded
- **Selectors:** `js-labels-stack`, `js-veil`, `js-strip`, `.tile`, `js-feature`, `js-title`
- **Core snippet** (`script.js` L86):
```js
		clipPath: 'polygon(0% 0%, 100% 0%, 100% 100%, 0% 100%)',
		transformOrigin: '50% 50%',
	})

	gsap.set(words, { y: '100%' })

	/* ──────────────────────────────────────────────
      MAIN TIMELINE
      ────────────────────────────────────────────── */
	const EASE = 'power3.inOut'
	const tl = gsap.timeline({ delay: 0.5 })

	/* 1. Labels cycle — blur + slide version */
	labels.forEach((label, index) => {
```

### hero-animations/3 — Next Timeline
- **Folder:** `files` · **LOC:** 279 · **Visual:** `assets/visuals/hero-animations/3.jpg`
- **Stack:** GSAP
- **Techniques:** clip-path, Timeline sequencing, Stagger, Easing curves
- **Entry files:** `script.js` (94L), `style.css` (150L), `index.html` (35L)
- **Timing:** durations ['1', '0.85', '0.75', '0.95']; eases ['power3.out', 'power1.out', 'power3.inOut', 'power2.out']
- **Events:** DOMContentLoaded
- **Selectors:** `js-frame`, `js-radial`, `js-logo`, `js-hero`
- **Core snippet** (`script.js` L41):
```js

  gsap.set(logo, { opacity: 1 });
  gsap.set(hero, { opacity: 1 });
  gsap.set(logoWords, { yPercent: 110, opacity: 0 });
  gsap.set(heroWords, { yPercent: 110, opacity: 0 });
  gsap.set(images, { clipPath: "inset(0% 0% 100% 0%)" });

  const introTl = gsap.timeline();

  introTl.to(images, {
    clipPath: "inset(0% 0% 0% 0%)",
    duration: 1,
    delay: 0.35,
    stagger: { each: 0.25, ease: "power1.out" }
```

### hero-animations/4 — AURELIA &mdash; Premium Motion Studio
- **Folder:** `files` · **LOC:** 498 · **Visual:** `assets/visuals/hero-animations/4.jpg`
- **Stack:** GSAP, SplitText
- **Techniques:** clip-path, Text splitting, Timeline sequencing, Stagger, Easing curves, Video texture
- **Entry files:** `style.css` (280L), `script.js` (142L), `index.html` (76L)
- **Timing:** durations ['0.7', '1.3', '0.5', '0.6', '1.4']; eases ['power3.inOut', 'power3.out', 'power2.in', 'expo.out', 'power2.out']
- **Events:** DOMContentLoaded
- **Selectors:** `js-loader`, `js-half-top`, `js-half-bottom`, `js-title`, `.frame video`, `js-shell`
- **Core snippet** (`script.js` L66):
```js
      INITIAL STATES — GSAP owns anything it animates.
      ────────────────────────────────────────────── */
   gsap.set(title,     { opacity: 0, letterSpacing: '0.3em' })
   gsap.set(video,     { scale: 1.15 })
   gsap.set(shell,     { opacity: 0 })
   gsap.set(heroWords, { yPercent: 100 })
   /* Bars stay at their natural grid position — GSAP
      will animate their yPercent away. */

   /* ──────────────────────────────────────────────
      MAIN TIMELINE
      ────────────────────────────────────────────── */
   const tl = gsap.timeline({ defaults: { ease: 'power3.out' } })

```

### hero-animations/5 — Awesome Preloader
- **Folder:** `files` · **LOC:** 227 · **Visual:** `assets/visuals/hero-animations/5.jpg`
- **Stack:** GSAP
- **Techniques:** Timeline sequencing, Easing curves
- **Entry files:** `script.js` (98L), `style.css` (99L), `index.html` (30L)
- **Timing:** durations ['1', '0.3', '0.8', '0.7']; eases ['power4.inOut', 'power3.inOut', 'power3.out']
- **Events:** DOMContentLoaded, resize
- **Selectors:** `js-preloader`, `js-word-text`, `js-word`, `js-path`, `.page__content`
- **Core snippet** (`script.js` L51):
```js

  gsap.delayedCall(totalDelay, () => {
    const { initialPath, targetPath } = getPaths();

    const tl = gsap.timeline({
      defaults: { ease: "power3.inOut" },
      onComplete: () => {
        preloader.style.display = "none";

        gsap.to(pageContent, {
          opacity: 1,
          y: 0,
          duration: 1,
          ease: "power3.out"
```

### hero-animations/6 — AWWARDS PAGE REVEAL
- **Folder:** `files` · **LOC:** 198 · **Visual:** `assets/visuals/hero-animations/6.jpg`
- **Stack:** GSAP
- **Techniques:** Blend modes, Timeline sequencing, Stagger, Easing curves, Video texture
- **Entry files:** `index.html` (198L)
- **Timing:** durations ['2', '0.6']; eases ['power3.inOut']
- **Core snippet** (`index.html` L141):
```html
                </div>
                <div class="row">
                    <div class="letter bottom-right">7</div>
                </div>
            </div>
        </div>
    </div>

    <script>
        const tl = gsap.timeline();

        // 1. Letters appear
        tl.from(".letter", {
            y: -20,
```

### hero-animations/7 — Capsule 1v1 Preloader + Hero
- **Folder:** `files` · **LOC:** 607 · **Visual:** `assets/visuals/hero-animations/7.jpg`
- **Stack:** GSAP
- **Techniques:** CSS mask, Blend modes, Timeline sequencing, Stagger, Easing curves, Video texture
- **Entry files:** `style.css` (349L), `script.js` (183L), `index.html` (75L)
- **Timing:** durations ['1', '0.9', '0.5', '0.7', '4']; eases ['power3.out', 'power4.inOut', 'power4.out']
- **Events:** DOMContentLoaded
- **Selectors:** `js-preloader-logo`, `js-preloader-footer`, `js-hero-title`, `#js-hero-subtitle span`, `js-hero-description`
- **Core snippet** (`script.js` L56):
```js
  gsap.set(logoChars, { xPercent: 100 });
  gsap.set(footerLines, { yPercent: 100 });
  gsap.set(heroTitleChars, { yPercent: 100 });
  gsap.set([...subtitleLines, ...descLines], { yPercent: 100 });
  gsap.set(".preloader-progress-bar", { scaleX: 0, transformOrigin: "left center" });
  gsap.set(".preloader-progress", { scale: 0.86, opacity: 1 });
  gsap.set(".hero-img", { scale: 1.5 });

  function animateProgress(duration = 3.5) {
    const tl = gsap.timeline();
    const counterSteps = 3;
    let currentProgress = 0;

    for (let i = 0; i < counterSteps; i++) {
```

### hero-animations/8 — Component Demo
- **Folder:** `files` · **LOC:** 358 · **Visual:** `assets/visuals/hero-animations/8.jpg`
- **Stack:** GSAP
- **Techniques:** clip-path, Text splitting, Stagger, Easing curves
- **Entry files:** `index.html` (92L), `style.css` (166L), `script.js` (100L)
- **Timing:** durations ['1', '2', '3']; eases ['power3.out', 'power4.inOut', 'power2.inOut', 'power3.inOut']
- **Events:** DOMContentLoaded
- **Selectors:** `.num`, `.digit-1`, `.digit-2`, `.digit-3`
- **Core snippet** (`script.js` L61):
```js
		duration: 2,
		delay: 8.5,
		ease: 'power3.out',
		onComplete: () => {
			gsap.set('.pre-loader', {
				display: 'none',
			})
		},
	})

	gsap.to('.hero-imgs > img', {
		clipPath: 'polygon(100% 0%, 0% 0%, 0% 100%, 100% 100%)',
		duration: 1,
		ease: 'power4.inOut',
```

### hero-animations/9 — Component Demo
- **Folder:** `files` · **LOC:** 385 · **Visual:** `assets/visuals/hero-animations/9.jpg`
- **Stack:** GSAP, ScrollTrigger, SplitText, CustomEase
- **Techniques:** Scroll-driven, clip-path, Text splitting, Timeline sequencing, Stagger, Easing curves
- **Entry files:** `style.css` (174L), `script.js` (149L), `index.html` (62L)
- **Timing:** durations ['3', '2', '1', '1.5', '0.75']; eases ['hop', 'power3.out', 'power4.out']
- **Events:** DOMContentLoaded
- **Selectors:** `.preloader-counter h1`, `.preloader-counter`
- **Core snippet** (`style.css` L71):
```css
  position: relative;
  width: 100%;
  height: 100svh;
  overflow: hidden;
}

.hero-bg {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  clip-path: polygon(50% 50%, 50% 50%, 50% 50%, 50% 50%);
  will-change: clip-path;
```

### hero-animations/10 — Component Demo
- **Folder:** `files` · **LOC:** 456 · **Visual:** `assets/visuals/hero-animations/10.jpg`
- **Stack:** GSAP, ScrollTrigger, SplitText, CustomEase
- **Techniques:** Scroll-driven, clip-path, Text splitting, Timeline sequencing, Stagger, Easing curves
- **Entry files:** `script.js` (199L), `style.css` (183L), `index.html` (74L)
- **Timing:** durations ['0.75', '1']; eases ['hop']
- **Events:** DOMContentLoaded
- **Selectors:** `p .word`
- **Core snippet** (`script.js` L136):
```js
					gsap.set('.preloader', {
						clipPath: 'polygon(0 0, 100% 0, 100% 50%, 0 50%)',
					})
					gsap.set('.split-overlay', {
						clipPath: 'polygon(0 50%, 100% 50%, 100% 100%, 0 100%)',
					})
				},
			},
			4.5,
		)
		.to(
			'.container',
			{
				clipPath: 'polygon(0% 48%, 100% 48%, 100% 52%, 0% 52%)',
```

### hero-animations/11 — Entrance Animation for Images | Demo 3
- **Folder:** `EntranceAnimationForImages-main` · **LOC:** 937 · **Visual:** `assets/visuals/hero-animations/11.jpg`
- **Stack:** GSAP, Flip, imagesLoaded
- **Techniques:** Perspective 3D (CSS), Marquee/infinite, Timeline sequencing, Stagger, Easing curves, Custom cursor
- **Entry files:** `css/base.css` (277L), `index3.html` (99L), `js/index.js` (126L), `index2.html` (97L), `index.html` (97L), `js/index2.js` (113L)
- **Timing:** durations ['1', '2', '0.5', '20', '1.5']; eases ['none', 'power1.out', 'power4.out', 'power2.out']
- **CSS keyframes:** loaderAnim
- **Selectors:** `[data-debug]`, `.card__img`
- **Core snippet** (`js/index.js` L91):
```js
          {
            opacity: 0,
            filter: "blur(60px)",
            duration: 1,
          },
          "<"
        )
        .to(cardList, {
          repeat: -1,
          duration: 2,
          onRepeat: () => {
            gsap.to(cardList[Math.floor(Math.random() * count)], {
              rotateY: "+=180",
            });
```

### hero-animations/12 — Repetitive Typography Animation | Codrops
- **Folder:** `RepetitiveTypography-main` · **LOC:** 832 · **Visual:** `assets/visuals/hero-animations/12.jpg`
- **Stack:** GSAP, SplitType/Splitting, imagesLoaded
- **Techniques:** Text splitting, Marquee/infinite, Timeline sequencing, Stagger, Easing curves
- **Entry files:** `src/js/index.js` (328L), `src/index.html` (190L), `src/css/base.css` (302L), `src/js/utils.js` (12L)
- **Timing:** durations ['0.9', '0.7', '0.5', '2', '0.8']; eases ['expo', 'expo.inOut']
- **Events:** mouseenter, mouseleave
- **CSS keyframes:** loaderAnim
- **Selectors:** `span.char`, `.strip__img`, `#center-title-initial`, `#center-title`, `#center-title-repeated`, `#top-title`
- **Core snippet** (`src/js/index.js` L301):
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
    photo.addEventListener('mouseleave', () => {
        if ( introTimeline.progress() < 0.6 ) return;
        gsap.killTweensOf(photo);
        gsap.set(photo, {zIndex: 1})
```

### hero-animations/13 — Rapid Image Layers Animation
- **Folder:** `RapidLayersAnimation-master` · **LOC:** 652 · **Visual:** `assets/visuals/hero-animations/13.jpg`
- **Stack:** GSAP, imagesLoaded
- **Techniques:** Lerp/smoothing, rAF loop, Mouse tracking, SVG filter, Marquee/infinite, Timeline sequencing, Easing curves, Custom cursor
- **Entry files:** `css/base.css` (343L), `index.html` (95L), `js/cursor.js` (93L), `js/revealer.js` (62L), `js/utils.js` (39L), `js/index.js` (20L)
- **Timing:** durations ['0.9', '0.4', '1']; eases ['Power3.easeOut', 'Power2.easeInOut', 'Expo.easeInOut', 'Expo.easeOut']
- **Events:** mousemove, resize, click, mouseenter, mouseleave
- **CSS keyframes:** loaderAnim
- **Selectors:** `.cursor__inner`, `.layers__item-img`, `main`, `.layers__item`, `.grid__item`, `.menu__item--current`
- **Core snippet** (`js/cursor.js` L41):
```js
            this.renderedStyles.ty.previous = this.renderedStyles.ty.previous = mouse.y - this.bounds.height/2;
            gsap.to(this.DOM.el, {duration: 0.9, ease: 'Power3.easeOut', opacity: 1});
            requestAnimationFrame(() => this.render());
            window.removeEventListener('mousemove', this.onMouseMoveEv);
        };
        window.addEventListener('mousemove', this.onMouseMoveEv);
    }
    render() {
        this.renderedStyles['tx'].current = mouse.x - this.bounds.width/2;
        this.renderedStyles['ty'].current = mouse.y - this.bounds.height/2;

        for (const key in this.renderedStyles ) {
            this.renderedStyles[key].previous = lerp(this.renderedStyles[key].previous, this.renderedStyles[key].current, this.renderedStyles[key].amt);
        }
```

### hero-animations/14 — Hover Motion &amp; Transition Image Grid
- **Folder:** `IntroGridMotionTransition-main` · **LOC:** 775 · **Visual:** `assets/visuals/hero-animations/14.jpg`
- **Stack:** GSAP, ScrollTrigger, Flip, Lenis, imagesLoaded
- **Techniques:** Lerp/smoothing, rAF loop, Mouse tracking, Touch/drag, Scroll-driven, Marquee/infinite, Timeline sequencing, Custom cursor
- **Entry files:** `js/index.js` (263L), `index.html` (94L), `css/base.css` (378L), `js/utils.js` (23L), `js/smoothscroll.js` (17L)
- **Timing:** durations ['0.9', '3']; eases ['power4', 'sine']
- **Events:** resize, click, touchstart, mousemove, touchmove
- **CSS keyframes:** loaderAnim
- **Selectors:** `.frame`, `.content`, `.enter`, `.fullview`, `.grid`, `.row`
- **Core snippet** (`js/smoothscroll.js` L1):
```js
// Initializes smooth scrolling with Lenis and integrates it with GSAP's ScrollTrigger.
// Function to set up smooth scrolling.
const initSmoothScrolling = () => {
  // Initialize Lenis for smooth scroll effects. Lerp value controls the smoothness.
  const lenis = new Lenis({ lerp: 0.15 });
  
  // Ensure GSAP animations are in sync with Lenis' scroll frame updates.
  gsap.ticker.add(time => {
      lenis.raf(time * 1000); // Convert GSAP's time to milliseconds for Lenis.
  });
  
  // Turn off GSAP's default lag smoothing to avoid conflicts with Lenis.
  gsap.ticker.lagSmoothing(0);
};
```

### hero-animations/15 — Intro Image Trail Animation
- **Folder:** `IntroTrailEffect-main` · **LOC:** 1161 · **Visual:** `assets/visuals/hero-animations/15.jpg`
- **Stack:** GSAP, SplitText, SplitType/Splitting, Flip, imagesLoaded
- **Techniques:** Perspective 3D (CSS), Text splitting, Marquee/infinite, Timeline sequencing, Stagger, Easing curves, Custom cursor
- **Entry files:** `css/base.css` (574L), `js/index.js` (195L), `js/trail.js` (125L), `js/textLinesReveal.js` (118L), `index.html` (73L), `js/utils.js` (31L)
- **Timing:** durations ['0.6', '1.5', '0.7', '1.4']; eases ['steps(14)', 'power3.inOut', 'power4']
- **Events:** click, resize
- **CSS keyframes:** move, loaderAnim
- **Selectors:** `.intro-image`, `.intro-content__title--up`, `.intro-content__title--down`, `.button-menu`, `.logo`, `.intro-progress`
- **Core snippet** (`js/index.js` L146):
```js
		
		Flip.from(bottomTitleState, {
			duration: animationDefaults.duration,
			ease: animationDefaults.ease,
			scale: true
		});
		
		const imageState = Flip.getState(trailImage.DOM.el, {props: 'border-radius'});
		// Change place
		content.finalImagePlacement.appendChild(trailImage.DOM.el);
		gsap.set(trailImage.DOM.el, {opacity: 1});
		// Flip
		Flip.from(imageState, {
			duration: animationDefaults.duration,
```

### hero-animations/16 — Circular Text Effect | Demo 3
- **Folder:** `CircularTextEffect-main` · **LOC:** 1010 · **Visual:** `assets/visuals/hero-animations/16.jpg`
- **Stack:** GSAP
- **Techniques:** Timeline sequencing, Stagger, Easing curves, Custom cursor
- **Entry files:** `css/base.css` (355L), `js/demo3/intro.js` (143L), `js/demo2/intro.js` (140L), `js/demo1/intro.js` (126L), `index2.html` (64L), `index3.html` (64L)
- **Timing:** durations ['0.8', '1', '3', '2', '0.6']; eases ['expo', 'expo.inOut', 'back.in', 'power4', 'elastic.out(1, 0.4)']
- **Events:** mouseenter, mouseleave, click
- **Selectors:** `.frame`, `.content`, `.enter`, `.enter__bg`, `text.circles__text`, `.circles`
- **Core snippet** (`js/demo3/intro.js` L101):
```js
        .add(() => {
            gsap.set(DOM.enterCtrl, {pointerEvents: 'auto'});
        }, 'start+=2');
    }
    enter() {
        this.startTL.kill();

        DOM.enterCtrl.removeEventListener('mouseenter', this.enterMouseEnterEv);
        DOM.enterCtrl.removeEventListener('mouseleave', this.enterMouseLeaveEv);
        gsap.set(DOM.enterCtrl, {pointerEvents: 'none'});

        gsap.set([DOM.frame, DOM.content], {opacity: 1});

        gsap.timeline()
```

### hero-animations/17 — Camillemormal.com Rebuild
- **Folder:** `files` · **LOC:** 343 · **Visual:** `assets/visuals/hero-animations/17.jpg`
- **Stack:** GSAP
- **Techniques:** clip-path, Timeline sequencing, Stagger, Easing curves
- **Entry files:** `index.html` (151L), `style.css` (192L)
- **Timing:** durations ['3', '4', '1']; eases ['power4.inOut', 'power3.out']
- **Core snippet** (`style.css` L101):
```css
.preview {
  position: absolute;
  bottom: 2em;
  right: 2em;
  display: flex;
  gap: 0.3em;
  clip-path: polygon(0 0, 100% 0, 100% 100%, 0% 100%);
}

.preview img {
  position: relative;
  top: 100px;
  width: 80px;
  height: 50px;
```

### hero-animations/18 — Component Demo
- **Folder:** `files` · **LOC:** 365 · **Visual:** `assets/visuals/hero-animations/18.jpg`
- **Stack:** GSAP, CustomEase
- **Techniques:** clip-path, Blend modes, Stagger, Easing curves, Video texture
- **Entry files:** `style.css` (186L), `index.html` (89L), `script.js` (90L)
- **Timing:** durations ['1', '2', '1.25', '1.5', '0.3']; eases ['power3.out']
- **Selectors:** `counter`
- **Core snippet** (`script.js` L6):
```js
gsap.set('.video-container', {
	scale: 0,
	rotation: -20,
})

gsap.to('.hero', {
	clipPath: 'polygon(0% 45%, 25% 45%, 25% 55%, 0% 55%)',
	duration: 1.5,
	ease: customEase,
	delay: 1,
})

gsap.to('.hero', {
	clipPath: 'polygon(0% 45%, 100% 45%, 100% 55%, 0% 55%)',
```

### hero-animations/19 — By-Kin Landing Page Concept
- **Folder:** `files` · **LOC:** 441 · **Visual:** `assets/visuals/hero-animations/19.jpg`
- **Stack:** GSAP, SplitType/Splitting, Flip, CustomEase
- **Techniques:** clip-path, Text splitting, Timeline sequencing, Stagger, Easing curves
- **Entry files:** `index.html` (96L), `styles.css` (235L), `script.js` (110L)
- **Timing:** durations ['2', '1.5', '1.25', '3']; eases ['hop', 'power4.inOut', 'power3.out', 'hop2']
- **Events:** DOMContentLoaded
- **Selectors:** `.img:not(:first-child)`, `.img:not(.main)`, `.images`, `.main`
- **Core snippet** (`script.js` L26):
```js
  const mainTl = gsap.timeline();
  const revealerTl = gsap.timeline();
  const scaleTl = gsap.timeline();

  revealerTl
    .to(".r-1", {
      clipPath: "polygon(0% 0%, 100% 0%, 100% 0%, 0% 0%)",
      duration: 1.5,
      ease: "hop",
    })
    .to(
      ".r-2",
      {
        clipPath: "polygon(0% 100%, 100% 100%, 100% 100%, 0% 100%)",
```

### hero-animations/20 — cinematic-loader-entrance
- **Folder:** `cinematic-loader-entrance` · **LOC:** 142 · **Visual:** `assets/visuals/hero-animations/20.jpg`
- **README:** # Cinematic Loader Entrance A Pen created on CodePen. Original URL: [https://codepen.io/animmaster_studio/pen/EaPMmrL](https://codepen.io/animmaster_studio/pen/EaPMmrL).
- **Stack:** GSAP, ScrollTrigger
- **Techniques:** Scroll-driven, clip-path, Blend modes, Marquee/infinite, Easing curves, Custom cursor
- **Entry files:** `src/index.html` (40L), `src/style.scss` (95L), `src/script.js` (1L), `README.md` (6L)
- **Timing:** durations -; eases ['power4.inOut', 'power2.inOut', 'power3.inOut']
- **Selectors:** `.loader`
- **Core snippet** (`src/script.js` L1):
```js
gsap.from(".clip-top, .clip-bottom", 2, { delay: 1, height: "50vh", ease: "power4.inOut", }); gsap.to(".marquee", 3.5, { delay: 0.75, top: "50%", ease: "power4.inOut", }); gsap.from(".clip-top .marquee, .clip-bottom .marquee", 5, { delay: 1, left: "100%", ease: "power3.inOut", }); gsap.from(".clip-center .marquee", 4.5, { delay: 1, opacity: 0.9, left: "-100%", ease: "power3.inOut", }); gsap.to(".clip-top", 2, { delay: 6, clipPath: "inset(0 0 100% 0)", ease: "power4.inOut", }); gsap.to(".clip-bottom", 2, { delay: 6, clipPath: "inset(100% 0 0 0)", ease: "power4.inOut", }); gsap.to( ".clip-top .marquee, .clip-bottom .marquee, .clip-center .marquee span", 1, { backgroundColor: "transparent", delay: 6, opacity: 0, ease: "power2.inOut", } ); gsap.to( ".loader ", 1, { backgroundColor: "transparent", delay: 7, opacity: 0, ease: "power2.inOut", } ); gsap.to(".clip-top .marquee, .clip-bottom .marquee, .clip-center .marquee span", 1, { backgroundColor: "transparent", delay: 7, opacity: 0, ease: "power2.inOut", onComplete: function() { document.querySelector(".loader").style.display = "none"; } });
```

### hero-animations/21 — gallery of fame | awwwards rebuild
- **Folder:** `code` · **LOC:** 257 · **Visual:** `assets/visuals/hero-animations/21.jpg`
- **Stack:** GSAP
- **Techniques:** Stagger, Easing curves
- **Entry files:** `index.html` (160L), `styles.css` (97L)
- **Timing:** durations ['1', '0.75']; eases ['power2.out', 'power4.inOut']
- **Selectors:** `.img`, `.header`
- **Core snippet** (`index.html` L101):
```html
      gsap.from("p", {
        y: 40,
        ease: "power4.inOut",
        duration: 1,
        stagger: {
          amount: 0.15,
        },
        delay: 0.5,
      });

      gsap.to(".img", {
        scale: 1,
        width: "300px",
        height: "400px",
```

### hero-animations/22 — Steelworks Landing Page Reveal
- **Folder:** `code` · **LOC:** 329 · **Visual:** `assets/visuals/hero-animations/22.jpg`
- **Stack:** GSAP, SplitText, CustomEase
- **Techniques:** clip-path, Text splitting, Timeline sequencing, Stagger, Easing curves
- **Entry files:** `script.js` (149L), `styles.css` (128L), `index.html` (52L)
- **Timing:** durations ['1.5', '1', '1.25']; eases ['glide', 'power3.out', 'hop']
- **Events:** DOMContentLoaded
- **Selectors:** `.intro-img`
- **Core snippet** (`script.js` L51):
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

    tl.to(".preloader", {
```

### hero-animations/23 — Landing Page Reveal Animation
- **Folder:** `files` · **LOC:** 414 · **Visual:** `assets/visuals/hero-animations/23.jpg`
- **Stack:** GSAP
- **Techniques:** clip-path, Timeline sequencing, Stagger, Easing curves
- **Entry files:** `index.html` (144L), `styles.css` (189L), `script.js` (81L)
- **Timing:** durations ['1']; eases ['power3.out']
- **Events:** DOMContentLoaded
- **Core snippet** (`script.js` L1):
```js
window.addEventListener("DOMContentLoaded", function () {
  gsap.set("nav", { y: -100 });
  gsap.set(".letter-wrapper", { y: 400 });
  gsap.set(".item-copy-wrapper p", { y: 50 });

  gsap.defaults({ duration: 1, ease: "power3.out" });
  const tl = gsap.timeline({ paused: true, delay: 0.5 });

  tl.to(".letter-wrapper", {
    y: 0,
    stagger: 0.1,
  })
    .to(".header-item-1", {
      left: "12vw",
```

### hero-animations/24 — Nite Riot Landing Page Reveal Animation
- **Folder:** `code` · **LOC:** 713 · **Visual:** `assets/visuals/hero-animations/24.jpg`
- **Stack:** GSAP, SplitType/Splitting, CustomEase, Vite
- **Techniques:** clip-path, Text splitting, Timeline sequencing, Stagger, Easing curves
- **Entry files:** `script.js` (279L), `styles.css` (257L), `index.html` (74L), `projects.js` (82L), `vite.config.js` (21L)
- **Timing:** durations ['1', '0.15', '1.5', '0.5', '0']; eases ['hop', 'none', 'power3.out']
- **Events:** DOMContentLoaded
- **Selectors:** `.projects`, `.locations`, `.img.hero-img`, `img`
- **Core snippet** (`script.js` L116):
```js
    const overlayTimeline = gsap.timeline();
    const imagesTimeline = gsap.timeline();
    const textTimeline = gsap.timeline();

    overlayTimeline.to(".logo-line-1", {
      backgroundPosition: "0% 0%",
      color: "#fff",
      duration: 1,
      ease: "none",
      delay: 0.5,
      onComplete: () => {
        gsap.to(".logo-line-2", {
          backgroundPosition: "0% 0%",
          color: "#fff",
```

### hero-animations/25 — loader
- **Folder:** `Loader-main` · **LOC:** 327 · **Visual:** `assets/visuals/hero-animations/25.jpg`
- **Stack:** GSAP, Three.js
- **Techniques:** GLSL shaders, rAF loop, Easing curves, Noise (simplex/perlin), Custom cursor, Image distortion/displacement
- **Entry files:** `src/shaders.js` (154L), `src/main.js` (94L), `src/style.css` (52L), `index.html` (27L)
- **Timing:** durations ['.5', '3.0']; eases ['power2.inOut']
- **Shader uniforms:** uTransition, uResolution, uTime, uBorderColor
- **Events:** resize, click
- **Selectors:** `loader-canvas`, `.click-prompt`, `loader`
- **Core snippet** (`src/main.js` L21):
```js


const uniforms = {
    uTransition: { value: 0.0 },
    uResolution: { value: new THREE.Vector2(window.innerWidth, window.innerHeight) },
    uTime: { value: 0.0 },
    uBorderColor: { value: new THREE.Color('blue') }
}

const geometry = new THREE.PlaneGeometry(2, 2);

const material = new THREE.ShaderMaterial({
    vertexShader,
    fragmentShader,
```

### hero-animations/26 — Outfit Landing Page Reveal Animation
- **Folder:** `files` · **LOC:** 371 · **Visual:** `assets/visuals/hero-animations/26.jpg`
- **Stack:** GSAP, SplitText, CustomEase
- **Techniques:** clip-path, Text splitting, Timeline sequencing, Stagger, Easing curves
- **Entry files:** `script.js` (149L), `styles.css` (166L), `index.html` (56L)
- **Timing:** durations ['1', '0.75', '2']; eases ['hop2', 'hop', 'power2.inOut']
- **Selectors:** `.preloader-counter p`
- **Core snippet** (`script.js` L1):
```js
import gsap from "gsap";
import { SplitText } from "gsap/SplitText";
import { CustomEase } from "gsap/all";

gsap.registerPlugin(CustomEase, SplitText);
CustomEase.create("hop", "0.8, 0, 0.2, 1");
CustomEase.create("hop2", "0.9, 0, 0.1, 1");

const splitText = (selector, type, className, mask = true) => {
  return SplitText.create(selector, {
    type: type,
    [`${type}Class`]: className,
    ...(mask && { mask: type }),
  });
```
