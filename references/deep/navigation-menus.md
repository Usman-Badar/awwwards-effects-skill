# Navigation Menus — deep notes (21 effects)

Written from the real source + visuals. Fields: What you see · Tags · Stack · How it works · Key code · Tunables/gotchas · Best for. Verify exact numbers in the browser.

### navigation-menus/1 — Elmanto Split-Panel Menu
- **What you see:** Two background panels rotate/unroll from edges while menu links slide up line-by-line via text splitting.
- **Tags:** split-text, rotation-reveal, staggered-animation, custom-ease, menu-overlay, css-mask, slide-up, gsap-timeline
- **Stack:** GSAP, SplitText, CustomEase
- **How it works:** `.menu__bg-box` rotate from ±180° to 0° with `jump` custom ease; SplitText splits links/paragraphs into masked lines (`y: 110%` to `0`); GSAP timeline drives open/reverse; pointer-events toggled via `.active`.
- **Key code** (verbatim, `script.js`):
```js
tl
	/* 1. Unroll the two white background boxes.
	      They start at rotate(180deg) / rotate(-180deg) in CSS
	      and animate to `rotate: 0` — so each half rotates inward
	      from the screen edge toward the center, like closing shutters
	      (opening them in this case, since we play it forward to open). */
	.to(
		'.menu__bg-box--left, .menu__bg-box--right',
		{ rotate: 0, duration: 1, ease: 'jump' },
		0,  // position 0 = start at the beginning of the timeline
	)
```
- **Tunables / gotchas:** Adjust `jump` custom ease control points (`0.85, 0, 0.15, 1`) and line stagger (0.1s); ensure overflow hidden on line masks.
- **Best for:** Luxury editorial portfolios, high-end agency splash screens, immersive brand websites.

### navigation-menus/2 — Pill Expand Menu
- **What you see:** A small "Menu" pill in the corner grows into a rounded 480×650 panel (not full-screen) that blooms slightly past the viewport corner; the button label slides to "Close" and nav links/footer fade in.
- **Tags:** pill-expand, menu-panel-morph, corner-bloom, button-label-slide, paused-timeline-toggle, gsap-timeline, stagger-links
- **Stack:** GSAP (vanilla JS)
- **How it works:**
  - ONE paused `gsap.timeline({paused:true, defaults:{ease:'power3.inOut'}})` built once; click plays or reverses it.
  - Panel tween: `width:480, height:650, top:-25, right:-25, borderRadius:25, duration:0.75` (negative offsets make it bloom from the button).
  - Button inner slider `top:'-100%'` at position `0` (parallel) swaps "Menu" → "Close".
  - Adds `.nav--visible` ~0.2s in so links appear after the panel starts growing.
- **Key code** (verbatim, `script.js`):
```js
const tl = gsap.timeline({
	paused: true,
	defaults: {
		ease: 'power3.inOut',
	},
})
tl.to(menuPanel, {
	width: 480,
	height: 650,
	top: -25,
	right: -25,
	borderRadius: 25,
	duration: 0.75,
})
```
- **Tunables / gotchas:** panel size/offsets/radius, ease; animating width/height triggers layout — fine for one element, avoid for many. Guard against double clicks by checking `tl.reversed()`.
- **Best for:** minimal portfolio/SaaS headers wanting a compact, playful menu.

### navigation-menus/3 — Curved SVG Menu
- **What you see:** A menu panel slides in from the side accompanied by a dynamic SVG path curve effect and dot indicators on hover.
- **Tags:** curved-menu, svg-path-morph, side-panel, hover-indicator, gsap-timeline, interactive-dot, elastic-ease
- **Stack:** GSAP, ScrollTrigger
- **How it works:** SVG path curve distorts during open/close transitions; hover states scale indicator dots via GSAP; navigation items fade and slide into position.
- **Key code:** _no verified excerpt — read the entry files listed by `find_effect.py --show navigation-menus/3`._
- **Tunables / gotchas:** SVG path data control points for curve intensity; ensure resize handlers recalculate path dimensions.
- **Best for:** Creative studio sites, editorial showcases, experimental web galleries.

