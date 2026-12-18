# Text Animations — per-effect notes (17 effects)

Auto-extracted facts from the real source (stack, timing, triggers, snippet). Visual: `assets/visuals/<id>.jpg` (2x2 contact sheet of the demo video, time order). Full code: `assets/source/<id>/`.

### text-animations/1 — On-Scroll Text Motion
- **Folder:** `ScrollTextMotion-main` · **LOC:** 821 · **Visual:** `assets/visuals/text-animations/1.jpg`
- **Stack:** GSAP, ScrollTrigger, Flip
- **Techniques:** Scroll-driven, Marquee/infinite, Stagger, Easing curves, Custom cursor, Image distortion/displacement
- **Entry files:** `index.html` (274L), `js/index.js` (233L), `css/base.css` (314L)
- **Timing:** durations ['0.7', '0.5']; eases ['expo', 'power3.in']
- **ScrollTrigger:** `scrollTrigger: { trigger: el, start: 'clamp(bottom bottom-=10%)', end: 'clamp(center center)', scrub: true, }` | `scrollTrigger: { trigger: el, start: 'clamp(center center)', end: 'clamp(top top)', scrub: true, }`
- **Events:** resize
- **CSS keyframes:** blink-cursor
- **Selectors:** `.el`, `.logo > span`, `.related`, `.grid__item`
- **Core snippet** (`js/index.js` L206):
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

