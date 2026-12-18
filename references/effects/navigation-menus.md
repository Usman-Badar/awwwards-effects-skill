# Navigation Menus — per-effect notes (21 effects)

Auto-extracted facts from the real source (stack, timing, triggers, snippet). Visual: `assets/visuals/<id>.jpg` (2x2 contact sheet of the demo video, time order). Full code: `assets/source/<id>/`.

### navigation-menus/1 — Component Demo
- **Folder:** `files` · **LOC:** 442 · **Visual:** `assets/visuals/navigation-menus/1.jpg`
- **Stack:** GSAP, SplitText, CustomEase
- **Techniques:** Blend modes, Text splitting, Timeline sequencing, Stagger, Easing curves, Custom cursor
- **Entry files:** `style.css` (256L), `index.html` (101L), `script.js` (85L)
- **Timing:** durations ['1', '0.75']; eases ['jump', 'power3.out']
- **Events:** click
- **Selectors:** `.menu`, `.nav__btn-toggle`
- **Core snippet** (`script.js` L1):
```js
/* =====================================================
   ELMANTO MENU — script.js
   Two-sided "unrolling" background reveal + staggered
   line-by-line text animation using SplitText.
   ===================================================== */

/* Register the GSAP plugins so we can use them below.
   SplitText  — splits text into line spans.
   CustomEase — lets us define our own cubic-bezier curve. */
gsap.registerPlugin(SplitText, CustomEase)

/* Create a reusable custom easing called "jump".
   The four numbers are a cubic-bezier control curve —
   sharp start, long hold, sharp finish — perfect for the
```

### navigation-menus/2 — Component Demo
- **Folder:** `files` · **LOC:** 450 · **Visual:** `assets/visuals/navigation-menus/2.jpg`
- **Stack:** GSAP, Flip
- **Techniques:** Perspective 3D (CSS), Timeline sequencing, Stagger, Easing curves, Custom cursor
- **Entry files:** `style.css` (213L), `script.js` (145L), `index.html` (92L)
- **Timing:** durations ['0.5', '0.75', '0.65']; eases ['power3.inOut', 'back.out(1.2)', 'power2.out', 'cubic-bezier(0.76, 0, 0.24, 1)']
- **Events:** click
- **Selectors:** `menuPanel`, `btnSlider`, `nav`, `.nav__link`, `.nav__footer-link`, `menuBtn`
- **Core snippet** (`script.js` L21):
```js
   Built ONCE and kept paused. `defaults` applies to every
   tween inside unless overridden — here we set the easing
   curve that matches the original design.
   ─────────────────────────────────────────────────────── */
const tl = gsap.timeline({
	paused: true,
	defaults: {
		ease: 'power3.inOut',
	},
})

/* 👉 PANEL EXPAND
   Grows the pill container into a full menu panel.
   Negative top/right values push it slightly outside the
```

### navigation-menus/3 — Curved Menu
- **Folder:** `files` · **LOC:** 420 · **Visual:** `assets/visuals/navigation-menus/3.jpg`
- **Stack:** GSAP, ScrollTrigger
- **Techniques:** Scroll-driven, Timeline sequencing, Stagger, Easing curves, Custom cursor
- **Entry files:** `script.js` (134L), `style.css` (196L), `index.html` (90L)
- **Timing:** durations ['0.3', '0.8', '1']; eases ['power2.out', 'cubic-bezier(0.76, 0, 0.24, 1)']
- **Events:** click, resize, mouseenter, mouseleave
- **Selectors:** `js-menu-btn`, `js-burger`, `js-menu`, `js-nav`, `js-curve-path`, `.menu__link`
- **Core snippet** (`script.js` L96):
```js
      // Otherwise play backwards = close
      burger.classList.remove('header__burger--active');
      gsap.to('.menu__indicator', { scale: 0, duration: 0.3 }); // hide all dots
      tl.reverse();
   }
});

/* ── Indicator (the small white dot) ────────────────────
   Scales up the dot for the hovered (or current) link
   and scales the others down. */
function setIndicator(href) {
   links.forEach(link => {
      const dot = link.querySelector('.menu__indicator');
      gsap.to(dot, {
```

