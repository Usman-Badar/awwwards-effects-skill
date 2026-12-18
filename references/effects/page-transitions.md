# Page Transitions — per-effect notes (17 effects)

Auto-extracted facts from the real source (stack, timing, triggers, snippet). Visual: `assets/visuals/<id>.jpg` (2x2 contact sheet of the demo video, time order). Full code: `assets/source/<id>/`.

### page-transitions/1 — Building Asynchronous Page Transitions in Vanilla JavaScript
- **Folder:** `demo-main` · **LOC:** 1288 · **Visual:** `assets/visuals/page-transitions/1.jpg`
- **Stack:** GSAP, SplitText, CustomEase, Vite
- **Techniques:** clip-path, Blend modes, Perspective 3D (CSS), Text splitting, Timeline sequencing, Stagger, Easing curves, Page transitions (SPA), Custom cursor
- **Entry files:** `src/animations/Enter.js` (136L), `src/components/link-c.js` (106L), `src/router.js` (98L), `src/styles/pages/app.css` (150L), `src/pages/home/home.html` (73L), `src/pages/about/about.html` (69L)
- **Timing:** durations ['1.65', '1', '0.7', '1.5', '2.1']; eases ['power3.out', 'power2.inOut', 'expo.out']
- **Events:** click, mouseenter, mouseleave, popstate
- **Selectors:** `[data-transition=`, `h1`, `.hero_content`, `.inner_linesright`, `.anim_p`, `.anim_p2`
- **Core snippet** (`src/animations/Enter.js` L21):
```js

  if (!t) return null;

  gsap.set(t, { opacity: 1 });

  const s = new SplitText(t, { type: "chars",  aria: false  });
  const p = new SplitText(ps, { type: "lines",  aria: false  });
  const ptwo = new SplitText(ps2, { type: "lines" ,  aria: false });
  wrap_chars(s);
  wrap_lines(p);
  wrap_lines(ptwo);
  // gsap.set(img, {
  //   y: "120%",
  //   force3D: true,
```

### page-transitions/2 — Image Repetition Transition Effect
- **Folder:** `RepeatingImageTransition-main` · **LOC:** 2133 · **Visual:** `assets/visuals/page-transitions/2.jpg`
- **Stack:** GSAP, ScrollTrigger, Lenis, imagesLoaded
- **Techniques:** Lerp/smoothing, rAF loop, Scroll-driven, clip-path, Blend modes, Marquee/infinite, Timeline sequencing, Stagger, Easing curves, Custom cursor
- **Entry files:** `index.html` (1250L), `js/index.js` (473L), `css/base.css` (376L), `js/smoothscroll.js` (17L), `js/utils.js` (17L)
- **Timing:** durations ['0.5', '1']; eases ['sine.inOut', 'expo', 'cubic-bezier(0.2, 0, 0.2, 1)']
- **Events:** click, keydown
- **CSS keyframes:** loaderAnim
- **Selectors:** `.grid__item`, `.panel__img`, `.grid__item-image`, `h3`, `p`, `.grid`
- **Core snippet** (`js/index.js` L296):
```js
        { opacity: 0.4, clipPath: clipPaths.hide },
        {
          opacity: 1,
          clipPath: clipPaths.reveal,
          duration: config.stepDuration,
          ease: config.moverEnterEase,
        }
      )
      .to(
        mover,
        {
          clipPath: clipPaths.from,
          duration: config.stepDuration,
          ease: config.moverExitEase,
```

