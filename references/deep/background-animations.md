# Background Animations — deep notes (10 effects)

Written from the real source + visuals. Fields: What you see · Tags · Stack · How it works · Key code · Tunables/gotchas · Best for. Verify exact numbers in the browser.

### background-animations/1 — Glowing Light Rays
- **What you see:** Animated volumetric light rays sweep across a dark background, reacting to mouse position and ray origins.
- **Tags:** webgl, shaders, light-rays, cursor-follow, atmospheric, volumetric, glsl, background
- **Stack:** WebGL raw
- **How it works:** 
  - Renders a full-screen quad via WebGL with a custom GLSL fragment shader computing ray equations.
  - `iTime` and `rayPos` uniforms drive dynamic animation and mouse tracking in real time.
  - `getAnchorAndDir` helper calculates screen anchor points based on configured origin string.
  - `requestAnimationFrame` loop continuously updates uniforms and redraws canvas.
- **Key code:**
```js
const getAnchorAndDir = (origin, w, h) => {
	const outside = 0.2
	switch (origin) {
		case 'top-left': return { anchor: [0, -outside * h], dir: [0, 1] }
		default: return { anchor: [0.5 * w, -outside * h], dir: [0, 1] }
	}
}
```
- **Tunables / gotchas:** rayLength, raySpeed, lightSpread uniforms; high-DPI scaling performance hit.
- **Best for:** Hero sections, immersive landing page backgrounds.

### background-animations/2 — Pixel Blast Interaction
- **What you see:** A grid of pixels/shapes ripples and dissolves upon click or pointer interaction using custom shader procedural patterns.
- **Tags:** threejs, shaders, pixel-blast, interactive, click-effect, glsl, particle-grid, displacement
- **Stack:** Three.js
- **How it works:** 
  - Uses Three.js `OrthographicCamera` and full-screen mesh with GLSL fragment shader.
  - Passes arrays of click positions (`uClickPos`) and timestamps (`uClickTimes`) to trigger ripple effects.
  - Bayer matrix functions simulate procedural dithering and pixelation.
  - FBM noise generates organic noise patterns across the canvas.
- **Key code:**
```js
		this.uniforms = {
			uResolution: { value: new THREE.Vector2(0, 0) },
			uTime: { value: 0 },
			uColor: { value: new THREE.Color(this.cfg.color) },
			uClickPos: { value: Array.from({ length: MAX_CLICKS }, () => new THREE.Vector2(-1, -1)) }
		}
```
- **Tunables / gotchas:** uPixelSize, uDensity, uPixelJitter, MAX_CLICKS limit.
- **Best for:** Interactive hero backgrounds, splash pages, creative portfolios.

### background-animations/3 — 3D Particle Constellation
- **What you see:** A dense 3D cloud of particles floats and reacts dynamically to cursor movements and view rotations.
- **Tags:** webgl, particles, 3d, point-cloud, mouse-tracking, constellation, animation, background
- **Stack:** WebGL raw
- **How it works:** 
  - Implements custom matrix math utilities (`mat4Identity`, `mat4Perspective`) for 3D projection.
  - Generates vertex buffers for particles with randomized sizes and alpha attributes.
  - Updates particle positions and scales per frame in an animation loop driven by mouse coordinates.
  - `hexToRgb` parses custom palette colors for particle rendering.
- **Key code:**
```js
const hexToRgb = hex => {
	hex = String(hex).replace(/^#/, '')
	if (hex.length === 3) hex = hex.split('').map(c => c + c).join('')
	const int = parseInt(hex, 16)
	return [((int >> 16) & 255) / 255, ((int >> 8) & 255) / 255, (int & 255) / 255]
}
```
- **Tunables / gotchas:** Particle count, uSpread, uBaseSize, uAlphaParticles; canvas sizing.
- **Best for:** Tech products, SaaS heroes, immersive data visualizations.