### navigation-menus/4 — Nav Menu
- **Folder:** `files` · **LOC:** 579 · **Visual:** `assets/visuals/navigation-menus/4.jpg`
- **Stack:** GSAP
- **Techniques:** Text splitting, Timeline sequencing, Stagger, Easing curves, Custom cursor
- **Entry files:** `style.css` (312L), `script.js` (151L), `index.html` (116L)
- **Timing:** durations ['0.35', '1', '0.3']; eases ['cubic-bezier(0.76, 0, 0.24, 1)']
- **Events:** click, mouseover, mouseleave
- **Selectors:** `js-toggle`, `js-burger`, `js-label-menu`, `js-label-close`, `js-shop`, `js-nav`
- **Core snippet** (`script.js` L46):
```js
   Footer items start below their line too.
   Close label is already opacity 0 via CSS. */
gsap.set(allChars,    { y: '100%', opacity: 0 })
gsap.set(footerItems, { y: '100%', opacity: 0 })

/* ── 3. Main timeline — paused until user clicks ────────
   The standard ease used throughout matches the original
   cubic-bezier(0.76, 0, 0.24, 1). */
const ease = 'power3.inOut'

const tl = gsap.timeline({ paused: true })

tl
   /* Drop-down panel expands.
```

### navigation-menus/5 — Sliding Stairs Menu
- **Folder:** `files` · **LOC:** 640 · **Visual:** `assets/visuals/navigation-menus/5.jpg`
- **Stack:** GSAP
- **Techniques:** Perspective 3D (CSS), Marquee/infinite, Timeline sequencing, Stagger, Easing curves, Custom cursor
- **Entry files:** `style.css` (314L), `index.html` (159L), `script.js` (167L)
- **Timing:** durations ['0.5', '0.3']; eases ['cubic-bezier(0.33, 1, 0.68, 1)']
- **Events:** click, mouseenter, mouseleave
- **CSS keyframes:** marquee
- **Selectors:** `js-burger`, `js-close`, `js-stairs`, `.stairs__bar`, `js-stairs-bg`, `js-menu`
- **Core snippet** (`script.js` L141):
```js
      if (enteredFromAbove) {
         gsap.set(outer, { top: '-100%' })
         gsap.set(inner, { top:  '100%' })
      } else {
         gsap.set(outer, { top:  '100%' })
         gsap.set(inner, { top: '-100%' })
      }

      /* Slide both layers into place — they meet in the middle */
      gsap.to(outer, { top: '0%', duration: 0.3, overwrite: true })
      gsap.to(inner, { top: '0%', duration: 0.3, overwrite: true })
   })

   item.addEventListener('mouseleave', (e) => {
```

### navigation-menus/6 — Component Demo
- **Folder:** `files` · **LOC:** 491 · **Visual:** `assets/visuals/navigation-menus/6.jpg`
- **Stack:** GSAP, ScrollTrigger
- **Techniques:** Scroll-driven, clip-path, Stagger, Easing curves, Custom cursor
- **Entry files:** `style.css` (239L), `script.js` (172L), `index.html` (80L)
- **Timing:** durations ['1.25', '0.5', '1', '0.75']; eases ['power4.inOut', 'power2.out', 'power3.out', 'cubic-bezier(0.6, 0, 0.4, 1)']
- **Events:** DOMContentLoaded, click, mouseover
- **Selectors:** `img`, `.container`, `.menu-toggle`, `.menu-overlay`, `.menu-content`, `.menu-preview-img`
- **Core snippet** (`script.js` L126):
```js
		})

		gsap.to(menuOverlay, {
			clipPath: 'polygon(0% 0%, 100% 0%, 100% 0%, 0% 0%)',
			duration: 1.25,
			ease: 'power4.inOut',
			onComplete: () => {
				isOpen = false
				isAnimating = false
				gsap.set(['.link a', '.social a'], { y: '120%' })
				resetPreviewImage()
			},
		})
	}
```

