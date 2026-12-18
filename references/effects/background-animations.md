# Background Animations — per-effect notes (10 effects)

Auto-extracted facts from the real source (stack, timing, triggers, snippet). Visual: `assets/visuals/<id>.jpg` (2x2 contact sheet of the demo video, time order). Full code: `assets/source/<id>/`.

### background-animations/1 — Component Demo
- **Folder:** `files` · **LOC:** 430 · **Visual:** `assets/visuals/background-animations/1.jpg`
- **Stack:** WebGL raw
- **Techniques:** GLSL shaders, rAF loop, Mouse tracking, Touch/drag, Noise (simplex/perlin), Image distortion/displacement
- **Entry files:** `script.js` (351L), `style.css` (51L), `index.html` (28L)
- **Shader uniforms:** iTime, iResolution, rayPos, rayDir, raysColor, raysSpeed, lightSpread, rayLength
- **Events:** resize, mousemove, touchmove, DOMContentLoaded
- **Selectors:** `.light-rays`
- **Core snippet** (`script.js` L16):
```js
			return { anchor: [0, -outside * h], dir: [0, 1] }
		case 'top-right':
			return { anchor: [w, -outside * h], dir: [0, 1] }
		case 'left':
			return { anchor: [-outside * w, 0.5 * h], dir: [1, 0] }
		case 'right':
			return { anchor: [(1 + outside) * w, 0.5 * h], dir: [-1, 0] }
		case 'bottom-left':
			return { anchor: [0, (1 + outside) * h], dir: [0, -1] }
		case 'bottom-center':
			return { anchor: [0.5 * w, (1 + outside) * h], dir: [0, -1] }
		case 'bottom-right':
			return { anchor: [w, (1 + outside) * h], dir: [0, -1] }
		default:
```

### background-animations/2 — Component Demo
- **Folder:** `files` · **LOC:** 444 · **Visual:** `assets/visuals/background-animations/2.jpg`
- **Stack:** Three.js
- **Techniques:** GLSL shaders, rAF loop, Touch/drag, Scroll-driven, Noise (simplex/perlin), Image distortion/displacement
- **Entry files:** `script.js` (359L), `style.css` (55L), `index.html` (30L)
- **Shader uniforms:** uColor, uResolution, uTime, uPixelSize, uScale, uDensity, uPixelJitter, uEnableRipples
- **Events:** pointerdown, DOMContentLoaded
- **Selectors:** `.pixel-blast`
- **Core snippet** (`script.js` L231):
```js
		if (this.cfg.transparent) this.renderer.setClearAlpha(0)
		else this.renderer.setClearColor(0x000000, 1)

		this.scene = new THREE.Scene()
		this.camera = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1)

		this.uniforms = {
			uResolution: { value: new THREE.Vector2(0, 0) },
			uTime: { value: 0 },
			uColor: { value: new THREE.Color(this.cfg.color) },
			uClickPos: {
				value: Array.from(
					{ length: MAX_CLICKS },
					() => new THREE.Vector2(-1, -1),
```

### background-animations/3 — Component Demo
- **Folder:** `files` · **LOC:** 540 · **Visual:** `assets/visuals/background-animations/3.jpg`
- **Stack:** WebGL raw
- **Techniques:** GLSL shaders, Particles/Points, rAF loop, Mouse tracking, Text splitting
- **Entry files:** `script.js` (463L), `style.css` (48L), `index.html` (29L)
- **Shader uniforms:** uTime, modelMatrix, viewMatrix, projectionMatrix, uSpread, uBaseSize, uSizeRandomness, uAlphaParticles
- **Events:** mousemove, resize, beforeunload
- **Selectors:** `[data-particles]`
- **Core snippet** (`script.js` L1):
```js
const defaultColors = ['#ffffff', '#ffffff', '#ffffff']
const hexToRgb = hex => {
	hex = String(hex).replace(/^#/, '')
	if (hex.length === 3)
		hex = hex
			.split('')
			.map(c => c + c)
			.join('')
	const int = parseInt(hex, 16)
	return [
		((int >> 16) & 255) / 255,
		((int >> 8) & 255) / 255,
		(int & 255) / 255,
	]
```