### background-animations/4 — Gradient Blinds Spotlight
- **What you see:** Dynamic gradient bands or "blinds" shift across the screen with a spotlight follower following the mouse cursor.
- **Tags:** webgl, shaders, gradient-blinds, spotlight, mouse-tracking, glsl, color-transition, background
- **Stack:** WebGL raw
- **How it works:** 
  - Parses color stops (`prepStops`, `hexToRGB`) into uniform arrays for smooth GLSL gradient interpolation.
  - Uses custom WebGL shaders with mouse dampening (`mouseDampening`) for smooth spotlight positioning.
  - Configures `blindCount` and `spotlightRadius` uniforms to control vertical/diagonal blinds slicing.
  - Handles device pixel ratio (`dpr`) scaling for crisp rendering on retina displays.
- **Key code:**
```js
	function prepStops(stops) {
		let base = (stops && stops.length ? stops : ['#FF9FFC', '#5227FF']).slice(0, MAX_COLORS)
		if (base.length === 1) base.push(base[0])
		while (base.length < MAX_COLORS) base.push(base[base.length - 1])
		let arr = []
		for (let i = 0; i < MAX_COLORS; i++) arr.push(hexToRGB(base[i]))
		return { arr, count: Math.max(2, Math.min(MAX_COLORS, stops.length)) }
	}
```
- **Tunables / gotchas:** blindCount, angle, noise, spotlightSoftness; pointer event listeners.
- **Best for:** Modern agency portfolios, creative brand showcases.

### background-animations/5 — Flowing Canvas Waves
- **What you see:** Smooth, organic wave patterns flow across a 2D canvas, gently reacting to cursor position and noise functions.
- **Tags:** canvas2d, waves, noise, simplex-noise, mouse-tracking, flow-field, organic, background
- **Stack:** Canvas2D
- **How it works:** 
  - Implements custom Perlin/Simplex noise generator (`Noise`, `Grad`, `dot2`) entirely in vanilla JS.
  - Combines gradient permutation tables with fade functions for smooth interpolation.
  - Renders fluid wave lines via 2D canvas path drawing methods in a requestAnimationFrame loop.
  - Tracks mouse and touch move events to distort wave frequency and amplitude locally.
- **Key code:**
```js
	Grad.prototype.dot2 = function (x, y) {
		return this.x * x + this.y * y
	}
	function Noise(seed) {
		if (seed === void 0) seed = 0
		this.grad3 = [new Grad(1, 1, 0), new Grad(-1, 1, 0), new Grad(1, -1, 0), new Grad(-1, -1, 0)]
	}
```
- **Tunables / gotchas:** Wave speed, amplitude, line density, canvas context overhead on resize.
- **Best for:** Editorial websites, wellness brands, organic aesthetic backgrounds.

### background-animations/6 — Liquid Chrome Distortion
- **What you see:** Metallic, liquid-like chrome reflections ripple and warp across the viewport under mouse motion.
- **Tags:** webgl, liquid-chrome, metallic, reflection, shaders, glsl, distortion, background
- **Stack:** WebGL raw
- **How it works:** 
  - Compiles custom vertex and fragment shaders (`compile`, `link`) directly using WebGL rendering context.
  - Fragment shader computes trigonometric sine/cosine wave stacking in `renderImage` with multisampling.
  - `uTime`, `uMouse`, and amplitude/frequency uniforms drive continuous metallic liquid warping.
  - Handles viewport resize and fallback contexts gracefully.
- **Key code:**
```js
	function compile(type, src) {
		let sh = gl.createShader(type)
		gl.shaderSource(sh, src)
		gl.compileShader(sh)
		if (!gl.getShaderParameter(sh, gl.COMPILE_STATUS)) {
			gl.deleteShader(sh)
			return null
		}
		return sh
	}
```
- **Tunables / gotchas:** uAmplitude, uFrequencyX, uFrequencyY, multisampling sample count performance.
- **Best for:** High-end product launches, futuristic branding, luxury sites.