### navigation-menus/7 — Purity of Noise
- **Folder:** `files` · **LOC:** 576 · **Visual:** `assets/visuals/navigation-menus/7.jpg`
- **Stack:** GSAP
- **Techniques:** Marquee/infinite, Timeline sequencing, Stagger, Easing curves, Custom cursor
- **Entry files:** `style.css` (380L), `index.html` (109L), `script.js` (87L)
- **Timing:** durations ['1.2', '0.9']; eases ['power3.inOut', 'power3.out', 'cubic-bezier(0.76, 0, 0.24, 1)']
- **Events:** DOMContentLoaded, click, keydown
- **CSS keyframes:** blobMorph
- **Selectors:** `js-toggle`, `js-menu`, `.overlay`, `.menu-link`
- **Core snippet** (`script.js` L21):
```js
document.addEventListener('DOMContentLoaded', () => {

   /* ── DOM refs ── */
   const toggle    = document.getElementById('js-toggle')
   const menu      = document.getElementById('js-menu')
   const overlay   = document.querySelector('.overlay')
   const menuLinks = document.querySelectorAll('.menu-link')

   /* ── Initial states ── */
   gsap.set(menu, { visibility: 'hidden' })
   gsap.set(menuLinks, { top: '100%' })

   /* ── Main timeline ── */
   const tl = gsap.timeline({ paused: true })
```

### navigation-menus/8 — Pocket. — Collection
- **Folder:** `files` · **LOC:** 613 · **Visual:** `assets/visuals/navigation-menus/8.jpg`
- **Stack:** GSAP
- **Techniques:** Mouse tracking, clip-path, Blend modes, Timeline sequencing, Stagger, Easing curves, Custom cursor
- **Entry files:** `style.css` (314L), `script.js` (166L), `index.html` (133L)
- **Timing:** durations ['0.5', '1.0', '0.7', '0.6', '0.3']; eases ['power2.out', 'power3.out', 'power3', 'power4.inOut', 'cubic-bezier(0.76, 0, 0.24, 1)']
- **Events:** click, DOMContentLoaded, keydown, mouseenter, mouseleave
- **Selectors:** `js-toggle`, `js-close`, `js-menu`, `.menu__top`, `.menu__foot`, `.row`
- **Core snippet** (`script.js` L41):
```js
   /* ──────────────────────────────────────────────
      MAIN OPEN/CLOSE TIMELINE
      ────────────────────────────────────────────── */
   const tl = gsap.timeline({
      paused: true,
      defaults: { ease: 'power4.inOut' },
   })

   tl
      .fromTo(menu,
         { clipPath: 'inset(0 0 100% 0)' },
         { clipPath: 'inset(0 0 0% 0)', duration: 1.0 },
         0,
      )
```

### navigation-menus/9 — Jelly — Bouncy Studio
- **Folder:** `files` · **LOC:** 697 · **Visual:** `assets/visuals/navigation-menus/9.jpg`
- **Stack:** GSAP
- **Techniques:** Touch/drag, SVG filter, Marquee/infinite, Timeline sequencing, Stagger, Easing curves, Custom cursor
- **Entry files:** `style.css` (425L), `script.js` (157L), `index.html` (115L)
- **Timing:** durations ['0.8', '1.2', '1.3', '0.9', '0.6']; eases ['elastic.out(1, 0.55)', 'elastic.out(1, 0.4)', 'elastic.out(1, 0.3)', 'back.out(2.5)', 'cubic-bezier(0.34, 1.56, 0.64, 1)']
- **Events:** DOMContentLoaded, click, keydown, mouseenter
- **CSS keyframes:** wobble-scale, drift-1, drift-2, drift-3, wobble
- **Selectors:** `js-toggle`, `js-toggle-text`, `js-blob`, `js-menu`, `js-panel`, `[data-item]`
- **Core snippet** (`script.js` L66):
```js

   /* Initial state: panel above + squished, items above + invisible */
   gsap.set(panel, { yPercent: -110, scaleY: 0.92, scaleX: 0.96 })
   gsap.set(navItems, { y: -40, opacity: 0, scale: 0.85 })

   const tl = gsap.timeline({ paused: true })

   tl
      /* Panel drops with elastic overshoot.
         elastic.out(amplitude, period) — higher amplitude = more wobble. */
      .to(panel, {
         yPercent: 0,
         duration: 1.3,
         ease: 'elastic.out(1, 0.55)',
```

