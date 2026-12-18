# Physics Effects — per-effect notes (10 effects)

Auto-extracted facts from the real source (stack, timing, triggers, snippet). Visual: `assets/visuals/<id>.jpg` (2x2 contact sheet of the demo video, time order). Full code: `assets/source/<id>/`.

### physics-effects/1 — sticky-cursor-main
- **Folder:** `sticky-cursor-main` · **LOC:** 283 · **Visual:** `assets/visuals/physics-effects/1.jpg`
- **README:** This is a [Next.js](https://nextjs.org/) project bootstrapped with [`create-next-app`](https://github.com/vercel/next.js/tree/canary/packages/create-next-app). ## Getting Started First, run the development server: ```bash
- **Stack:** Framer Motion/Motion, React, Next.js
- **Techniques:** Mouse tracking, Blend modes, Custom cursor
- **Entry files:** `src/components/stickyCursor/index.jsx` (110L), `README.md` (34L), `src/components/magnetic/index.jsx` (33L), `src/components/header/style.module.scss` (38L), `src/components/header/index.jsx` (17L), `src/app/page.js` (17L)
- **Timing:** durations ['0', '0.1']; eases -
- **Events:** mouseenter, mouseleave, mousemove
- **Core snippet** (`src/components/stickyCursor/index.jsx` L91):
```js
  return (
    <div className={styles.cursorContainer}>
      <motion.div 
        transformTemplate={template}
        style={{
          left: smoothMouse.x, 
          top: smoothMouse.y,
          scaleX: scale.x,
          scaleY: scale.y,
        }} 
        animate={{
          width: cursorSize,
          height: cursorSize
        }}
```

### physics-effects/2 — svg-bezier-curve-master
- **Folder:** `svg-bezier-curve-master` · **LOC:** 531 · **Visual:** `assets/visuals/physics-effects/2.jpg`
- **README:** This is a [Next.js](https://nextjs.org/) project bootstrapped with [`create-next-app`](https://github.com/vercel/next.js/tree/canary/packages/create-next-app). ## Getting Started First, run the development server: ```bash
- **Stack:** React, Next.js, Tailwind
- **Techniques:** Lerp/smoothing, rAF loop
- **Entry files:** `typescript-tailwind-version/components/line.tsx` (157L), `src/app/page.js` (89L), `typescript-tailwind-version/README.md` (34L), `README.md` (34L), `src/app/page.module.css` (91L), `typescript-tailwind-version/app/globals.css` (38L)
- **Core snippet** (`src/app/page.js` L41):
```js
  }

  const animateOut = () => {
    const newProgress = progress * Math.sin(time);
    progress = lerp(progress, 0, 0.025);
    time+=0.2;
    setPath(newProgress);
    if(Math.abs(progress) > 0.75){
      reqId = requestAnimationFrame(animateOut);
    }
    else{
      resetAnimation();
    }
  }
```

### physics-effects/3 — magnetic-button-main
- **Folder:** `magnetic-button-main` · **LOC:** 209 · **Visual:** `assets/visuals/physics-effects/3.jpg`
- **README:** This is a [Next.js](https://nextjs.org/) project bootstrapped with [`create-next-app`](https://github.com/vercel/next.js/tree/canary/packages/create-next-app). ## Getting Started First, run the development server: ```bash
- **Stack:** GSAP, Framer Motion/Motion, React, Next.js
- **Techniques:** Mouse tracking, Custom cursor
- **Entry files:** `src/app/page.js` (66L), `README.md` (34L), `src/components/framer.jsx` (33L), `src/components/gsap.jsx` (28L), `src/app/page.module.scss` (24L), `src/app/layout.js` (17L)
- **Timing:** durations ['1']; eases ['elastic.out(1, 0.3)']
- **Events:** mousemove, mouseleave
- **Core snippet** (`src/app/page.js` L6):
```js
export default function Home() {
  return (
    <main className={styles.main}>
      <p>Made with GSAP:</p>
      <div className={styles.container}>
          <GsapMagnetic>
            <svg id="Layer_2" data-name="Layer 2" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 31.5 58">
              <path d="m20.72,22.16c2.77,0,5.55.02,8.32.03.4,0,.8.02,1.2.03.07.06.14.13.21.19-.28,1.58-.56,3.16-.83,4.75-.32,1.87-.64,3.74-.99,5.76-1.37.13-2.76-.07-4.14-.04-1.36.03-2.72,0-4.2,0-.13,8.38.12,16.72.11,25.11h-11.17v-24.91H0v-10.81h9.16c.04-.39.11-.71.11-1.02-.01-1.58-.05-3.17-.06-4.75-.01-1.62-.16-3.26.02-4.85.19-1.69.64-3.35,1.52-4.86,1.36-2.33,3.28-4.06,5.58-5.4,1.39-.81,2.94-1.25,4.52-1.3C24.28-.03,27.71.02,31.15,0c.07,0,.13.05.35.14.04,3.3-.29,6.66-.18,10.11-1.13,0-2.15.03-3.17,0-1.57-.07-3.15-.06-4.65.46-1.42.49-2.46,1.4-2.89,2.95-.3,1.08-.36,2.16-.34,3.25.04,1.69.13,3.38.2,5.07.08.06.16.13.24.19Z"/>
            </svg>
          </GsapMagnetic>
          
          <GsapMagnetic>
            <svg id="Layer_2" data-name="Layer 2" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 56.13 46.08">
              <path d="m0,41.47c3.69-.34,7.11-.82,10.38-1.89,2.05-.67,4.03-1.62,5.71-3.35-.55-.18-1.03-.38-1.53-.48-2.77-.58-5.26-1.64-7-4-.72-.98-1.33-2.03-2.03-3.1,1.23-.3,2.43-.59,3.81-.93-.91-.56-1.7-1.08-2.52-1.53-2.08-1.13-3.73-2.68-4.6-4.91-.37-.95-.52-1.98-.77-2.98-.11-.43-.19-.86-.3-1.33,1.42.02,2.71.63,4.2.28-.72-1.12-1.37-2.17-2.06-3.2-1.78-2.65-2.05-5.51-1.29-8.54.23-.91.43-1.84.69-2.95.78.63,1.4,1.05,1.94,1.56,2.42,2.28,5.16,4.11,8.01,5.83,2.36,1.43,4.89,2.38,7.49,3.17,1.99.61,4.06.96,6.33.91.02-.67.06-1.3.07-1.92.05-2.38.81-4.54,1.99-6.57,1.71-2.92,4.43-4.39,7.56-5.26,1.39-.39,2.76-.3,4.22-.14,2.64.29,4.8,1.52,6.96,2.82.49.3.86.38,1.4.19,1.21-.43,2.43-.83,3.67-1.19.49-.15,1.02-.18,1.84-.31-1.11,1.79-2.05,3.3-3,4.82,1.65.08,3.16-.84,4.97-.57-.86,1.35-1.83,2.42-2.78,3.52-.78.91-1.81,1.7-2.04,2.98-.25,1.43-.63,2.83-.75,4.31-.14,1.7-.6,3.37-.96,5.05-.14.64-.37,1.25-.58,1.87-1.35,3.9-3.27,7.44-5.93,10.64-2.96,3.55-6.42,6.42-10.55,8.47-2.84,1.4-5.83,2.42-8.95,2.97-2.6.45-5.24.39-7.87.33-2.95-.07-5.78-.69-8.6-1.52-2.27-.67-4.39-1.61-6.51-2.61-.14-.07-.26-.18-.61-.44Z"/>
```

### physics-effects/4 — Triangle FLIP Fluid
- **Folder:** `fluid-triangle-main` · **LOC:** 1374 · **Visual:** `assets/visuals/physics-effects/4.jpg`
- **Stack:** D3, Canvas2D
- **Techniques:** rAF loop, Mouse tracking, Touch/drag, Canvas drawing
- **Entry files:** `script.js` (1253L), `index.html` (121L)
- **Events:** touchend, mousedown, mouseup, mousemove, touchstart, touchmove
- **Selectors:** `canvas`, `.render`, `startButton`
- **Core snippet** (`script.js` L581):
```js
          f[nr0] += pv * d0;
          d[nr0] += d0;
          f[nr1] += pv * d1;
          d[nr1] += d1;
          f[nr2] += pv * d2;
          d[nr2] += d2;
          f[nr3] += pv * d3;
          d[nr3] += d3;
        } else {
          var offset = component == 0 ? n : 1;
          var valid0 =
            this.cellType[nr0] != AIR_CELL ||
            this.cellType[nr0 - offset] != AIR_CELL
              ? 1.0
```

### physics-effects/5 — Heavy
- **Folder:** `files` · **LOC:** 282 · **Visual:** `assets/visuals/physics-effects/5.jpg`
- **Stack:** Matter.js
- **Techniques:** rAF loop, Physics engine, Custom cursor
- **Entry files:** `script.js` (166L), `style.css` (87L), `index.html` (29L)
- **Events:** DOMContentLoaded, resize, click
- **Selectors:** `js-stage`, `js-reset`
- **Core snippet** (`style.css` L41):
```css
   transition: background 0.3s, color 0.3s;
}

.reset:hover {
   background: #0a0a0a;
   color: #f4f1ea;
}

/* =====================================================
   STAGE — Matter.js transforms each .word here
   ===================================================== */
.stage {
   position: fixed;
   inset: 0;
```

### physics-effects/6 — Gravity
- **Folder:** `files` · **LOC:** 360 · **Visual:** `assets/visuals/physics-effects/6.jpg`
- **Stack:** Canvas2D
- **Techniques:** rAF loop, Mouse tracking, Touch/drag, Blend modes, Canvas drawing, Custom cursor, Image distortion/displacement
- **Entry files:** `script.js` (256L), `style.css` (73L), `index.html` (31L)
- **Events:** DOMContentLoaded, resize, mousemove, mouseleave, mousedown, touchstart
- **Selectors:** `js-canvas`, `js-hint`
- **Core snippet** (`script.js` L36):
```js
      ────────────────────────────────────────────── */
   let W = 0, H = 0, DPR = 1
   function resize() {
      DPR = Math.min(window.devicePixelRatio || 1, 2)
      W = window.innerWidth
      H = window.innerHeight
      canvas.width  = W * DPR
      canvas.height = H * DPR
      canvas.style.width  = `${W}px`
      canvas.style.height = `${H}px`
      ctx.setTransform(DPR, 0, 0, DPR, 0, 0)
   }
   resize()
   window.addEventListener('resize', resize)
```

### physics-effects/7 — Liquid
- **Folder:** `files` · **LOC:** 412 · **Visual:** `assets/visuals/physics-effects/7.jpg`
- **Stack:** WebGL raw
- **Techniques:** GLSL shaders, Lerp/smoothing, rAF loop, Mouse tracking, Touch/drag, Blend modes, Custom cursor, Image distortion/displacement
- **Entry files:** `script.js` (299L), `style.css` (81L), `index.html` (32L)
- **Shader uniforms:** uRes, uTime, uBlobs, uSizes, uRipples, uActiveRipples
- **Events:** DOMContentLoaded, resize, mousemove, touchmove, mousedown, touchstart
- **Selectors:** `js-canvas`, `js-hint`
- **Core snippet** (`script.js` L251):
```js
   function frame() {
      const now = performance.now()
      const elapsed = (now - t0) / 1000

      /* Update each blob — chained lerp */
      let prev = target
      for (let i = 0; i < N; i++) {
         const b = blobs[i]
         b.x += (prev.x - b.x) * b.lerp
         b.y += (prev.y - b.y) * b.lerp
         /* Subtle perpetual motion so they breathe */
         const wob = Math.sin(elapsed * 1.2 + i * 0.7) * (i * 1.2)
         blobUni[i * 2]     = (b.x + wob) * DPR
         blobUni[i * 2 + 1] = (H - b.y - wob) * DPR   /* flip Y for GL */
```

### physics-effects/8 — sphere-packing
- **Folder:** `sphere-packing` · **LOC:** 121 · **Visual:** `assets/visuals/physics-effects/8.jpg`
- **Stack:** vanilla HTML/CSS/JS
- **Techniques:** -
- **Entry files:** `src/style.css` (75L), `src/script.js` (28L), `src/index.html` (18L)
- **Events:** click, keydown
- **Selectors:** `webgl-canvas`, `gravity-btn`, `colors-btn`
- **Core snippet** (`src/index.html` L1):
```html
<div id="app">
  <div class="hero">
    <h1>Sphere</h1>
    <h2>Packing</h2>
  </div>
  <div class="buttons">
    <button type="button" id="gravity-btn">
      Toggle gravity
    </button>
    <button type="button" id="colors-btn">
      Random colors
    </button>
    <a href="https://www.framer.com/@kevin-levron/" target="_blank">
      Framer Component
```

### physics-effects/9 — works-main
- **Folder:** `works-main` · **LOC:** 15004 · **Visual:** `assets/visuals/physics-effects/9.jpg`
- **README:** # Water The source code.
- **Stack:** p5.js, D3, Haxe/WASM
- **Techniques:** Blend modes, Perspective 3D (CSS), Physics engine, Raycasting, Custom cursor
- **Entry files:** `drops/as/assembly/index.ts` (1778L), `drops/src/Main.hx` (1401L), `water/wasm/src/main.cpp` (846L), `water/src/Main.hx` (988L), `jelly/src/Main.hx` (966L), `bubbles/src/Main.hx` (1125L)
- **Shader uniforms:** matrix, pdata, time, dt, ctex, mtex, r2d, r3d
- **Events:** devicemotion
- **Selectors:** `canvas`, `info`, `low`, `medium`, `high`, `super`
- **Core snippet** (`drops/as/assembly/index.ts` L231):
```js
			cell = cell1;
			cellPtr = cellPtr1;
			{
				const sizePtrs = i32x4.add(gsizes, i32x4.shl(cell, B4));
				const size1 = i32.load(i32x4.extract_lane(sizePtrs, 0));
				const size2 = i32.load(i32x4.extract_lane(sizePtrs, 1));
				const size3 = i32.load(i32x4.extract_lane(sizePtrs, 2));
				const size4 = i32.load(i32x4.extract_lane(sizePtrs, 3));
				memory.copy(tmpIndices + numIndexBytes, i32x4.extract_lane(cellPtr, 0), size1);
				numIndexBytes += size1;
				memory.copy(tmpIndices + numIndexBytes, i32x4.extract_lane(cellPtr, 1), size2);
				numIndexBytes += size2;
				memory.copy(tmpIndices + numIndexBytes, i32x4.extract_lane(cellPtr, 2), size3);
				numIndexBytes += size3;
```

### physics-effects/10 — r3f-rapier-ball-of-glass-main
- **Folder:** `r3f-rapier-ball-of-glass-main` · **LOC:** 1105 · **Visual:** `assets/visuals/physics-effects/10.jpg`
- **Stack:** Three.js, R3F, postprocessing, React, Next.js, WebGPU
- **Techniques:** Lerp/smoothing, Mouse tracking, Backdrop filter, Physics engine, Custom cursor, Gyroscope/orientation
- **Entry files:** `eslint.config.mjs` (198L), `src/components/Main/Model/index.tsx` (172L), `src/components/Main/Scene.tsx` (87L), `src/components/Main/Pointer/index.tsx` (59L), `src/hooks/useDeviceOrientationGranted.ts` (72L), `src/hooks/useAnimatableVec3.ts` (48L)
- **Events:** deviceorientation
- **Core snippet** (`src/hooks/useAnimatableVec3.ts` L21):
```js
      const target = targetRef.current;
      const { current } = currentRef;

      const ease = raf.lerpFactor(easeProp);
      const friction = raf.lerpFactor(frictionProp);

      target.x = lerp(target.x, 0, friction);
      target.y = lerp(target.y, 0, friction);
      target.z = lerp(target.z, 0, friction);

      current.x = lerp(current.x, target.x, ease);
      current.y = lerp(current.y, target.y, ease);
      current.z = lerp(current.z, target.z, ease);

```