### background-animations/7 — Galaxy Starfield WebGL Shader
- **What you see:** A mesmerizing 3D starfield and galaxy background with rotating stars, glow, and mouse repulsion tracking.
- **Tags:** webgl, shader, glsl, starfield, galaxy, canvas, background, mouse-repulsion, glowing, interactive
- **Stack:** WebGL raw
- **How it works:** Creates `#galaxy` canvas; fragment shader computes procedural star layers (`NUM_LAYER = 2.0`), hash functions, and HSV color shift; uniforms manage star speed, density, and rotation; rAF loop and mouse events drive repulsion.
- **Key code:**
```js
  let vertexSrc = `attribute vec2 uv; attribute vec2 position; varying vec2 vUv; void main() { vUv = uv; gl_Position = vec4(position, 0.0, 1.0); }`
  let fragmentSrc = `precision mediump float; uniform float uTime; uniform vec3 uResolution; uniform vec2 uFocal;`
```
- **Tunables / gotchas:** `starSpeed`, `density`, `hueShift`, `repulsionStrength`. Gotcha: mobile GPU load with multiple layers.
- **Best for:** Sci-fi landing pages, web3/crypto hero sections.

### background-animations/8 — Dithered Wave Shader
- **What you see:** Organic wave distortion rendered with a retro dither and pixelated effect responding to cursor movement.
- **Tags:** webgl, shader, glsl, dither, pixelated, wave, noise, mouse-interaction, canvas, background
- **Stack:** WebGL raw
- **How it works:** Injects WebGL canvas into `#dither`; fragment shader implements 2D Perlin noise (`cnoise`, `fbm`) and dither quantization; uniforms control wave speed, frequency, amplitude, and pixel size; `pointermove` tracks cursor to distort waves locally.
- **Key code:**
```js
  let vertexSrc = `attribute vec2 position; varying vec2 vUv; void main() { vUv = position * 0.5 + 0.5; gl_Position = vec4(position, 0.0, 1.0); }`
  let fragmentSrc = `precision highp float; uniform vec2 uResolution; uniform float uTime; uniform float uWaveSpeed;`
```
- **Tunables / gotchas:** `waveFrequency`, `waveAmplitude`, `waveSpeed`, `pixelSize`. Gotcha: aliasing at small pixel sizes.
- **Best for:** Retro cyberpunk sites, portfolio hero backdrops.

### background-animations/9 — Faulty Terminal Matrix Shader
- **What you see:** CRT terminal ASCII and digit grid shader featuring glitch effects, scanlines, and mouse distortion.
- **Tags:** webgl, shader, glsl, crt, terminal, glitch, scanlines, chromatic-aberration, matrix, background
- **Stack:** WebGL raw
- **How it works:** Targets `[data-faulty-terminal]` elements; fragment shader samples grid coordinates, FBM noise, and digit cells; uniforms handle time, resolution, scanline intensity, and glitch amount; mouse movement creates an exponential distortion radius.
- **Key code:**
```js
uniform float iTime; uniform vec3 iResolution; uniform float uScale; uniform vec2 uGridMul;
uniform float uDigitSize; uniform float uScanlineIntensity; uniform float uGlitchAmount;
```
- **Tunables / gotchas:** `uGlitchAmount`, `uScanlineIntensity`, `uDigitSize`. Gotcha: heavy performance overhead on high-DPI screens.
- **Best for:** Developer tools, hacker-themed portfolios, tech startup hero sections.

### background-animations/10 — Interactive Dot Grid Canvas
- **What you see:** A regular grid of dots on a 2D canvas that deform, scale, and spring back when the cursor moves or clicks.
- **Tags:** canvas2d, dot-grid, interactive, mouse-tracking, physics, spring, ripple, responsive, background
- **Stack:** Canvas2D
- **How it works:** Uses Canvas2D to render a dot grid (`dotSize`, `gap`); pointer movement calculates velocity and triggers local displacement/shockwaves; rAF update loop integrates position damping, resistance, and smooth spring return.
- **Key code** (verbatim, `script.js`):
```js
		const tick = now => {
			raf = requestAnimationFrame(tick)
			const dtMs = Math.min(32, now - last)
			last = now
			const dt = dtMs / 1000

			ctx.clearRect(0, 0, w, h)

			const px = pointer.x
			const py = pointer.y

			const omega = 8 / Math.max(0.05, returnDuration)
			const k = omega * omega
			const c = 2 * omega
			const drag = Math.exp(-dtMs / Math.max(60, resistance))
```
- **Tunables / gotchas:** `proximity`, `shockRadius`, `resistance`, `returnDuration`. Gotcha: unthrottled resize listeners dropping frames.
- **Best for:** Modern SaaS websites, interactive dashboards, creative agency portfolios.