### navigation-menus/4 — Slide & Stagger Nav
- **What you see:** Menu overlay drops down while character-split headings and footer links stagger upward into view.
- **Tags:** character-split, drop-down-overlay, text-reveal, stagger-chars, slide-in, gsap-timeline, custom-ease
- **Stack:** GSAP
- **How it works:** Characters split into spans (`y: 100%`, opacity 0); dropdown background expands; timeline orchestrates text and footer item reveals.
- **Key code** (verbatim, `script.js`):
```js
const tl = gsap.timeline({ paused: true })

tl
   /* Drop-down panel expands.
      We use height:"auto" — GSAP measures the natural
      height automatically, so the panel grows to fit
      whatever content is inside (responsive-friendly). */
   .to(nav, { height: 'auto', duration: 1, ease }, 0)

   /* Dark overlay slides down to cover the page */
   .to(background, { height: '100vh', duration: 1, ease }, 0)
```
- **Tunables / gotchas:** Character stagger interval (`0.02s`) can feel sluggish if too high; container overflow must be hidden.
- **Best for:** E-commerce flagships, modern brand sites, editorial hubs.

### navigation-menus/5 — Sliding Stairs Menu
- **What you see:** Multi-bar stair transition sweeps across the screen while menu items and marquee background elements reveal.
- **Tags:** sliding-stairs, multi-bar-transition, stagger-bars, menu-reveal, marquee-animation, gsap-timeline, directional-hover
- **Stack:** GSAP
- **How it works:** Multiple `.stairs__bar` elements stagger across screen height; menu container fades and scales in behind the cascading stair bars.
- **Key code** (verbatim, `script.js`):
```js
   tl.fromTo(stairsBars,
      { height: '0%' },
      {
         height: '100%',
         duration: 0.5,
         stagger: { each: 0.05, from: 'end' },
         ease,
      },
      0,
   )
```
- **Tunables / gotchas:** Number of stair bars and stagger amount determine sweep smoothness; ensure z-index layering is correct.
- **Best for:** Creative agency intros, high-impact art direction portfolios, interactive design experiences.

### navigation-menus/6 — Clip-Path Polygon Menu
- **What you see:** Full-screen menu overlay wipes open using a polygon clip-path animation alongside interactive image previews.
- **Tags:** clip-path-reveal, polygon-wipe, image-preview, interactive-hover, gsap-timeline, full-screen-menu, smooth-transition
- **Stack:** GSAP, ScrollTrigger
- **How it works:** CSS `clip-path: polygon(...)` animates from collapsed rect to full screen; link hovers trigger floating preview images with coordinate tracking.
- **Key code** (verbatim, `script.js`):
```js
		gsap.to(container, {
			rotation: 10,
			x: 300,
			y: 450,
			scale: 1.5,
			duration: 1.25,
			ease: 'power4.inOut',
		})
```
- **Tunables / gotchas:** Polygon coordinate syntax errors break transitions; image tracking requires accurate mouse offset clamping.
- **Best for:** Photography portfolios, architecture showcases, high-end digital agency sites.

### navigation-menus/7 — Purity of Noise
- **What you see:** A full-screen dark overlay drops down from the top of the viewport. Its bottom edge features a permanent, smooth SVG wave curve that hangs gracefully over the content, while clean minimalist typography items slide up into view.
- **Tags:** [overlay-reveal, svg-curve, slide-down, clip-path, staggered-links, vertical-translation, minimal-nav]
- **Stack:** GSAP
- **How it works:** 3-6 concrete bullets:
  - The SVG `<path>` has its wave shape baked directly into its geometry, so we never incur the performance overhead of morphing SVG control points.
  - The entire overlay container translates linearly via `y` (`translateY(-100%)` to `0`), providing GPU-accelerated 60fps movement.
  - A paused GSAP timeline coordinates the overlay drop, toggles visibility, and triggers staggered `top` property reveals for the menu items.
  - The toggle click handler checks `!tl.reversed() && tl.progress() > 0` to robustly determine open/close state.
  - Uses `power3.inOut` for the container drop and `power3.out` for the staggered link entry.
  - Function names: `DOMContentLoaded` listener, toggle click handler.