### navigation-menus/10 — Orbit — Studio
- **Folder:** `files` · **LOC:** 583 · **Visual:** `assets/visuals/navigation-menus/10.jpg`
- **Stack:** GSAP
- **Techniques:** clip-path, Timeline sequencing, Stagger, Easing curves, Custom cursor
- **Entry files:** `style.css` (334L), `script.js` (135L), `index.html` (114L)
- **Timing:** durations ['0.5', '1.0', '0.6']; eases ['power3.inOut', 'power3.out', 'cubic-bezier(0.76, 0, 0.24, 1)']
- **Events:** DOMContentLoaded, resize, click, keydown
- **Selectors:** `js-toggle`, `js-menu`, `js-content`, `js-clip-circle`, `.nav__link`
- **Core snippet** (`index.html` L46):
```html
        reveal effect. Content inside is clipped by that circle. -->
   <div class="menu" id="js-menu" aria-hidden="true">

      <!-- SVG defining the expanding circle mask -->
      <svg class="menu__svg" aria-hidden="true">
         <defs>
            <clipPath id="orbitClip" clipPathUnits="userSpaceOnUse">
               <circle id="js-clip-circle" cx="50" cy="50" r="0" />
            </clipPath>
         </defs>
         <!-- The dark background rectangle is clipped by our circle.
              As the circle grows, more of this fill shows through. -->
         <rect class="menu__fill" width="100%" height="100%"
               clip-path="url(#orbitClip)" />
```

### navigation-menus/11 — Prism — Colourful Practice
- **Folder:** `files` · **LOC:** 490 · **Visual:** `assets/visuals/navigation-menus/11.jpg`
- **Stack:** GSAP
- **Techniques:** Blend modes, Marquee/infinite, Timeline sequencing, Stagger, Easing curves, Custom cursor
- **Entry files:** `style.css` (297L), `script.js` (110L), `index.html` (83L)
- **Timing:** durations ['1.0', '0.8', '0.4']; eases ['power3.inOut', 'power4.out', 'power3.out', 'power2.out', 'cubic-bezier(0.76, 0, 0.24, 1)', 'cubic-bezier(0.22, 1, 0.36, 1)']
- **Events:** DOMContentLoaded, click, keydown
- **CSS keyframes:** blink, letterPulse
- **Selectors:** `js-toggle`, `js-menu`, `.panels__col`, `.nav__link`, `.menu__foot`
- **Core snippet** (`script.js` L41):
```js
         span.textContent = ch === ' ' ? '\u00A0' : ch
         link.appendChild(span)
         allChars.push(span)
      })
   })

   /* Hidden initial state: each letter 100% below + invisible */
   gsap.set(allChars, { yPercent: 100, opacity: 0 })
   gsap.set(foot,     { opacity: 0, y: 16 })

   /* ──────────────────────────────────────────────
      MAIN TIMELINE
      ────────────────────────────────────────────── */
   const tl = gsap.timeline({
```

### navigation-menus/12 — xhatch — Motion Design Studio
- **Folder:** `files` · **LOC:** 746 · **Visual:** `assets/visuals/navigation-menus/12.jpg`
- **Stack:** GSAP
- **Techniques:** Marquee/infinite, Timeline sequencing, Easing curves, Custom cursor
- **Entry files:** `style.css` (412L), `script.js` (195L), `index.html` (139L)
- **Timing:** durations ['0.9', '0.8', '0.35', '8', '12']; eases ['power2.out', 'none', 'power4.out', 'back.out(2)', 'cubic-bezier(0.76, 0, 0.24, 1)']
- **Events:** DOMContentLoaded, mouseenter, mouseleave, click, keydown
- **Selectors:** `js-toggle`, `js-menu`, `js-core`, `js-core-mark`, `js-brand-mark`, `[data-label]`
- **Core snippet** (`script.js` L131):
```js

   /* ──────────────────────────────────────────────
      OPEN / CLOSE TIMELINE
      ────────────────────────────────────────────── */
   gsap.set(lanes.row1, { xPercent:  100, opacity: 0 })   // slides in from right
   gsap.set(lanes.row2, { xPercent: -100, opacity: 0 })   // from left
   gsap.set(lanes.col1, { yPercent:  100, opacity: 0 })   // from bottom
   gsap.set(lanes.col2, { yPercent: -100, opacity: 0 })   // from top
   gsap.set(core,       { scale: 0, opacity: 0 })
   gsap.set(labels[1],  { yPercent: 100, opacity: 0 })

   const tl = gsap.timeline({
      paused: true,
      defaults: { ease: 'power4.out' },
```