// ------------------------------------------------------------
```

### text-animations/2 — 3D Text Circle Animation | Codrops
- **Folder:** `3d-text-circle-animation-main` · **LOC:** 949 · **Visual:** `assets/visuals/text-animations/2.jpg`
- **Stack:** GSAP, Three.js, OrbitControls, Vite, Tweakpane/dat.gui
- **Techniques:** GLSL shaders, Lerp/smoothing, rAF loop, Mouse tracking, Touch/drag, Marquee/infinite, Timeline sequencing, Easing curves, Custom cursor, Text/Font MSDF
- **Entry files:** `src/style.css` (218L), `src/components/text.js` (130L), `src/components/gallery.js` (146L), `src/components/canvas.js` (126L), `src/shaders/text-vertex.glsl` (83L), `src/main.js` (83L)
- **Timing:** durations ['0.8']; eases ['cubic-bezier(0.6, 0.01, -0.05, 0.9)']
- **Shader uniforms:** uSpeed, uAmplitude, uOpacity, uThreshold, uAlphaTest, uColor, uColorBlack, uMap
- **Events:** resize, mousedown, mouseup, pointermove, touchstart, touchmove
- **CSS keyframes:** loaderAnim
- **Selectors:** `webgl`
- **Core snippet** (`src/components/gallery.js` L126):
```js
    this.y.current = lerp(this.y.current, this.y.target, this.y.lerp);

    this.scroll.y = this.y.current;

    this.speed.target = (this.y.target - this.y.current) * 0.001;
    this.speed.current = lerp(
      this.speed.current,
      this.speed.target,
      this.speed.lerp
    );

    this.texts.map((text) =>
      text.update(
        this.scroll,
```

### text-animations/3 — sketch 492
- **Folder:** `sketch492-main` · **LOC:** 2212 · **Visual:** `assets/visuals/text-animations/3.jpg`
- **Stack:** GSAP, Three.js, Matter.js, Vite, WebGL raw
- **Techniques:** rAF loop, Mouse tracking, Touch/drag, Scroll-driven, Easing curves
- **Entry files:** `core/mouseMgr.ts` (399L), `libs/util.ts` (297L), `core/myDisplay.ts` (221L), `src/line.ts` (146L), `core/func.ts` (124L), `libs/display.ts` (131L)
- **Events:** touchstart, touchend, touchmove, mousedown, mouseup, mousemove
- **Selectors:** `main`, `.l-header`, `.l-footer`, `.js-lvh`, `.js-svh`, `.l-wrapper`
- **Core snippet** (`core/tween.ts` L91):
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
  }
```

### text-animations/4 — Component Demo
- **Folder:** `files` · **LOC:** 234 · **Visual:** `assets/visuals/text-animations/4.jpg`
- **Stack:** GSAP, ScrollTrigger, SplitText
- **Techniques:** rAF loop, Mouse tracking, Touch/drag, Scroll-driven, Text splitting, Custom cursor
- **Entry files:** `script.js` (130L), `index.html` (38L), `style.css` (66L)
- **Timing:** durations -; eases ['none']
- **Events:** pointermove, pointerenter, pointerleave, touchmove, resize, scroll
- **Selectors:** `.text-block`, `p`
- **Core snippet** (`index.html` L21):
```html
               Similique pariatur dignissimos porro eius quam doloremque
               et enim velit nobis maxime.
            </p>
         </div>
      </div>
   </div>
   <!-- ======================= -->

   <!-- Connected libs -->
   <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.1/dist/gsap.min.js"></script>
   <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.1/dist/ScrollTrigger.min.js"></script>
   <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.1/dist/ScrambleTextPlugin.min.js"></script>
   <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.1/dist/SplitText.min.js"></script>
   <!-- Connected script -->
```

### text-animations/5 — On-Scroll Typygorahy Animations | Set 2
- **Folder:** `OnScrollTypographyAnimations-main` · **LOC:** 2158 · **Visual:** `assets/visuals/text-animations/5.jpg`
- **Stack:** GSAP, ScrollTrigger, SplitType/Splitting, Lenis
- **Techniques:** Lerp/smoothing, rAF loop, Scroll-driven, Perspective 3D (CSS), Text splitting, Marquee/infinite, Timeline sequencing, Stagger, Easing curves, Custom cursor
- **Entry files:** `js/index2.js` (519L), `js/index.js` (538L), `index.html` (267L), `index2.html` (155L), `src/index2.html` (155L), `css/base.css` (509L)
- **Timing:** durations ['1', '0.03', '0.25']; eases ['power1.inOut', 'none', 'power4', 'expo', 'power2.inOut']
- **ScrollTrigger:** `scrollTrigger: { trigger: title, start: 'top bottom', end: 'top top', scrub: true, }` | `scrollTrigger: { trigger: title, start: 'top bottom-=20%', end: 'center top+=20%', scrub: true, }`
- **CSS keyframes:** loaderAnim
- **Selectors:** `.char`, `.word`, `.content__title[data-splitting][data-effect16]`, `.content__title[data-splitting][data-effect17]`, `.content__title[data-splitting][data-effect18]`, `.content__title[data-splitting][data-effect19]`
- **Core snippet** (`js/index2.js` L31):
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

### text-animations/6 — On-Scroll Typygorahy Animations | Set 2 | Codrops
- **Folder:** `OnScrollTypographyAnimations-main` · **LOC:** 2003 · **Visual:** `assets/visuals/text-animations/6.jpg`
- **Stack:** GSAP, ScrollTrigger, SplitType/Splitting, Lenis
- **Techniques:** Lerp/smoothing, rAF loop, Scroll-driven, Perspective 3D (CSS), Text splitting, Marquee/infinite, Timeline sequencing, Stagger, Easing curves, Custom cursor
- **Entry files:** `js/index2.js` (519L), `js/index.js` (538L), `index.html` (267L), `index2.html` (155L), `css/base.css` (509L), `js/utils.js` (15L)
- **Timing:** durations ['1', '0.03', '0.25']; eases ['power1.inOut', 'none', 'power4', 'expo', 'power2.inOut']
- **ScrollTrigger:** `scrollTrigger: { trigger: title, start: 'top bottom', end: 'top top', scrub: true, }` | `scrollTrigger: { trigger: title, start: 'top bottom-=20%', end: 'center top+=20%', scrub: true, }`
- **CSS keyframes:** loaderAnim
- **Selectors:** `.char`, `.word`, `.content__title[data-splitting][data-effect16]`, `.content__title[data-splitting][data-effect17]`, `.content__title[data-splitting][data-effect18]`, `.content__title[data-splitting][data-effect19]`
- **Core snippet** (`js/index2.js` L31):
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

### text-animations/7 — sketch 491
- **Folder:** `sketch491-main` · **LOC:** 2193 · **Visual:** `assets/visuals/text-animations/7.jpg`
- **Stack:** GSAP, Matter.js, Vite, WebGL raw
- **Techniques:** rAF loop, Mouse tracking, Touch/drag, Scroll-driven, Easing curves
- **Entry files:** `core/mouseMgr.ts` (399L), `libs/util.ts` (297L), `core/myDisplay.ts` (221L), `core/func.ts` (124L), `src/line.ts` (130L), `libs/display.ts` (131L)
- **Events:** touchstart, touchend, touchmove, mousedown, mouseup, mousemove
- **Selectors:** `main`, `.l-header`, `.l-footer`, `.js-lvh`, `.js-svh`, `.l-wrapper`
- **Core snippet** (`core/tween.ts` L91):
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
  }
```

### text-animations/8 — animated-verbs-ii
- **Folder:** `animated-verbs-ii` · **LOC:** 231 · **Visual:** `assets/visuals/text-animations/8.jpg`
- **Stack:** SplitType/Splitting
- **Techniques:** Text splitting, Marquee/infinite, Easing curves
- **Entry files:** `src/style.scss` (222L), `src/index.html` (8L), `src/script.js` (1L)
- **Timing:** durations -; eases ['cubic-bezier(0.25, 0.46, 0.45, 0.94)']
- **CSS keyframes:** fade, rise, ghost, rock, sail
- **Core snippet** (`src/index.html` L1):
```html
<main class="container">
  <h2 data-splitting class="headline headline--yell">yelling</h2>
  <h2 data-splitting class="headline headline--ghost">ghosting</h2>
  <h2 data-splitting class="headline headline--sail">sailing</h2>
  <h2 data-splitting class="headline headline--shiver">shivering</h2>
  <h2 data-splitting class="headline headline--fade">fading</h2>
  <h2 data-splitting class="headline headline--rock">rocking</h2>
</main>
```

### text-animations/9 — morphsvg-converttopath
- **Folder:** `morphsvg-converttopath` · **LOC:** 58 · **Visual:** `assets/visuals/text-animations/9.jpg`
- **Stack:** GSAP, MorphSVG
- **Techniques:** Timeline sequencing, Easing curves
- **Entry files:** `src/index.html` (31L), `src/script.js` (13L), `src/style.css` (14L)
- **Timing:** durations -; eases ['power2.inOut']
- **Core snippet** (`src/style.css` L1):
```css
body {
  width:100%;
  height:100vh;
  margin:0;
  padding:0;
  background:#0e100f;
  display:flex;
  align-items:center;
  justify-content:center;
}

svg {  
  max-width:1200px;
}
```

### text-animations/10 — Component
- **Folder:** `files` · **LOC:** 333 · **Visual:** `assets/visuals/text-animations/10.jpg`
- **Stack:** GSAP, ScrollTrigger
- **Techniques:** Scroll-driven, Blend modes
- **Entry files:** `index.html` (167L), `script.js` (73L), `styles.css` (93L)
- **ScrollTrigger:** `ScrollTrigger.create({ trigger: row, start: () => `top+=${getStickyBarCenter() - 650}` | `ScrollTrigger.create({ trigger: row, start: () => `top+=${getStickyBarCenter() - 400}`
- **Events:** DOMContentLoaded
- **Selectors:** `.row`, `.sticky-bar`, `.trigger-footer`, `p`
- **Core snippet** (`script.js` L1):
```js
document.addEventListener("DOMContentLoaded", function () {
    gsap.registerPlugin(ScrollTrigger);

    const stickyBar = document.querySelector(".sticky-bar");
    const footerTrigger = document.querySelector(".trigger-footer");
    const footerTriggerHeight = footerTrigger.offsetHeight;

    function getStickyBarCenter() {
      return stickyBar.offsetTop + stickyBar.offsetHeight / 2;
    }

    document.querySelectorAll(".row").forEach((row) => {
      ScrollTrigger.create({
        trigger: row,
```

### text-animations/11 — Component Demo
- **Folder:** `files` · **LOC:** 336 · **Visual:** `assets/visuals/text-animations/11.jpg`
- **Stack:** GSAP, ScrollTrigger, SplitType/Splitting, Lenis, Matter.js
- **Techniques:** rAF loop, Scroll-driven, Sticky/pin, Text splitting, Timeline sequencing, Easing curves
- **Entry files:** `script.js` (192L), `index.html` (58L), `style.css` (86L)
- **Timing:** durations ['0.5', '0.1', '2']; eases ['power2.inOut', 'power2.in', 'power2.out']
- **ScrollTrigger:** `scrollTrigger: { trigger: '.sticky', start: 'top top', end: `+=${window.innerHeight * 4}`
- **Events:** DOMContentLoaded
- **Selectors:** `.sticky`
- **Core snippet** (`script.js` L1):
```js
document.addEventListener('DOMContentLoaded', () => {
	const lenis = new Lenis()
	lenis.on('scroll', ScrollTrigger.update)
	gsap.ticker.add(time => {
		lenis.raf(time * 1e3)
	})
	gsap.ticker.lagSmoothing(0)
	const highlightWords = [
		'consectetur',
		'Lorem',
		'veritatis',
		'autem',
		'obcaecati',
		'magnam',
```

### text-animations/12 — next-text-reveal-animation
- **Folder:** `next-text-reveal-animation` · **LOC:** 265 · **Visual:** `assets/visuals/text-animations/12.jpg`
- **README:** This is a [Next.js](https://nextjs.org) project bootstrapped with [`create-next-app`](https://nextjs.org/docs/app/api-reference/cli/create-next-app). ## Getting Started First, run the development server: ```bash
- **Stack:** GSAP, ScrollTrigger, SplitText, Lenis, React
- **Techniques:** Scroll-driven, Text splitting, Timeline sequencing, Stagger, Easing curves
- **Entry files:** `src/components/AnimatedHeader/AnimatedHeader.jsx` (111L), `README.md` (36L), `src/app/globals.css` (55L), `src/app/page.js` (31L), `src/app/layout.js` (14L), `src/components/AnimatedHeader/AnimatedHeader.css` (12L)
- **Timing:** durations -; eases ['power3.out']
- **ScrollTrigger:** `ScrollTrigger.create({ trigger: el, start: "top 100%", onEnter: () => tl.restart(), onLeaveBack: () => tl.pause(0), }` | `ScrollTrigger.create({ trigger: el, start: "top 90%", end: "top 45%", scrub: true, animation: tl, }`
- **Core snippet** (`src/components/AnimatedHeader/AnimatedHeader.jsx` L1):
```js
"use client";
import React, { useRef } from "react";
import gsap from "gsap";
import { SplitText } from "gsap/SplitText";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import { useGSAP } from "@gsap/react";
import "./AnimatedHeader.css";

gsap.registerPlugin(SplitText, ScrollTrigger);

export default function AnimatedHeader({
  children,
  animateOnScroll = false,
  scrub = false,
```

### text-animations/13 — SeventeenAgency Scroll Animation
- **Folder:** `seventeenagency-scroll-animation` · **LOC:** 224 · **Visual:** `assets/visuals/text-animations/13.jpg`
- **Stack:** GSAP, ScrollTrigger, Lenis
- **Techniques:** rAF loop, Scroll-driven, Marquee/infinite
- **Entry files:** `script.js` (78L), `index.html` (51L), `styles.css` (95L)
- **ScrollTrigger:** `ScrollTrigger.create({ trigger: row, start: () => `top+=${getVisualCenter() - 550}` | `ScrollTrigger.create({ trigger: row, start: () => `top+=${getVisualCenter() - 400}`
- **Selectors:** `.contact-info`, `.contact-visual`, `.contact-info-row`, `.contact-icon img`
- **Core snippet** (`script.js` L1):
```js
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import Lenis from "lenis";

gsap.registerPlugin(ScrollTrigger);

const lenis = new Lenis({ infinite: true });
lenis.on("scroll", ScrollTrigger.update);
gsap.ticker.add((time) => lenis.raf(time * 1000));
gsap.ticker.lagSmoothing(0);

const contactInfo = document.querySelector(".contact-info");
const contactRowMaxGap = window.innerWidth < 1000 ? 5 : 10;

```

### text-animations/14 — Component Demo
- **Folder:** `files` · **LOC:** 315 · **Visual:** `assets/visuals/text-animations/14.jpg`
- **Stack:** GSAP, ScrollTrigger, SplitText
- **Techniques:** rAF loop, Scroll-driven, Text splitting, Marquee/infinite
- **Entry files:** `script.js` (105L), `index.html` (68L), `style.css` (142L)
- **ScrollTrigger:** `ScrollTrigger.create({ trigger: '.container', start: 'top top', end: 'bottom bottom', onUpdate: self => { const scrollProgress = self.progress gsap.set(indicator, { '--progress': scrollProgress }`
- **Events:** DOMContentLoaded
- **Selectors:** `.scroll-indicator`, `.marquee-track`
- **Core snippet** (`script.js` L11):
```js
		onChange: self => {
			targetVelocity = Math.abs(self.deltaY) * 0.002
		},
	})

	// --------- SplitText ----------
	const textBlocks = gsap.utils.toArray('.copy-block p')
	const splitInstances = textBlocks.map(block =>
		SplitText.create(block, { type: 'words', mask: 'words' }),
	)

	gsap.set(splitInstances[1].words, { yPercent: 100 })
	gsap.set(splitInstances[2].words, { yPercent: 100 })

```

### text-animations/15 — landonorris-text-reveal-animation-nextjs
- **Folder:** `landonorris-text-reveal-animation-nextjs` · **LOC:** 408 · **Visual:** `assets/visuals/text-animations/15.jpg`
- **README:** This is a [Next.js](https://nextjs.org) project bootstrapped with [`create-next-app`](https://nextjs.org/docs/app/api-reference/cli/create-next-app). ## Getting Started First, run the development server: ```bash
- **Stack:** GSAP, ScrollTrigger, SplitText, Lenis, React
- **Techniques:** Scroll-driven, Blend modes, Text splitting, Timeline sequencing, Stagger, Easing curves
- **Entry files:** `src/components/Copy.jsx` (129L), `src/app/page.js` (87L), `src/app/globals.css` (136L), `README.md` (36L), `src/app/layout.js` (14L), `next.config.mjs` (6L)
- **Timing:** durations -; eases ['power4.inOut']
- **ScrollTrigger:** `ScrollTrigger.create({ trigger: containerRef.current, start: "top 90%", once: true, onEnter: () => tl.play(), }`
- **Selectors:** `.block-line-wrapper`
- **Core snippet** (`src/components/Copy.jsx` L1):
```js
"use client";
import React, { useRef } from "react";

import gsap from "gsap";
import { SplitText } from "gsap/SplitText";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import { useGSAP } from "@gsap/react";

gsap.registerPlugin(SplitText, ScrollTrigger);

export default function Copy({
  children,
  animateOnScroll = true,
  delay = 0,
```

### text-animations/16 — MenuXL Text Displacement Animation
- **Folder:** `menuxl-text-displacement-animation` · **LOC:** 201 · **Visual:** `assets/visuals/text-animations/16.jpg`
- **Stack:** vanilla HTML/CSS/JS
- **Techniques:** rAF loop, Mouse tracking
- **Entry files:** `script.js` (117L), `index.html` (31L), `styles.css` (53L)
- **Events:** DOMContentLoaded, mousemove
- **Core snippet** (`script.js` L91):
```js
          } else {
            element.targetX = 0;
            element.targetY = 0;
          }
        });
      });

      const animate = () => {
        const lerpFactor = 0.1;

        animatedElements.forEach((element) => {
          element.currentX += (element.targetX - element.currentX) * lerpFactor;
          element.currentY += (element.targetY - element.currentY) * lerpFactor;

```

### text-animations/17 — files
- **Folder:** `files` · **LOC:** 477 · **Visual:** `assets/visuals/text-animations/17.jpg`
- **README:** This is a [Next.js](https://nextjs.org) project bootstrapped with [`create-next-app`](https://nextjs.org/docs/app/api-reference/cli/create-next-app). ## Getting Started First, run the development server: ```bash
- **Stack:** GSAP, ScrollTrigger, SplitText, Lenis, React
- **Techniques:** Scroll-driven, Blend modes, Text splitting, Stagger, Easing curves
- **Entry files:** `src/app/page.js` (134L), `src/components/Copy.jsx` (101L), `src/app/globals.css` (188L), `README.md` (36L), `src/app/layout.js` (14L), `next.config.mjs` (4L)
- **Timing:** durations ['1']; eases ['power4.out']
- **ScrollTrigger:** `scrollTrigger: { trigger: containerRef.current, start: "top 75%", once: true, }`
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
  const lines = useRef([]);

  useGSAP(
    () => {
```
