---
name: awwwards-effects
description: Library of 285 production-grade Awwwards-style web animation and interaction effects (scroll, text, hero/preloaders, hover, cursor, WebGL/Three.js, 3D, sliders, page transitions, nav menus, grids, SVG, physics, backgrounds) with visual frame sheets, per-effect technical notes and key code excerpts, a search script and a techniques cookbook. Use whenever building or redesigning a website, landing page, portfolio or UI that should feel premium, animated or "Awwwards-level", and whenever asked to build, port, adapt or choose creative web effects: GSAP, ScrollTrigger, Lenis smooth scroll, SplitText, Flip, shaders, preloaders, custom cursors, magnetic buttons, page transitions, parallax, marquees, image trails, horizontal scroll, WebGL image distortion.
---

# Awwwards Effects Skill

A pre-indexed study of 285 award-style web effects (14 categories, 282 visual references), written as notes, recipes and code excerpts — the original demo source code is not redistributed here. Read this file, then pull only what you need — never load whole reference files or the gallery into context at once.

## Workflow (follow in order)
1. **Clarify the effect** (what moves, trigger: scroll/hover/click/load, tech constraints: vanilla vs React/Next, WebGL OK?).
2. **Find candidates** — either
   - `python3 scripts/find_effect.py <plain-language query> [--cat <category-slug>] [--lib GSAP|Three.js|Lenis|…]` — run from this skill's folder (or give the script's full path); e.g. `liquid image distortion on hover`, `horizontal scroll pinned gallery`. It ranks by meaning (synonyms + full-text over code and deep notes), or
   - read `references/catalog.md` (one table row per effect), or
   - jump to the category map below.
3. **Look before reading code** — open `assets/visuals/<id>.jpg` (2×2 sheet, 4 frames in time order) and, for motion detail, `assets/visuals/<id>_detail.jpg` (4×2 sheet, 8 frames) for each candidate; `references/gallery.md` shows all of them per category.
4. **Read notes** — FIRST `references/deep/<category-slug>.md` (`grep -n '### <id> ' references/deep/<category-slug>.md`): what you see, tags, how it works, key code, tunables/gotchas, best-for — written by reading the real source. Then `references/effects/<category-slug>.md` for auto-extracted facts (timings/eases, ScrollTrigger configs, shader uniforms, selectors).
5. **Write the code** — build it from the deep notes, the `Core snippet` and config facts in `references/effects/`, and the recipes in `references/techniques-cookbook.md`. Load libraries from CDN/npm and use the user's own assets. (If a local `assets/source/<id>/` folder exists in your copy, read it too.)
6. **Adapt, don't copy blindly**: take the technique, rewrite with the user's markup/brand, keep the timing/easing values (they are the "feel"), add reduced-motion + cleanup + responsive handling (see checklist in `references/techniques-cookbook.md`).
7. Credit: the original effects are community works (many from Codrops); the notes describe techniques, so write fresh code rather than reproducing any original demo verbatim.

## Building a whole site (not just one effect)
When the task is "make a website/landing page", don't stop at one effect. Plan a motion system, then pick one reference effect per layer:
1. **Base**: Lenis smooth scroll + GSAP/ScrollTrigger on one ticker (cookbook §0).
2. **Preloader / intro**: `hero-animations` (search `preloader counter`, `intro reveal`) — keep it under ~2.5 s and let it hand off into the hero.
3. **Hero**: split-text line reveal + image/clip-path reveal (`hero-animations`, `text-animations`).
4. **Sections**: 2–3 scroll moments max (pinned/scrubbed, horizontal gallery, parallax, sticky stack) from `scroll-animation`; plain reveals elsewhere.
5. **Micro-interactions**: custom cursor or magnetic buttons (`mouse-effect`), link/image hovers (`hover-effects`), menu (`navigation-menus`).
6. **Between pages**: `page-transitions` if multi-page.
Keep one easing family and duration scale across all of them so it feels designed, not assembled. Tell the user which effect IDs you used.

If Python is unavailable, skip the script and use `references/catalog.md` + `grep` instead.

## Category map (slug → count → what it is)
| slug | # | use for |
|---|---|---|
| scroll-animation | 60 | pinned/scrubbed sections, horizontal scroll, parallax, scroll→WebGL, text scroll |
| text-animations | 17 | SplitText reveals, scroll typography, 3D/WebGL text, pointer-reactive text |
| hero-animations | 26 | intros, loaders, hero reveals, hero→content transitions |
| hover-effects | 20 | image/link/card hovers, distortion, reveal |
| mouse-effect | 20 | cursors, trails, magnetic, spotlight, fluid/flowmap |
| webgl-threejs-effects | 19 | shaders, particles, post-processing, image distortion |
| 3d-animation | 22 | R3F/Three scenes, product viewers, CSS 3D |
| sliders | 22 | carousels, WebGL slideshows, draggable/infinite, clip-path sliders |
| page-transitions | 17 | SPA routers, Barba/Swup/Taxi, View Transitions, wipes |
| navigation-menus | 21 | overlay menus, hamburger morphs, hover previews |
| grid-animations | 10 | Flip grids, draggable/infinite grids, grid↔detail |
| svg-animations | 11 | draw/morph, filters, Rive, masks |
| physics-effects | 10 | Matter.js, fluid/WASM, gravity UI |
| background-animations | 10 | particles, shader gradients, canvas fields |

## Files
- `references/catalog.md` — master table of all 285 (id, stack, techniques, LOC).
- `references/index.json` — machine-readable catalog (used by the script).
- `references/deep/*.md` — human-readable deep analysis of every effect (285), with search tags.
- `references/effects/<slug>.md` — per-effect auto-extracted facts + code snippet.
- `references/techniques-cookbook.md` — reusable recipes (Lenis+ScrollTrigger setup, SplitText, lerp cursor, Flip, shaders, transitions, perf checklist).
- `references/gallery.md` — all visual contact sheets inline.
- `assets/visuals/<slug>/<n>.jpg` — visual references.
- `scripts/find_effect.py` — keyword/lib/category search; `--show <id>` prints paths for one effect.

## Rules of thumb
- Prefer the lightest stack that matches the demo: if the source is vanilla+GSAP, deliver vanilla+GSAP.
- Never animate layout properties; use transforms/opacity/clip-path; one rAF (gsap.ticker).
- Deep notes were produced by a lightweight model; treat them as a strong guide but test exact numbers in the browser before relying on them.
- Library note: the pack's `libs` field is regex-detected (may include false positives, e.g. Rive) — confirm against the notes and your own build.
- 3 effects have no visual sheet (`grid-animations/7`, `navigation-menus/18`, `sliders/1`); read their code instead.
- If the user asks for something not in the catalog, combine two recipes (e.g. scroll-animation + text-animations) and say which effect IDs informed it.
