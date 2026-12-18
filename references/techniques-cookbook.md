# Techniques Cookbook (distilled from the pack)

Prevalence in the 285 demos: GSAP 205 · ScrollTrigger 80 · Lenis 67 · Three.js 59 · imagesLoaded 49 · SplitText 36 · React 29 · Next.js 26 · Flip 20 · CustomEase 19 · R3F 11 · Matter.js 6. Most are **vanilla HTML/CSS/JS + GSAP**; heavy ones use **Vite**. Full lists: `catalog.md`.

## 0. Base setup (used by most scroll/text/hero demos)
```html
<script src="https://cdn.jsdelivr.net/npm/gsap@3.13/dist/gsap.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.13/dist/ScrollTrigger.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.13/dist/SplitText.min.js"></script> <!-- free since GSAP 3.13 -->
<script src="https://unpkg.com/lenis@1.3/dist/lenis.min.js"></script>
```
```js
gsap.registerPlugin(ScrollTrigger, SplitText);
const lenis = new Lenis({ lerp: 0.1 });           // pack uses lerp 0.1–0.2
lenis.on('scroll', ScrollTrigger.update);
gsap.ticker.add(t => lenis.raf(t * 1000));       // single rAF loop
gsap.ticker.lagSmoothing(0);
```
Always: `prefers-reduced-motion` fallback, `will-change`/`transform` only (never animate top/left/width), kill/revert on resize (`ScrollTrigger.refresh()`, `SplitText.revert()`), `imagesLoaded` before measuring.