- **Key code:**
```js
const tl = gsap.timeline({ paused: true })

tl
   .to(overlay, {
      y: 0,
      duration: 1.2,
      ease: 'power3.inOut',
   }, 0)
   .set(menu, { visibility: 'visible' }, 0.55)
   .call(() => menu.classList.add('is-open'), null, 0.55)
   .to(menuLinks, {
      top: 0,
      duration: 0.9,
      stagger: 0.07,
      ease: 'power3.out',
   }, 0.6)
```
- **Tunables / gotchas:**
  - Knobs: Overlay duration (`1.2s`), stagger delay (`0.07s`).
  - Gotchas: Ensure the SVG viewBox and preserveAspectRatio are configured so the wave doesn't squash disproportionately on wide screens.
- **Best for:** Editorial portfolios, architectural studios, and high-end design agency navigation.

### navigation-menus/8 — Pocket. — Collection
- **What you see:** A dark full-screen overlay expands via clip-path from the bottom, while minimalist menu items stagger in with horizontal dividing lines, accompanied by a dynamic cursor-following image preview and index counter.
- **Tags:** [clip-path-reveal, image-preview, hover-cursor, horizontal-lines, staggered-fade, counter-badge, full-screen-menu]
- **Stack:** GSAP
- **How it works:** 3-6 concrete bullets:
  - Uses CSS `clip-path: inset(0 0 100% 0)` animating to `inset(0 0 0% 0)` via GSAP `fromTo` for a crisp curtain reveal.
  - All preview thumbnail images are pre-mounted in the DOM; hovering over rows toggles opacity rather than swapping `src`, eliminating network lag and flash.
  - GSAP `quickTo` is utilized for optimized, batched mouse-following thumbnail coordinates.
  - Horizontal separator lines scale in from `scaleX: 0` to `1` with `power3.out`.
  - Row titles fade in and translate upward simultaneously.
  - Durations range from `0.5s` to `1.0s`, using `power4.inOut` and `power3.out` eases.
- **Key code:**
```js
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
   .to([menuTop, menuFoot], {
      opacity: 1,
      y: 0,
      duration: 0.5,
      ease: 'power2.out',
   }, 0.5)
   .to(lines, {
      scaleX: 1,
      duration: 0.7,
      stagger: 0.05,
      ease: 'power3.out',
   }, 0.45)
```
- **Tunables / gotchas:**
  - Knobs: Clip duration (`1.0s`), line stagger (`0.05s`).
  - Gotchas: Pre-loading all thumbnail images is mandatory to prevent empty flicker during rapid hover transitions.
- **Best for:** Photography portfolios, e-commerce collections, and curated editorial archives.

### navigation-menus/9 — Jelly — Bouncy Studio
- **What you see:** A playful, energetic studio menu where panels and header titles bounce with elastic spring physics, featuring squashing and stretching effects reminiscent of cartoon animation.
- **Tags:** [elastic-easing, bouncy-physics, squash-and-stretch, panel-drop, spring-animation, playful-ui, dynamic-hover]
- **Stack:** GSAP
- **How it works:** 3-6 concrete bullets:
  - Leverages GSAP's `elastic.out(amplitude, period)` and `back.out()` curves to create tactile, bouncy feedback.
  - On page load, hero words bounce in with `elastic.out(1, 0.55)` and an accent word pulses continuously on a repeating timeline.
  - The menu panel drops down from above with a squash-and-stretch scale (`scaleY: 0.92`, `scaleX: 0.96` transitioning to full scale).
  - Navigation items drop in with staggered delays and elastic overshoots.
  - Uses `paused: true` on the main menu timeline for smooth forward/reverse control on click.
  - Function names: `DOMContentLoaded`, animation setup and event listeners.