### background-animations/4 — Component Demo
- **Folder:** `files` · **LOC:** 349 · **Visual:** `assets/visuals/background-animations/4.jpg`
- **Stack:** WebGL raw
- **Techniques:** GLSL shaders, rAF loop, Mouse tracking, Blend modes, Image distortion/displacement
- **Entry files:** `script.js` (272L), `style.css` (48L), `index.html` (29L)
- **Shader uniforms:** iResolution, iMouse, iTime, uAngle, uNoise, uBlindCount, uSpotlightRadius, uSpotlightSoftness
- **Events:** pointermove
- **Selectors:** `gradientBlinds`
- **Core snippet** (`script.js` L1):
```js
;(function () {
	let container = document.getElementById('gradientBlinds')
	if (!container) return
	let MAX_COLORS = 8
	function hexToRGB(hex) {
		let c = (hex || '').replace('#', '')
		while (c.length < 6) c += '0'
		c = c.slice(0, 6)
		let r = parseInt(c.slice(0, 2), 16) / 255
		let g = parseInt(c.slice(2, 4), 16) / 255
		let b = parseInt(c.slice(4, 6), 16) / 255
		return [r, g, b]
	}
	function prepStops(stops) {
```

### background-animations/5 — Component Demo
- **Folder:** `files` · **LOC:** 374 · **Visual:** `assets/visuals/background-animations/5.jpg`
- **Stack:** Canvas2D
- **Techniques:** Lerp/smoothing, rAF loop, Mouse tracking, Touch/drag, Canvas drawing, Noise (simplex/perlin), Custom cursor
- **Entry files:** `script.js` (289L), `style.css` (59L), `index.html` (26L)
- **Events:** mousemove, touchmove
- **Selectors:** `waves`, `wavesCanvas`
- **Core snippet** (`script.js` L71):
```js
		y -= Y
		X &= 255
		Y &= 255
		let n00 = this.gradP[X + this.perm[Y]].dot2(x, y)
		let n01 = this.gradP[X + this.perm[Y + 1]].dot2(x, y - 1)
		let n10 = this.gradP[X + 1 + this.perm[Y]].dot2(x - 1, y)
		let n11 = this.gradP[X + 1 + this.perm[Y + 1]].dot2(x - 1, y - 1)
		let u = this.fade(x)
		return this.lerp(
			this.lerp(n00, n10, u),
			this.lerp(n01, n11, u),
			this.fade(y),
		)
	}
```

### background-animations/6 — Component Demo
- **Folder:** `files` · **LOC:** 239 · **Visual:** `assets/visuals/background-animations/6.jpg`
- **Stack:** WebGL raw
- **Techniques:** GLSL shaders, rAF loop, Mouse tracking, Touch/drag, Image distortion/displacement
- **Entry files:** `script.js` (176L), `index.html` (26L), `style.css` (37L)
- **Shader uniforms:** uTime, uResolution, uBaseColor, uAmplitude, uFrequencyX, uFrequencyY, uMouse
- **Events:** mousemove, touchmove, resize
- **Selectors:** `liquidChrome`
- **Core snippet** (`script.js` L1):
```js
;(function () {
	let container = document.getElementById('liquidChrome')
	if (!container) return
	let opts = {
		baseColor: [0.1, 0.1, 0.1],
		speed: 1,
		amplitude: 0.6,
		frequencyX: 3,
		frequencyY: 3,
		interactive: true,
	}
	let canvas = document.createElement('canvas')
	canvas.style.width = '100%'
	canvas.style.height = '100%'
```