### navigation-menus/13 — Component Demo
- **Folder:** `files` · **LOC:** 254 · **Visual:** `assets/visuals/navigation-menus/13.jpg`
- **Stack:** GSAP
- **Techniques:** clip-path, Blend modes, Timeline sequencing, Stagger, Easing curves
- **Entry files:** `style.css` (167L), `index.html` (54L), `script.js` (33L)
- **Timing:** durations ['2', '3']; eases ['power4.inOut']
- **Events:** DOMContentLoaded, click
- **Selectors:** `.toggle`
- **Core snippet** (`script.js` L1):
```js
document.addEventListener('DOMContentLoaded', function () {
	const toggleButton = document.querySelector('.toggle')
	let isOpen = false

	const timeline = gsap.timeline({ paused: true })

	timeline.to('.website-content', {
		duration: 2,
		ease: 'power4.inOut',
		clipPath: 'polygon(50% 50%, 50% 50%, 50% 50%, 50% 50%)',
		scale: 0.5,
	})

	timeline.to(
```

### navigation-menus/14 — Studio
- **Folder:** `files` · **LOC:** 278 · **Visual:** `assets/visuals/navigation-menus/14.jpg`
- **Stack:** GSAP
- **Techniques:** Stagger, Easing curves, Custom cursor
- **Entry files:** `script.js` (104L), `style.css` (128L), `index.html` (46L)
- **Timing:** durations ['0.05']; eases ['power2.inOut']
- **Events:** DOMContentLoaded, resize, click, keydown
- **Selectors:** `js-toggle`, `js-menu`, `js-grid`
- **Core snippet** (`script.js` L51):
```js
      gsap.to(blocks, {
         opacity: 1,
         duration: 0.05,
         ease: 'power2.inOut',
         stagger: { amount: 0.6, from: 'random' },
         onComplete: cb,
      })
   }

   function uncover(cb) {
      gsap.to(blocks, {
         opacity: 0,
         duration: 0.05,
         ease: 'power2.inOut',
```

### navigation-menus/15 — Akaru Menu Rebuild
- **Folder:** `files` · **LOC:** 598 · **Visual:** `assets/visuals/navigation-menus/15.jpg`
- **Stack:** GSAP, CustomEase
- **Techniques:** clip-path, Perspective 3D (CSS), Text splitting, Stagger, Easing curves, Video texture, Custom cursor
- **Entry files:** `index.html` (202L), `styles.css` (273L), `script.js` (123L)
- **Timing:** durations ['1.5', '1']; eases ['hop', 'power3.out', 'power4.out', 'cubic-bezier(0.075, 0.82, 0.165, 1)']
- **Events:** DOMContentLoaded, click
- **Selectors:** `.menu-toggle`, `.menu`, `.link`, `.socials p`
- **Core snippet** (`index.html` L176):
```html
              duration: 1.5,
              onComplete: () => {
                menu.style.pointerEvents = "none";
                gsap.set(menu, {
                  clipPath: "polygon(0% 100%, 100% 100%, 100% 100%, 0% 100%)",
                });

                gsap.set(links, { y: 30, opacity: 0 });
                gsap.set(socialLinks, { y: 30, opacity: 0 });
                gsap.set(".video-wrapper", {
                  clipPath: "polygon(0% 100%, 100% 100%, 100% 100%, 0% 100%)",
                });
                gsap.set(".header h1 span", {
                  y: 500,
```