- **Key code:**
```js
const tl = gsap.timeline({ paused: true })

tl
   .to(panel, {
      yPercent: 0,
      duration: 1.3,
      ease: 'elastic.out(1, 0.55)',
   }, 0)
   .to(navItems, {
      y: 0,
      opacity: 1,
      scale: 1,
      duration: 1.0,
      stagger: 0.08,
      ease: 'elastic.out(1, 0.4)',
   }, 0.2)
```
- **Tunables / gotchas:**
  - Knobs: Elastic period/amplitude in `elastic.out(1, 0.55)`, duration (`1.3s`).
  - Gotchas: Overly high elasticity values can cause text elements to jitter during layout recalculations; test across display refresh rates.
- **Best for:** Creative digital agencies, toy brands, and interactive design portfolios.

### navigation-menus/10 — Orbit — Studio
- **What you see:** A dark circular "ink blot" expands outward from the menu toggle button like a growing ripple, revealing the full-screen navigation overlay and its links in perfect sync.
- **Tags:** [ink-blot, circular-reveal, svg-clip-path, math-pythagoras, synchronized-layers, custom-cursor, radial-transition]
- **Stack:** GSAP
- **How it works:** 3-6 concrete bullets:
  - Computes the maximum viewport corner distance from the toggle button center using Pythagorean theorem (`Math.sqrt(dx * dx + dy * dy)`).
  - Uses two synchronized layers: an SVG `<circle>` inside an SVG clip path and a CSS `clip-path: circle()` on the HTML content container.
  - Tweens a plain JS proxy object `{ r }` via GSAP, updating both SVG and CSS properties on every tick via `onUpdate`.
  - Staggered links fade in and translate upward once the ink blot expands.
  - Handles window resize events by recalculating center coordinates and adjusting the radius if the menu is open.
  - Function names: `computeCircle`, `applyCircle`, `DOMContentLoaded`.
- **Key code** (verbatim, `script.js`):
```js
   const tl = gsap.timeline({
      paused: true,
      defaults: { ease: 'power3.inOut' },
      onUpdate: () => applyCircle(cx, cy, clipState.r),
   })

   tl
      /* 1. Grow the circle from 0 → maxR */
      .to(clipState, {
         r: () => maxR,   // function → re-read on reverse (safe)
         duration: 1.0,
      }, 0)
```
- **Tunables / gotchas:**
  - Knobs: Reveal duration (`1.0s`), padding added to max radius (`+20px`).
  - Gotchas: Always recompute `cx`, `cy`, and `maxR` on window resize to prevent clipping glitches when orientation changes.
- **Best for:** Immersive design studios, product launches, and cinematic landing pages.

### navigation-menus/11 — Prism — Colourful Practice
- **What you see:** A multi-column palette of vertical coloured panels drops down from the top like cascading theatre curtains, followed by a cinematic, character-by-character text reveal across all menu links.
- **Tags:** [multi-column-panels, vertical-curtains, character-split, cinematic-reveal, staggered-letters, color-palette, cascading-drop]
- **Stack:** GSAP
- **How it works:** 3-6 concrete bullets:
  - Programmatically splits every character of every navigation link into individual `<span>` elements stored in a flat array.
  - Six vertical colour panels drop down from above with a left-to-right stagger using `power4.out`.
  - All character spans across all links rise together from `yPercent: 100` with a tight global stagger (`each: 0.012`).
  - A paused GSAP timeline controls the entire choreography for forward and reverse playback.
  - Includes a live updating clock in the footer metadata section.
  - Function names: Character splitting loop, `DOMContentLoaded`.
- **Key code:**
```js
const tl = gsap.timeline({
   paused: true,
   defaults: { ease: 'power3.inOut' },
})

tl
   .to(panels, {
      y: 0,
      duration: 1.0,
      stagger: 0.06,
      ease: 'power4.out',
   }, 0)
   .to(allChars, {
      yPercent: 0,
      opacity: 1,
      duration: 0.8,
      stagger: { each: 0.012, from: 'start' },
      ease: 'power3.out',
   }, 0.45)
```
- **Tunables / gotchas:**
  - Knobs: Panel stagger (`0.06s`), character stagger (`0.012s`).
  - Gotchas: Ensure space characters are explicitly preserved as non-breaking spaces (`\u00A0`) during character wrapping to prevent word collapse.