### page-transitions/3 — Layers Animation with Clip-path | Demo 3
- **Folder:** `LayersAnimation-main` · **LOC:** 1628 · **Visual:** `assets/visuals/page-transitions/3.jpg`
- **Stack:** GSAP, imagesLoaded
- **Techniques:** clip-path, Marquee/infinite, Timeline sequencing, Stagger, Easing curves, Custom cursor, Image distortion/displacement
- **Entry files:** `js/demo3/index.js` (158L), `js/demo5/index.js` (143L), `css/base.css` (348L), `js/demo1/index.js` (136L), `js/demo2/index.js` (126L), `js/demo6/index.js` (125L)
- **Timing:** durations ['1', '1.4', '1.2', '.8', '0.5']; eases ['power3', 'power3.inOut', 'expo', 'power3.in', 'linear']
- **Events:** click
- **CSS keyframes:** loaderAnim
- **Selectors:** `.frame`, `.layers__item`, `.content > .content__inner`, `.layers`, `h2`, `p`
- **Core snippet** (`js/demo2/index.js` L76):
```js
        }
    })
    .fromTo(allItems, { // Initial animation state
        opacity: 1, // Fully visible
        'clip-path': 'polygon(50% 50%, 50% 50%, 50% 50%, 50% 50%, 50% 50%, 50% 50%, 50% 50%, 50% 50%, 50% 50%)', // CSS clip-path shape
    }, { // Animation target state
        ease: 'power3.in',
        stagger: animationSettings.delayFactor, // Time between each item's animation
        'clip-path': 'polygon(50% 0%, 83% 12%, 100% 43%, 94% 78%, 68% 100%, 32% 100%, 6% 78%, 0% 43%, 17% 12%)', // Target shape of the clip-path
    }, 0)
    .to(allItems, { // Animation target state
        ease: 'power3',
        stagger: animationSettings.delayFactor, // Time between each item's animation
        'clip-path': 'polygon(50% 0%, 100% 0%, 100% 43%, 100% 100%, 68% 100%, 32% 100%, 0% 100%, 0% 43%, 0% 0%)', // Target shape of the clip-path
```

### page-transitions/4 — Pixel Transition | Demo 3
- **Folder:** `PixelTransition-main` · **LOC:** 3653 · **Visual:** `assets/visuals/page-transitions/4.jpg`
- **Stack:** GSAP, imagesLoaded
- **Techniques:** Marquee/infinite, Stagger, Easing curves, Custom cursor
- **Entry files:** `index6.html` (257L), `index.html` (256L), `index4.html` (257L), `index2.html` (257L), `index3.html` (257L), `index5.html` (257L)
- **Timing:** durations ['0.5', '0.3', '0.8', '0.25', '0.7']; eases ['none', 'power4', 'power2.in', 'power3', 'power3.inOut']
- **Events:** click
- **CSS keyframes:** loaderAnim
- **Selectors:** `.content__img`, `.overlay`, `.intro`, `.intro__image`, `.content-wrap > .content`, `.content__back`
- **Core snippet** (`js/demo5/overlay.js` L71):
```js
                stagger: {
                    grid: [this.options.rows, this.options.columns],
                    from: 0,
                    each: 0.05,
                    ease: 'none'
                }
            };
            const config = Object.assign({}, defaultConfig, customConfig);

            gsap.set(this.DOM.el, {opacity: 1});
            gsap.fromTo(this.cells.flat().map(cell => cell.DOM.el), {
                scaleY: 0,
                opacity: 0,
                transformOrigin: config.transformOrigin
```

### page-transitions/5 — Cover Page Transition
- **Folder:** `CoverPageTransition-main` · **LOC:** 954 · **Visual:** `assets/visuals/page-transitions/5.jpg`
- **Stack:** GSAP, SplitText, SplitType/Splitting, imagesLoaded
- **Techniques:** Text splitting, Marquee/infinite, Timeline sequencing, Stagger, Easing curves, Custom cursor
- **Entry files:** `css/base.css` (436L), `index.html` (115L), `js/index.js` (150L), `js/textLinesReveal.js` (123L), `js/item.js` (57L), `js/preview.js` (42L)
- **Timing:** durations ['1', '1.1', '2', '0.7']; eases ['expo', 'power3.inOut', 'power4.inOut', 'power4']
- **Events:** click, resize, mouseenter, mouseleave
- **CSS keyframes:** loaderAnim
- **Selectors:** `.content`, `.frame`, `.overlay__row`, `.preview`, `.item`, `.item__img`
- **Core snippet** (`js/item.js` L41):
```js
            gsap.killTweensOf(this.DOM.imageInner);
            gsap.to(this.DOM.imageInner, {
                duration: 2,
                ease: 'power4',
                scale: 1.2
            });
        });
        this.DOM.link.addEventListener('mouseleave', () => {
            gsap.killTweensOf(this.DOM.imageInner);
            gsap.to(this.DOM.imageInner, {
                duration: 0.7,
                ease: 'expo',
                scale: 1
            });
```