### navigation-menus/16 — Noir Mode Menu
- **Folder:** `files` · **LOC:** 614 · **Visual:** `assets/visuals/navigation-menus/16.jpg`
- **Stack:** GSAP
- **Techniques:** Backdrop filter, Timeline sequencing, Stagger, Easing curves, Custom cursor
- **Entry files:** `styles.css` (431L), `script.js` (99L), `index.html` (84L)
- **Timing:** durations ['0.22', '0.8', '0.7', '0.48', '0.4']; eases ['power2.out', 'power4.inOut', 'linear', 'power3.inOut', 'power4.out']
- **Events:** DOMContentLoaded, click
- **Selectors:** `.menu`, `.menu-toggle`, `.menu-toggle-text`, `.menu-backdrop`, `.menu-frame`, `.menu-strip`
- **Core snippet** (`script.js` L16):
```js
  let busy = false;

  gsap.set(menu, { autoAlpha: 1, pointerEvents: 'none' });
  gsap.set(backdrop, { autoAlpha: 0 });
  gsap.set(frame, { autoAlpha: 0, scale: 0.96 });
  gsap.set(hero, { scale: 1, filter: 'blur(0px)' });
  gsap.set(strips, {
    scaleY: 0,
    transformOrigin: (i) => (i % 2 === 0 ? 'top center' : 'bottom center')
  });
  gsap.set(navLinks, { yPercent: 115, rotation: 4, autoAlpha: 0 });
  gsap.set([meta, footer], { y: 18, autoAlpha: 0 });

  const tl = gsap.timeline({
```

### navigation-menus/17 — Component Demo
- **Folder:** `files` · **LOC:** 514 · **Visual:** `assets/visuals/navigation-menus/17.jpg`
- **Stack:** GSAP
- **Techniques:** Mouse tracking, clip-path, Stagger, Easing curves, Custom cursor
- **Entry files:** `index.html` (139L), `style.css` (220L), `script.js` (155L)
- **Timing:** durations ['1.25', '2', '1', '0.75']; eases ['power3.out']
- **Events:** DOMContentLoaded, click, mousemove, resize
- **Selectors:** `.menu-img`, `.menu-img img`, `.menu-open`, `.menu-close`
- **Core snippet** (`script.js` L126):
```js
		gsap.to('.hero', {
			top: '0%',
			opacity: 1,
			duration: 1.25,
			ease: defaultEase,
			onComplete: () => {
				gsap.set('.menu', {
					clipPath: 'polygon(0% 100%, 100% 100%, 100% 100%, 0% 100%)',
				})
				gsap.set('.menu-logo img', { y: 50 })
				gsap.set('.menu-link p', { y: 40 })
				gsap.set('.menu-sub-item p', { y: 12 })
				gsap.set('.menu-items', { opacity: 1, top: '0px' })
				gsap.set(['#img-2, #img-3, #img-4'], { top: '150%' })
```

### navigation-menus/18 — Overlay Menu
- **Folder:** `files` · **LOC:** 333 · **Visual:** `none`
- **Stack:** GSAP, SplitText
- **Techniques:** clip-path, Text splitting, Timeline sequencing, Stagger, Easing curves, Custom cursor
- **Entry files:** `styles.css` (184L), `index.html` (67L), `script.js` (82L)
- **Timing:** durations ['0.75']; eases ['power3.inOut', 'power3.out']
- **Events:** click
- **Selectors:** `.nav-toggler`, `.nav-bg`
- **Core snippet** (`script.js` L1):
```js
import gsap from "gsap";
import { SplitText } from "gsap/SplitText";

gsap.registerPlugin(SplitText);

const navToggler = document.querySelector(".nav-toggler");
const navBgs = document.querySelectorAll(".nav-bg");

let isMenuOpen = false;
let isAnimating = false;

const tl = gsap.timeline({
  paused: true,
  onComplete: () => {
```