### background-animations/7 — Component Demo
- **Folder:** `files` · **LOC:** 408 · **Visual:** `assets/visuals/background-animations/7.jpg`
- **Stack:** WebGL raw
- **Techniques:** GLSL shaders, rAF loop, Mouse tracking
- **Entry files:** `script.js` (336L), `style.css` (46L), `index.html` (26L)
- **Shader uniforms:** uTime, uResolution, uFocal, uRotation, uStarSpeed, uDensity, uHueShift, uSpeed
- **Events:** resize, mousemove, mouseleave
- **Selectors:** `galaxy`
- **Core snippet** (`script.js` L1):
```js
;(function () {
	let container = document.getElementById('galaxy')
	if (!container) return
	let opts = {
		focal: [0.5, 0.5],
		rotation: [1, 0],
		starSpeed: 0.5,
		density: 0.7,
		hueShift: 140,
		speed: 1,
		glowIntensity: 0.18,
		saturation: 0,
		repulsionStrength: 1.6,
		twinkleIntensity: 0.12,
```

### background-animations/8 — Component Demo
- **Folder:** `files` · **LOC:** 425 · **Visual:** `assets/visuals/background-animations/8.jpg`
- **Stack:** WebGL raw
- **Techniques:** GLSL shaders, rAF loop, Mouse tracking, Noise (simplex/perlin)
- **Entry files:** `script.js` (353L), `style.css` (44L), `index.html` (28L)
- **Shader uniforms:** uResolution, uTime, uWaveSpeed, uWaveFrequency, uWaveAmplitude, uWaveColor, uMouse, uEnableMouse
- **Events:** resize, pointermove
- **Selectors:** `dither`
- **Core snippet** (`script.js` L1):
```js
;(function () {
	let container = document.getElementById('dither')
	if (!container) return
	let opts = {
		waveColor: [0.5, 0.5, 0.5],
		disableAnimation: false,
		enableMouseInteraction: true,
		mouseRadius: 0.3,
		colorNum: 4,
		waveAmplitude: 0.3,
		waveFrequency: 3,
		waveSpeed: 0.05,
		pixelSize: 2,
	}
```

### background-animations/9 — Component Demo
- **Folder:** `files` · **LOC:** 509 · **Visual:** `assets/visuals/background-animations/9.jpg`
- **Stack:** WebGL raw
- **Techniques:** GLSL shaders, rAF loop, Mouse tracking, Text splitting, Noise (simplex/perlin), Image distortion/displacement
- **Entry files:** `script.js` (451L), `index.html` (29L), `style.css` (29L)
- **Shader uniforms:** iTime, iResolution, uScale, uGridMul, uDigitSize, uScanlineIntensity, uGlitchAmount, uFlickerAmount
- **Events:** resize, mousemove, DOMContentLoaded
- **Selectors:** `[data-faulty-terminal]`
- **Core snippet** (`script.js` L21):
```js
uniform float uDigitSize;
uniform float uScanlineIntensity;
uniform float uGlitchAmount;
uniform float uFlickerAmount;
uniform float uNoiseAmp;
uniform float uChromaticAberration;
uniform float uDither;
uniform float uCurvature;
uniform vec3  uTint;
uniform vec2  uMouse;
uniform float uMouseStrength;
uniform float uUseMouse;
uniform float uPageLoadProgress;
uniform float uUsePageLoadAnimation;
```

### background-animations/10 — Component Demo
- **Folder:** `files` · **LOC:** 372 · **Visual:** `assets/visuals/background-animations/10.jpg`
- **Stack:** Canvas2D
- **Techniques:** rAF loop, Mouse tracking, Canvas drawing
- **Entry files:** `script.js` (280L), `index.html` (31L), `style.css` (61L)
- **Events:** mousemove, click, DOMContentLoaded
- **Selectors:** `.dot-grid__wrap`, `.dot-grid__canvas`, `[data-dot-grid]`
- **Core snippet** (`script.js` L16):
```js
		return Number.isFinite(n) ? n : fallback
	}

	const hexToRgb = hex => {
		const m = String(hex)
			.trim()
			.match(/^#?([a-f\d]{2})([a-f\d]{2})([a-f\d]{2})$/i)
		if (!m) return { r: 0, g: 0, b: 0 }
		return {
			r: parseInt(m[1], 16),
			g: parseInt(m[2], 16),
			b: parseInt(m[3], 16),
		}
	}
```