## 1. Scroll
| Pattern | Recipe | Examples |
|---|---|---|
| Scrubbed timeline | `gsap.timeline({scrollTrigger:{trigger,start:'top top',end:'+=300%',scrub:true,pin:true}})` | scroll-animation/* |
| Horizontal scroll | pin wrapper, `x: () => -(el.scrollWidth - innerWidth)`, `end: () => '+='+el.scrollWidth`, `invalidateOnRefresh:true` | search `horizontal` |
| Parallax | `gsap.to(img,{yPercent:-20,ease:'none',scrollTrigger:{trigger,scrub:true}})`, image taller than mask (scale 1.2) | most |
| Text scrub reveal | SplitText words/chars, opacity .2→1 stagger, `scrub:true` | text-animations/1,5,6 |
| Sticky card stacks | `position:sticky; top:…` + scale/opacity on previous card | search `sticky` |
| Scroll → WebGL | read `lenis.scroll`/`ScrollTrigger` progress into shader uniform `uScroll`/`uVelocity` | scroll-animation/1,3 |
| Velocity skew | `lenis.on('scroll',({velocity})=>gsap.to(el,{skewY:velocity*.3}))` | |
| CSS-native | `animation-timeline: view()/scroll()` (Chromium) as progressive enhancement | |
| `clamp()` start/end | `start:'clamp(top bottom)'` prevents above-the-fold triggers firing wrong | text-animations/1 |

## 2. Text
- **Split** (SplitText `type:'lines,words,chars'`, `mask:'lines'`, `autoSplit:true`, `onSplit`) → animate `yPercent:100→0`, `rotateX`, `opacity`, stagger 0.02–0.05, ease `expo.out`/`power4.out`, duration 0.8–1.2.
- **Line mask reveal**: wrap lines in `overflow:hidden`, move inner `yPercent:110→0`.
- **Scramble / counter / marquee**: marquee = duplicated track + `xPercent:-100` repeat -1 ease none; speed tied to scroll velocity.
- **3D text circle / WebGL text**: MSDF fonts (`troika`/`msdf`) + vertex shader bending (see text-animations/2).
- **Pointer-proximity** (text-animations/4): per-char distance to cursor → `fontVariationSettings`/opacity, rAF-smoothed.

## 3. Hero / intro / loaders
Timeline: loader counter → clip-path or yPercent curtain → hero image `scale 1.3→1` → title SplitText stagger → nav fade. Use `CustomEase.create('hop','0.9,0,0.1,1')` (power-in-out feel, very common in this pack). Lock scroll during intro (`lenis.stop()`), resume at the end.

## 4. Hover & mouse
- **Smooth follow**: `const lerp=(a,b,n)=>a+(b-a)*n; pos.x=lerp(pos.x,mouse.x,0.1)` inside rAF; or `gsap.quickTo(el,'x',{duration:.4,ease:'power3'})`.
- **Custom cursor**: fixed `pointer-events:none` div, `mix-blend-mode:difference`, scale on `[data-cursor]` hover.
- **Image trail**: pool of N `<img>`, on distance>threshold activate next, animate scale/opacity/clip-path, recycle.
- **Magnetic button**: on `mousemove` translate by `(mouse-center)*0.3`, `elastic.out(1,.4)` on leave.
- **Tilt/parallax cards**: `rotateX/rotateY` from normalized pointer, `perspective:1000px`, `transform-style:preserve-3d`.
- **Reveal on hover**: `clip-path: inset(0 0 100% 0)→inset(0)`; circles: `circle(0% at x y)→circle(150% at x y)` with x,y from pointer.
- **Image distortion**: Three.js plane + ShaderMaterial, uniforms `uTexture,uMouse,uHover,uTime`, displace UVs with noise/`distance(uv,uMouse)`.

## 5. WebGL / Three.js
Skeleton: `WebGLRenderer({antialias,alpha})`, `setPixelRatio(Math.min(dpr,2))`, orthographic camera + full-screen plane for image effects, DOM↔WebGL sync by reading `getBoundingClientRect()` of placeholder `<img>` and mapping to world units (`scale.set(rect.width,rect.height,1)`, `position.x = rect.left - W/2 + rect.width/2`). Common shader building blocks in this pack: simplex/perlin noise, UV displacement from a texture/flowmap, RGB split (`texture(uv+off)` per channel), ripple `sin(dist*freq - uTime)`, mouse flowmap/FBO ping-pong, instanced/point particles with GPGPU, `postprocessing` bloom/glitch. Always dispose geometries/materials/textures, pause rAF when tab hidden, cap DPR.

## 6. Sliders / galleries
Patterns: Draggable/inertia carousel (`gsap.Draggable`/pointer events + lerp), clip-path slide masks, WebGL slideshow with transition shader (`mix(texA,texB,progress)` + displacement), infinite loop by modular index/`gsap.utils.wrap`, coverflow with 3D transforms, vertical wheel-snap. Search `sliders/`.

## 7. Page transitions
- SPA router with `pushState` + `isTransitioning` lock + namespace modules (page-transitions/1); Barba/Swup/Taxi variants; **View Transitions API** (`document.startViewTransition`) variants.
- Typical choreography: overlay/clip-path wipe in (0.8s `hop`) → swap DOM + reinit page scripts + scroll to 0 → wipe out; leaving content parallax `yPercent:-20`.
- Cleanups: kill ScrollTriggers, remove listeners, `lenis.destroy()` per page.

## 8. Navigation menus
Full-screen overlay with `clip-path` or `scaleY` open, link SplitText stagger, hamburger→X morph via two lines rotate, hover dimming siblings (`:has()`/opacity), image preview following cursor, `inert`/focus-trap/aria-expanded for a11y.

## 9. SVG
`stroke-dashoffset` draw (DrawSVG), MorphSVG path morph, `feTurbulence+feDisplacementMap` liquid/gooey filters, SVG masks/clipPaths animated via GSAP, motion along path (`MotionPathPlugin`), Rive (`@rive-app/canvas`) runtime animations.

## 10. Grids
GSAP **Flip** for grid↔detail/preview (`Flip.getState → change layout → Flip.from({absolute:true,duration:1,ease:'expo.inOut'})`), staggered entrance (`stagger:{amount:.8,from:'center',grid:'auto'}`), pannable infinite/draggable grids, distance-based cell scale/stagger from click origin.

## 11. Physics
Matter.js (world, bodies from DOM rects, mouse constraint, sync DOM transforms to body positions each tick), Rapier/Cannon for 3D, custom Haxe→WASM fluid sims (physics-effects/9). Keep fixed timestep, sleep inactive bodies.

## 12. Backgrounds
Canvas2D particles/flow fields, fragment-shader gradients/noise (OGL/Three/raw WebGL), CSS mesh gradients + `filter:blur`/grain overlay (SVG noise), video backdrops.

## Performance & quality checklist
transform/opacity only · `will-change` sparingly · DPR cap 2 · one rAF (gsap.ticker) · `passive:true` listeners · IntersectionObserver to pause offscreen canvases · dispose WebGL · responsive via `matchMedia` (`gsap.matchMedia()`) · reduced-motion · keyboard/focus for menus/sliders · test resize/refresh.