### navigation-menus/19 — Component Demo
- **Folder:** `files` · **LOC:** 488 · **Visual:** `assets/visuals/navigation-menus/19.jpg`
- **Stack:** GSAP, SplitText, CustomEase, Lenis
- **Techniques:** clip-path, Text splitting, Timeline sequencing, Stagger, Easing curves, Custom cursor
- **Entry files:** `style.css` (268L), `script.js` (137L), `index.html` (83L)
- **Timing:** durations ['1', '0.75', '2']; eases ['hop', 'power2.out', 'cubic-bezier(0.87, 0, 0.13, 1)']
- **Events:** DOMContentLoaded, click
- **Selectors:** `.menu-col`, `a, p`, `.container`, `.menu-toggle-btn`, `.menu-overlay`, `.menu-overlay-content`
- **Core snippet** (`script.js` L116):
```js
				)
				.to(menuToggleLabel, { y: '0%', duration: 1, ease: 'hop' }, '<')
				.to(copyContainers, { opacity: 0.25, duration: 1, ease: 'hop' }, '<')

			tl.call(() => {
				// reset lines
				splitTextByContainer.forEach(containerSplits => {
					const lines = containerSplits.flatMap(s => s.lines)
					gsap.set(lines, { y: '-110%' })
				})

				gsap.set(copyContainers, { opacity: 1 })
				gsap.set(menuMediaWrapper, { opacity: 0 })

```

### navigation-menus/20 — Agency – HTML CSS JS GSAP
- **Folder:** `files` · **LOC:** 1078 · **Visual:** `assets/visuals/navigation-menus/20.jpg`
- **Stack:** GSAP
- **Techniques:** Blend modes, Timeline sequencing, Stagger, Easing curves, Page transitions (SPA), Custom cursor
- **Entry files:** `style.css` (644L), `index.html` (181L), `script.js` (253L)
- **Timing:** durations ['1.6', '0', '0.6', '0.4', '1.8']; eases ['expo.inOut', 'power4.out', 'cubic-bezier(0.6, -0.05, 0.1, 0.99)']
- **Events:** click, popstate, resize
- **Selectors:** `page-root`, `nav`, `.App`, `.hamburger-menu`, `.hamburger-menu-close`, `circle`
- **Core snippet** (`script.js` L196):
```js
    gsap.set(nav, { display: 'none' })
  })
}

function closeMenuInstant() {
  menuOpened = false
  menuTl.pause(0)
  gsap.set(app, { y: 0 })
  gsap.set('.hamburger-menu span', { scaleX: 1, transformOrigin: '50% 0%' })
  gsap.set('.hamburger-menu-close', { display: 'none' })
  gsap.set('body', { overflow: 'auto' })
  gsap.set(nav, { display: 'none' })
  initMenuIcon()
}
```

### navigation-menus/21 — Component Demo
- **Folder:** `files` · **LOC:** 690 · **Visual:** `assets/visuals/navigation-menus/21.jpg`
- **Stack:** GSAP, ScrollTrigger
- **Techniques:** rAF loop, Mouse tracking, Scroll-driven, clip-path, Backdrop filter, Easing curves, Custom cursor
- **Entry files:** `script.js` (329L), `style.css` (293L), `index.html` (68L)
- **Timing:** durations ['0.3', '0.075', '0.05', '0.4']; eases ['power2.inOut', 'power2.out', 'back.out(1.7)', 'back.in(1.7)']
- **Events:** click, DOMContentLoaded, mouseenter, mousedown, mousemove, mouseup
- **CSS keyframes:** flickerHover, contentFlickerHover
- **Selectors:** `.joystick`, `.segment-content`, `.menu-overlay-nav`, `.menu-overlay-footer`, `.menu-segment`, `.circular-menu`
- **Core snippet** (`script.js` L166):
```js
		;[...Array(menuSegments.length).keys()]
			.sort(() => Math.random() - 0.5)
			.forEach((originalIndex, shuffledPosition) => {
				const segment = menuSegments[originalIndex]
				gsap.set(segment, { opacity: 0 })
				gsap.to(segment, {
					opacity: 1,
					duration: 0.075,
					delay: shuffledPosition * 0.075,
					repeat: 3,
					yoyo: true,
					ease: 'power2.inOut',
					onComplete: () => {
						gsap.set(segment, { opacity: 1 })
```