### page-transitions/6 — Slice Revealer | Demo 3
- **Folder:** `SliceRevealer-master` · **LOC:** 1356 · **Visual:** `assets/visuals/page-transitions/6.jpg`
- **Stack:** Anime.js, imagesLoaded
- **Techniques:** Scroll-driven, Marquee/infinite, Easing curves, Custom cursor
- **Entry files:** `css/base.css` (443L), `js/demo3.js` (189L), `index3.html` (115L), `index2.html` (115L), `js/uncover.js` (107L), `js/demo1.js` (132L)
- **Timing:** durations ['600', '300', '400', '1200', '800']; eases -
- **Events:** click, keydown
- **CSS keyframes:** loaderAnim
- **Selectors:** `.slide__img`, `.pagination__item--current`, `.scroll-img`, `.slide`, `.slides`, `.pagination`
- **Core snippet** (`css/base.css` L66):
```css
	left: 50%;
	width: 60px;
	height: 60px;
	margin: -30px 0 0 -30px;
	pointer-events: none;
	border-radius: 50%;
	opacity: 0.4;
	background: var(--color-link);
	animation: loaderAnim 0.7s linear infinite alternate forwards;
}

@keyframes loaderAnim {
	to {
		opacity: 1;
```

### page-transitions/7 — Home Page
- **Folder:** `files` · **LOC:** 482 · **Visual:** `assets/visuals/page-transitions/7.jpg`
- **Stack:** GSAP, SplitType/Splitting, Lenis
- **Techniques:** clip-path, Text splitting, Stagger, Easing curves, Page transitions (SPA), View Transitions API, Custom cursor
- **Entry files:** `style.css` (239L), `app.js` (93L), `about.html` (55L), `work.html` (55L), `index.html` (40L)
- **Timing:** durations ['1', '0.5', '2']; eases ['power4.out', 'cubic-bezier(0.87, 0, 0.13, 1)']
- **Events:** DOMContentLoaded, navigate
- **CSS keyframes:** move-out, move-in
- **Selectors:** `.hero h1`, `.info p`, `.info p .line`
- **Core snippet** (`style.css` L216):
```css
@keyframes move-out {
  from {
    opacity: 1;
    transform: translateY(0);
  }
  to {
    opacity: 0.4;
    transform: translateY(-35%);
  }
}
@keyframes move-in {
  from {
    clip-path: polygon(0% 100%, 100% 100%, 100% 100%, 0% 100%);
  }
```

### page-transitions/8 — barbajs-page-transition-main
- **Folder:** `barbajs-page-transition-main` · **LOC:** 1464 · **Visual:** `assets/visuals/page-transitions/8.jpg`
- **Stack:** GSAP, SplitText, DrawSVG, MorphSVG, CustomEase, Three.js, Barba, Vite
- **Techniques:** GLSL shaders, rAF loop, clip-path, Text splitting, Timeline sequencing, Stagger, Easing curves, Noise (simplex/perlin), Page transitions (SPA), Custom cursor
- **Entry files:** `src/scripts/app.js` (610L), `src/styles/app.css` (369L), `src/scripts/components/webgl-page-transition.js` (121L), `src/scripts/components/motion-text.js` (92L), `src/components/TransitionSvgWrapper.astro` (14L), `src/layouts/Layout.astro` (34L)
- **Timing:** durations ['1', '0.5', '0.8', '1.4', '1.25']; eases ['power3', 'sine.inOut', 'power1.in', 'sine.in', 'sine']
- **Shader uniforms:** uProgress, uColor
- **Events:** resize, DOMContentLoaded, click
- **Selectors:** `[data-motion-text]`, `.content__wrapper`
- **Core snippet** (`src/scripts/components/webgl-page-transition.js` L66):
```js
  createGeometry() {
    this.geometry = new THREE.PlaneGeometry(1, 1);
  }

  createMesh() {
    this.material = new THREE.ShaderMaterial({
      uniforms: {
        uColor: {
          value: new THREE.Vector3(
            this.color.r / 255,
            this.color.g / 255,
            this.color.b / 255,
          ),
        },
```