- **Best for:** Art collectives, design consultancies, and vibrant creative portfolios.

### navigation-menus/12 — xhatch — Motion Design Studio
- **What you see:** Infinite crossing horizontal and vertical marquee lanes ticker text continuously across the screen, which smoothly slow down on hover and assemble into a striking motion design menu layout.
- **Tags:** [infinite-marquee, crossing-lanes, seamless-loop, timeScale-tweening, bidirectional-scroll, motion-studio, grid-tickers]
- **Stack:** GSAP
- **How it works:** 3-6 concrete bullets:
  - Each marquee track duplicates its inner content side-by-side and animates `xPercent` or `yPercent` from `0` to `-50%` with `repeat: -1` and `ease: 'none'`, achieving a 100% seamless infinite loop.
  - Hovering or opening does not kill or pause the tweens (which causes visual popping); instead, it gracefully adjusts `tween.timeScale()` from `1` down to `0.08`.
  - Coordinates multi-directional lane entry from screen edges alongside central logo scaling.
  - Toggle button text label smoothly transitions between "Open" and "Close".
  - Uses `gsap.set` initial positions before starting the infinite tweens to eliminate first-frame jumps.
  - Function names: `makeMarquee`, `DOMContentLoaded`.
- **Key code:**
```js
function makeMarquee(track, prop, from, to, duration) {
   gsap.set(track, { [prop]: from })
   const tw = gsap.to(track, {
      [prop]: to,
      duration,
      ease: 'none',
      repeat: -1,
   })
   return tw
}
```
- **Tunables / gotchas:**
  - Knobs: Marquee durations (`30s`), hover timeScale target (`0.08`).
  - Gotchas: Content containers inside marquee tracks must be duplicated exactly twice so that `-50%` translation lands perfectly on the seam.
- **Best for:** Motion design studios, typographic showcases, and experimental web experiences.

### navigation-menus/13 — Component Demo
- **What you see:** Clicking the toggle scales down the background website while applying a centered circular polygon clip-path, as 5 navigation rows stagger in from alternate left/right screen edges.
- **Tags:** clip-path, scale-transition, stagger, gsap-timeline, off-canvas-menu, dark-mode
- **Stack:** GSAP (3.14.1)
- **How it works:**
  - Uses a paused GSAP timeline (`gsap.timeline({ paused: true })`) toggled via state checking `isOpen`.
  - Animates `.website-content` with `scale: 0.5` and `clip-path: polygon(50% 50%, 50% 50%, 50% 50%, 50% 50%)` over `2s` with `power4.inOut`.
  - Animates `.row` elements with `left: '0%'`, duration `3s`, and `stagger: 0.1`, overlapped on the timeline via `-=2.5`.
  - Navigation bar features `mix-blend-mode: difference` for high contrast against background content.
- **Key code:**
```js
	const timeline = gsap.timeline({ paused: true })

	timeline.to('.website-content', {
		duration: 2,
		ease: 'power4.inOut',
		clipPath: 'polygon(50% 50%, 50% 50%, 50% 50%, 50% 50%)',
		scale: 0.5,
	})

	timeline.to(
		'.row',
		{
			duration: 3,
			left: '0%',
			ease: 'power4.inOut',
			stagger: 0.1,
		},
		'-=2.5',
	)
```
- **Tunables / gotchas:** Stagger amount and timeline overlap (`-=2.5`) control the synchronization between content scaling down and menu rows sliding in.
- **Best for:** Cinematic portfolio overlays, immersive brand experiences, and dramatic page transitions.