### page-transitions/9 — Unreveal Effects for Content Previews | Demo 3
- **Folder:** `UnrevealEffects-main` · **LOC:** 1768 · **Visual:** `assets/visuals/page-transitions/9.jpg`
- **Stack:** GSAP, Flip, imagesLoaded
- **Techniques:** clip-path, Marquee/infinite, Timeline sequencing, Stagger, Easing curves, Custom cursor
- **Entry files:** `css/base.css` (544L), `index.html` (164L), `index2.html` (162L), `index3.html` (154L), `js/index3.js` (242L), `js/index2.js` (219L)
- **Timing:** durations ['0.8', '1.1', '0.2', '1', '0.6']; eases ['power2', 'power4', 'expo', 'power4.inOut', 'power1.in']
- **Events:** click, mouseenter, mouseleave, resize
- **CSS keyframes:** loaderAnim
- **Selectors:** `.preview__item`, `.content__item`, `.preview__back`, `.content__overlay`, `.oh__inner`, `.content__overlay > .overlay__inner`
- **Core snippet** (`js/index2.js` L56):
```js
            },
            onStart: () => {
                bodyEl.classList.add('preview-open');
                gsap.set(previewItem.DOM.el, {
                    clipPath: `circle(0vmax at ${winsize.width/2}px ${winsize.height/2}px)`
                });
                
                gsap.set(previewItem.DOM.img, {scale: 0.8});
                gsap.set(previewItem.DOM.title, {scale: 1.6});
                gsap.set(previewItem.DOM.boxes, {
                    xPercent: pos => pos ? 20 : -20
                });
                gsap.set(backCtrl, {x: '+=15%', opacity: 0});

```

### page-transitions/10 — Kinetic Typography Page Transition
- **Folder:** `KineticTypePageTransition-main` · **LOC:** 852 · **Visual:** `assets/visuals/page-transitions/10.jpg`
- **Stack:** GSAP, imagesLoaded
- **Techniques:** Marquee/infinite, Timeline sequencing, Stagger, Easing curves, Custom cursor
- **Entry files:** `css/base.css` (433L), `index.html` (103L), `js/index.js` (180L), `js/typeTransition.js` (59L), `js/item.js` (41L), `js/article.js` (24L)
- **Timing:** durations ['1', '0.8', '1.5', '0.7', '1.4']; eases ['power1.in', 'power2.inOut', 'expo', 'power4.in', 'power3']
- **Events:** click, mouseenter, mouseleave
- **CSS keyframes:** loaderAnim
- **Selectors:** `[data-type-transition]`, `.frame`, `.item-wrap`, `.item`, `.back`, `.type__line`
- **Core snippet** (`js/index.js` L66):
```js
        duration: 0.8,
        ease: 'power3',
        opacity: 0,
        onComplete: () => gsap.set(frameEl, {pointerEvents: 'none'})
    }, 'start')
    
    // text transition starts here
    .add(typeT.in().play(), 'typeTransition')

    // add current class to the item's article and set the pointer events
    .add(() => {
        gsap.set(backCtrl, {pointerEvents: 'auto'})
        gsap.set(itemsWrap, { pointerEvents: 'none' });
        itemsInstanceArr[currentItem].DOM.article.classList.add('article--current');
```