### navigation-menus/14 — Studio
- **What you see:** Clicking the menu button triggers a randomized grid of square pixel blocks covering the screen, swaps the content state, and dissolves the pixels away to reveal the clean menu.
- **Tags:** pixel-grid, block-reveal, random-stagger, grid-generation, full-screen-overlay, gsap
- **Stack:** GSAP (3.14.1)
- **How it works:**
  - Dynamically calculates columns and rows based on window dimensions (`innerWidth`, `innerHeight`) and a constant `BLOCK_SIZE = 60`.
  - Populates a `.pixel-grid` container with `.pixel-block` divs positioned absolutely.
  - `cover()` and `uncover()` functions use `gsap.to` on the blocks array with `stagger: { amount: 0.6, from: 'random' }`.
  - When covered, `.menu` toggles `.is-open` and button text swaps between 'Menu' and 'Close'.
- **Key code:**
```js
   function cover(cb) {
      gsap.to(blocks, {
         opacity: 1,
         duration: 0.05,
         ease: 'power2.inOut',
         stagger: { amount: 0.6, from: 'random' },
         onComplete: cb,
      })
   }
```
- **Tunables / gotchas:** Block size (`60px`) and stagger amount (`0.6`) dictate the granularity and speed of the pixel wipe effect. Handle window resize to re-render the grid cleanly.
- **Best for:** Creative agency portfolios, experimental web apps, and memorable transitions.

### navigation-menus/15 — Akaru Menu Rebuild
- **What you see:** Clicking the toggle animates a sleek pill button into a circular icon with a cross while revealing a dark two-column menu via a custom-ease clip-path wipe, accompanied by staggered link slides, video fade-in, and 3D rotating header characters.
- **Tags:** custom-ease, clip-path, text-splitting, 3d-rotation, video-mask, gsap
- **Stack:** GSAP (3.12.5), CustomEase
- **How it works:**
  - Registers `CustomEase` with a custom cubic-bezier curve named `"hop"` (`M0,0 C0.354,0 0.464,0.133 0.498,0.502 ...`).
  - Splits `.header h1` characters into individual `<span>` elements for fine-grained 3D transforms (`rotateY`, `y`, `scale`).
  - Animates the menu container using `clip-path: polygon(0% 0%, 100% 0%, 100% 100%, 0% 100%)` with the `"hop"` ease.
  - Staggers `.link` and `.socials p` upwards with `power3.out`.
- **Key code:**
```js
        CustomEase.create(
          "hop",
          "M0,0 C0.354,0 0.464,0.133 0.498,0.502 0.532,0.872 0.651,1 1,1"
        );

        gsap.to(menu, {
          clipPath: "polygon(0% 0%, 100% 0%, 100% 100%, 0% 100%)",
          ease: "hop",
          duration: 1.5,
        });
```
- **Tunables / gotchas:** Custom ease string parameters must be valid SVG path cubic beziers. Ensure proper pointer-events toggle (`pointer-events: all` / `none`) so clicks don't get trapped underneath hidden layers.
- **Best for:** High-end architectural and design studio websites.

### navigation-menus/16 — Noir Mode Menu
- **What you see:** A dark overlay menu opens with vertical scaling strips (`.menu-strip`), blurred background scaling, and staggered navigation links rotating and sliding up.
- **Tags:** vertical-strips, scale-y, dark-mode, blur-backdrop, rotation-slide, menu-animation
- **Stack:** GSAP
- **How it works:**
  - Initializes elements with `gsap.set` (scaling strips with alternating top/bottom transform origins).
  - Plays master timeline with `power4.inOut` easing.
  - Scales strips from `scaleY: 0` to `1`, uncovers backdrop, and reveals links with `yPercent: 115` and slight rotation.
  - Toggles body class and aria-hidden states via timeline callbacks.
- **Key code:**
```js
gsap.set(strips, {
  scaleY: 0,
  transformOrigin: (i) => (i % 2 === 0 ? 'top center' : 'bottom center')
});
```
- **Tunables / gotchas:** Ensure transform origins alternate correctly for symmetrical strip unfolding.
- **Best for:** Minimalist dark-themed portfolios and architectural showcases.

### navigation-menus/17 — Component Demo
- **What you see:** A 3D perspective tilt container follows mouse movement, accompanied by layered parallax preview images scaling and translating smoothly.
- **Tags:** 3d-tilt, mouse-parallax, rotate3d, image-stack, interactive-menu, depth-effect
- **Stack:** GSAP
- **How it works:**
  - Tracks mouse coordinates relative to window center (`cx`, `cy`).
  - Computes `tiltx` and `tilty` values and applies `rotate3d` transform to the container.
  - Loops through stacked images to apply proportional parallax offsets and distinct scale factors.
  - Updates via mousemove event listeners using `gsap.to` with `power3.out`.
- **Key code:**
```js
let tiltx = (dy / cy) * 20
let tilty = (dx / cx) * 20
gsap.to(menuImgContainer, {
	duration: 2,
	transform: `rotate3d(${tiltx}, ${tilty}, 0, 15deg)`,
	ease: 'power3.out',
})
```
- **Tunables / gotchas:** Keep tilt multipliers moderate (e.g. 15-20) to prevent disorienting perspective distortion.
- **Best for:** Interactive landing pages, digital showrooms, and creative portfolios.

### navigation-menus/18 — Staggered Background Wipe & SplitText Overlay
- **What you see:** Clicking the hamburger toggle triggers vertical background wipe panels that scale up, followed by line-split menu links sliding smoothly into view.
- **Tags:** background-wipe, clip-path-reveal, split-text, staggered-animation, overlay-menu, navigation-drawer, gsap
- **Stack:** GSAP, SplitText
- **How it works:**
  - `SplitText.create` splits `.nav-items a` into lines with `linesClass: "line"`.
  - Background panels (`.nav-bg`) scale on Y-axis (`scaleY: 1`, `duration: 0.75`, `stagger: 0.1`, `power3.inOut`).
  - Menu container clip-path polygon expands to reveal items (`duration: 0.75`, `-=0.6` overlap).
  - `animateLinksIn()` loops through text blocks, translating lines from `y: "100%"` to `"0%"` (`stagger: 0.05`, `delay: 0.85`).
- **Key code:**
  ```js
  tl.to(navBgs, {
    scaleY: 1,
    duration: 0.75,
    stagger: 0.1,
    ease: "power3.inOut",
  })
  .to(".nav-items", {
    clipPath: "polygon(0% 0%, 100% 0%, 100% 100%, 0% 100%)",
    duration: 0.75,
    ease: "power3.inOut"
  }, "-=0.6");
  ```
- **Tunables / gotchas:** `scaleY` background stagger timing and SplitText line wrapping on window resize.
- **Best for:** Minimalist studio websites, high-end corporate navigation, editorial web apps.

### navigation-menus/19 — Push-Content & Custom Hop-Ease Overlay
- **What you see:** Clicking the toggle pushes the entire main page content down by 100svh while a full-screen overlay reveals from top to bottom, bringing in staggered line-split menu navigation.
- **Tags:** page-push, custom-ease, clip-path-reveal, split-text, full-screen-overlay, smooth-scroll, navigation-menu, gsap
- **Stack:** GSAP, SplitText, CustomEase
- **How it works:**
  - `CustomEase.create('hop', '.87,0,.13,1')` defines an aggressive spring/hop easing curve.
  - On toggle, main `.container` translates `y: '100svh'`, label slides up (`y: '-110%'`), and `.menu-overlay` expands clip-path (`duration: 1`, `ease: 'hop'`).
  - Text elements inside columns are split into lines (`y: '-110%'` initial state) and staggered in (`duration: 2`, `stagger: -0.075`).
  - Scroll locking toggles `no-scroll` class on document root and body.
- **Key code:**
  ```js
  CustomEase.create('hop', '.87,0,.13,1')
  tl.to(container, { y: '100svh', duration: 1, ease: 'hop' }, '<')
    .to(menuOverlay, { clipPath: 'polygon(0% 0%, 100% 0%, 100% 100%, 0% 100%)', duration: 1, ease: 'hop' }, '<')
  ```