### page-transitions/11 — Home Page
- **Folder:** `files` · **LOC:** 285 · **Visual:** `assets/visuals/page-transitions/11.jpg`
- **Stack:** GSAP
- **Techniques:** Stagger, Easing curves
- **Entry files:** `about.html` (51L), `index.html` (51L), `contact.html` (51L), `app.js` (56L), `style.css` (76L)
- **Timing:** durations ['1']; eases -
- **Events:** DOMContentLoaded, click
- **Selectors:** `a`
- **Core snippet** (`app.js` L6):
```js
  const ease = "power4.inOut";
  revealTransition().then(() => {
    gsap.set(".block", { visibility: "hidden" });
  });
  function revealTransition() {
    return new Promise((resolve) => {
      gsap.set(".block", { scaleY: 1 });
      gsap.to(".block", {
        scaleY: 0,
        duration: 1,
        stagger: {
          each: 0.1,
          from: "start",
          grid: "auto",
```

### page-transitions/12 — block-reveal-page-transition
- **Folder:** `block-reveal-page-transition` · **LOC:** 303 · **Visual:** `assets/visuals/page-transitions/12.jpg`
- **README:** This is a [Next.js](https://nextjs.org) project bootstrapped with [`create-next-app`](https://nextjs.org/docs/app/api-reference/cli/create-next-app). ## Getting Started First, run the development server: ```bash
- **Stack:** GSAP, React, Next.js
- **Techniques:** Stagger, Easing curves
- **Entry files:** `src/providers/TransitionProvider.jsx` (81L), `src/app/globals.css` (98L), `README.md` (36L), `src/app/layout.js` (22L), `src/components/Nav.jsx` (12L), `src/app/station/page.js` (12L)
- **Timing:** durations ['0.05']; eases ['power2.inOut']
- **Events:** resize
- **Core snippet** (`src/providers/TransitionProvider.jsx` L56):
```js
          opacity: 1,
          duration: 0.05,
          ease: "power2.inOut",
          stagger: { amount: 0.5, from: "random" },
          onComplete: next,
        });
        return () => tween.kill();
      }}
      enter={(next) => {
        gsap.set(blocksRef.current, { opacity: 1 });
        const tween = gsap.to(blocksRef.current, {
          opacity: 0,
          duration: 0.05,
          delay: 0.3,
```

### page-transitions/13 — files
- **Folder:** `files` · **LOC:** 592 · **Visual:** `assets/visuals/page-transitions/13.jpg`
- **README:** This is a [Next.js](https://nextjs.org) project bootstrapped with [`create-next-app`](https://nextjs.org/docs/app/api-reference/cli/create-next-app). ## Getting Started First, run the development server: ```bash
- **Stack:** GSAP, ScrollTrigger, SplitText, Lenis, React, Next.js
- **Techniques:** Scroll-driven, SVG path draw, Text splitting, Timeline sequencing, Stagger, Easing curves
- **Entry files:** `src/components/PageTransition.jsx` (219L), `src/app/globals.css` (140L), `src/components/Copy.jsx` (89L), `README.md` (36L), `src/components/Logo.jsx` (18L), `src/app/layout.js` (21L)
- **Timing:** durations ['0.4', '1', '0.2', '2', '0.25']; eases ['power2.out', 'power2.inOut', 'power4.out']
- **ScrollTrigger:** `scrollTrigger: { trigger: containerRef.current, start: "top 75%", once: true, }`
- **Events:** click
- **Selectors:** `path`, `a[href^=`
- **Core snippet** (`src/components/Copy.jsx` L6):
```js
import { SplitText } from "gsap/SplitText";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import { useGSAP } from "@gsap/react";

gsap.registerPlugin(SplitText, ScrollTrigger);

export default function Copy({ children, animateOnScroll = true, delay = 0 }) {
  const containerRef = useRef(null);
  const elementRefs = useRef([]);
  const splitRefs = useRef([]);
  const chars = useRef([]);

  useGSAP(
    () => {
```

### page-transitions/14 — svg-page-transition-master
- **Folder:** `svg-page-transition-master` · **LOC:** 252 · **Visual:** `assets/visuals/page-transitions/14.jpg`
- **README:** This is a [Next.js](https://nextjs.org) project bootstrapped with [`create-next-app`](https://github.com/vercel/next.js/tree/canary/packages/create-next-app). ## Getting Started First, run the development server: ```bash
- **Stack:** GSAP, DrawSVG, React, Next.js, Tailwind
- **Techniques:** Timeline sequencing, Easing curves
- **Entry files:** `src/components/pagetransition/TransitionWrapper.jsx` (94L), `README.md` (36L), `src/app/layout.js` (29L), `src/components/Nav.jsx` (16L), `src/app/globals.css` (26L), `eslint.config.mjs` (16L)
- **Timing:** durations ['.5', '1.5']; eases ['power2.inOut']
- **Core snippet** (`src/components/pagetransition/TransitionWrapper.jsx` L16):
```js
        if (svgPathRef.current){
            gsap.set(svgPathRef.current,{
                drawSVG: "0%",
                strokeWidth: 2,
            })
        }
    },[])

    return (
        <TransitionRouter auto
        
        leave={(next)=>{
            const tl = gsap.timeline({onComplete: next})

```

### page-transitions/15 — pagetransition-waabi-main
- **Folder:** `pagetransition-waabi-main` · **LOC:** 213 · **Visual:** `assets/visuals/page-transitions/15.jpg`
- **README:** This is a [Next.js](https://nextjs.org) project bootstrapped with [`create-next-app`](https://github.com/vercel/next.js/tree/canary/packages/create-next-app). ## Getting Started First, run the development server: ```bash
- **Stack:** GSAP, React, Next.js, Tailwind
- **Techniques:** clip-path, Blend modes, Easing curves, Page transitions (SPA), View Transitions API
- **Entry files:** `README.md` (36L), `src/app/globals.css` (55L), `src/app/layout.js` (28L), `src/app/page.js` (24L), `src/app/about/page.js` (23L), `src/components/Nav.jsx` (18L)
- **Timing:** durations -; eases ['cubic-bezier(0.76, 0, 0.24, 1)']
- **CSS keyframes:** center-clip-reveal
- **Core snippet** (`src/app/globals.css` L41):
```css

@keyframes center-clip-reveal {
  0%{
    clip-path: inset(50% 50% 50% 50% round 2vw);
    transform: scale(1.4);
  }
  78%{
    clip-path: inset(0% 0% 0% 0% round 2vw);
    transform: scale(1);
  }
  100% {
    clip-path: inset(0% 0% 0% 0% round 0);
    transform: scale(1);
  }
```

### page-transitions/16 — SVG Stroke Page Transition
- **Folder:** `SVG-Page-transition-main` · **LOC:** 283 · **Visual:** `assets/visuals/page-transitions/16.jpg`
- **Stack:** GSAP
- **Techniques:** SVG path draw, Timeline sequencing, Easing curves, Page transitions (SPA)
- **Entry files:** `index.html` (73L), `script.js` (109L), `styles.css` (100L), `README.md` (1L)
- **Timing:** durations ['1']; eases ['power1.inOut']
- **Events:** click, popstate
- **Selectors:** `.transition-svg svg`, `path`, `page-content`, `[data-link]`
- **Core snippet** (`script.js` L46):
```js
        {
          strokeDashoffset: -length,
          attr: { "stroke-width": 200 },
          duration: 1,
          ease: "power1.inOut",
          onComplete: () => {
            gsap.set(path, { strokeDashoffset: length });
          },
        },
        0,
      );
    });
  });
}
```

### page-transitions/17 — DetroitParis Infinite Slider | Codegrid
- **Folder:** `codegrid-detroit-paris-infinite-slider` · **LOC:** 203 · **Visual:** `assets/visuals/page-transitions/17.jpg`
- **Stack:** GSAP, Lenis
- **Techniques:** Lerp/smoothing, rAF loop, Mouse tracking, Touch/drag, Marquee/infinite, Custom cursor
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