- **Key code** (verbatim, `script.js`):
```js
			const tl = gsap.timeline()

			tl.to(menuToggleLabel, { y: '-110%', duration: 1, ease: 'hop' }, '<')
				.to(container, { y: '100svh', duration: 1, ease: 'hop' }, '<')
				.to(
					menuOverlay,
					{
						clipPath: 'polygon(0% 0%, 100% 0%, 100% 100%, 0% 100%)',
						duration: 1,
						ease: 'hop',
					},
					'<',
				)
```
- **Tunables / gotchas:** CustomEase string tuning for bounce feel; ensuring `svh` units handle mobile browser address bars correctly.
- **Best for:** Award-winning portfolio sites, immersive branding experiences, cinematic transitions.

### navigation-menus/20 — SPA Router & SVG Circle Morph Navigation
- **What you see:** An agency template featuring home intro staggered text animations, dynamic SPA route rendering via history API, and smooth slide-down hamburger menu overlays.
- **Tags:** spa-router, history-api, svg-animation, staggered-text, page-transitions, hamburger-menu, agency-template, gsap
- **Stack:** GSAP
- **How it works:**
  - Custom router maps paths (`/`, `/case-studies`, `/approach`, etc.) to HTML `<template>` elements, swapping `page-root.innerHTML`.
  - `playHomeIntro()` orchestrates text line entry (`y: 100`, `skewY: 7`, `duration: 1.8`) and overlay curtains (`height: 0`, `expo.inOut`).
  - Hamburger toggle triggers menu timeline, scaling app container and displaying navigation links with custom timing.
  - `popstate` event listener enables native browser back/forward history navigation.
- **Key code:**
  ```js
  function renderRoute(pathname) {
    const route = routes[pathname] || routes['/']
    pageRoot.innerHTML = ''
    pageRoot.appendChild(cloneTemplate(route.type === 'home' ? 'home-template' : 'simple-page-template'))
  }
  ```
- **Tunables / gotchas:** Route template caching and ensuring scroll position resets on route changes.
- **Best for:** Multi-page interactive portfolios, agency showcase sites, client-side rendered templates.

### navigation-menus/21 — Component Demo
- **What you see:** A full-screen circular/radial navigation menu overlay triggered from a bottom pill button, featuring SVG pie/donut sectors, a central draggable joystick/dial with icon indicators, and smooth GSAP entrance/hover transitions.
- **Tags:** circular-menu, radial-menu, svg-paths, gsap-animation, interactive-joystick, overlay-navigation, hover-scale
- **Stack:** GSAP (v3.14.1), SVG, CSS3, JavaScript (ES6)
- **How it works:** 
  - Dynamically calculates responsive polar coordinates (`innerRadius`, `outerRadius`, `contentRadius`) to generate SVG arc paths for each menu segment.
  - Controls overlay entrance/exit states using GSAP timelines, scaling up the circular menu container and fading in headers/footers.
  - Implements a central draggable/interactive joystick area supporting radial angle calculations and visual feedback.
  - Attaches mouseenter/mouseleave event listeners with GSAP hovers to elevate individual active segments.
- **Key code:**
```javascript
const pathData = [
	`M ${innerStartX} ${innerStartY}`,
	`L ${outerStartX} ${outerStartY}`,
	`A ${outerRadius} ${outerRadius} 0 ${largeArcFlag} 1 ${outerEndX} ${outerEndY}`,
	`L ${innerEndX} ${innerEndY}`,
	`A ${innerRadius} ${innerRadius} 0 ${largeArcFlag} 0 ${innerStartX} ${innerStartY}`
].join(' ')
```
- **Tunables / gotchas:** Menu size calculation depends on viewport dimensions; SVG path arc flags require precise angle wrapping to prevent rendering artifacts.
- **Best for:** Immersive portfolio sites, experimental landing pages, and interactive creative web experiences.
