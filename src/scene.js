// Page background: a cloud of glowing particles in Player red that breathes like a speaker,
// then unfolds into radio waves as the page scrolls. Decoration only: site.js loads it after
// the page, on devices with WebGL. Static with reduced motion, paused when far below or hidden.
// Bundle: npx esbuild src/scene.js --bundle --minify --format=esm --target=es2020 --outfile=assets/js/scene.min.js
import {
  WebGLRenderer, Scene, PerspectiveCamera, BufferGeometry, BufferAttribute,
  ShaderMaterial, Points, AdditiveBlending, Group, Color,
} from 'three';

const vertexShader = /* glsl */ `
  uniform float uTime;
  uniform float uMorph;
  uniform float uPixel;
  uniform float uPulse;
  attribute vec3 aRing;
  attribute float aRand;
  varying float vTone;
  varying float vAlpha;

  void main() {
    // Sphere: ripples that travel over the surface, like a membrane.
    vec3 s = position;
    float band = sin(s.y * 6.0 + uTime * 1.6) * 0.5 + 0.5;
    float n = sin(s.x * 4.0 + uTime * 1.1) * sin(s.z * 4.0 - uTime * 0.9);
    s *= 1.0 + 0.07 * n + 0.07 * uPulse * band;

    // Rings: concentric radio waves moving outwards.
    vec3 r = aRing;
    float d = length(r.xz);
    r.y = sin(d * 5.0 - uTime * 2.2) * 0.22 * smoothstep(0.0, 1.2, d) + (aRand - 0.5) * 0.03;

    vec3 p = mix(s, r * 1.3, smoothstep(0.0, 1.0, uMorph));
    vec4 mv = modelViewMatrix * vec4(p, 1.0);
    gl_Position = projectionMatrix * mv;
    gl_PointSize = uPixel * (1.0 + aRand * 1.8) * (3.2 / -mv.z);
    vTone = clamp(p.y * 0.35 + 0.5 + (aRand - 0.5) * 0.5, 0.0, 1.0);
    vAlpha = 0.45 + 0.55 * aRand;
  }
`;

const fragmentShader = /* glsl */ `
  uniform vec3 uRed;
  uniform vec3 uPink;
  uniform vec3 uDeep;
  uniform float uFade;
  varying float vTone;
  varying float vAlpha;

  void main() {
    float d = length(gl_PointCoord - 0.5);
    if (d > 0.5) discard;
    float a = smoothstep(0.5, 0.0, d);
    vec3 col = vTone < 0.5 ? mix(uDeep, uRed, vTone * 2.0) : mix(uRed, uPink, (vTone - 0.5) * 2.0);
    gl_FragColor = vec4(col, a * vAlpha * uFade);
  }
`;

export function start(canvas, { reduce = false } = {}) {

  let renderer;
  try {
    renderer = new WebGLRenderer({ canvas, antialias: false, alpha: true, powerPreference: 'low-power' });
  } catch {
    return;
  }
  const dpr = Math.min(window.devicePixelRatio || 1, 1.5);
  renderer.setPixelRatio(dpr);

  const scene = new Scene();
  const camera = new PerspectiveCamera(45, 1, 0.1, 100);
  camera.position.set(0, 0, 6);

  const small = Math.min(window.innerWidth, window.innerHeight) < 700;
  const count = small ? 7000 : 14000;
  const sphere = new Float32Array(count * 3);
  const ring = new Float32Array(count * 3);
  const rand = new Float32Array(count);
  const golden = Math.PI * (3 - Math.sqrt(5));
  for (let i = 0; i < count; i++) {
    // Fibonacci sphere: an even spread of points.
    const y = 1 - (i / (count - 1)) * 2;
    const rad = Math.sqrt(1 - y * y);
    const th = golden * i;
    const R = 1.55 + (Math.random() - 0.5) * 0.06;
    sphere.set([Math.cos(th) * rad * R, y * R, Math.sin(th) * rad * R], i * 3);
    const k = Math.floor(Math.random() * 18);
    const rr = 0.3 + k * 0.13 + (Math.random() - 0.5) * 0.02;
    const a = Math.random() * Math.PI * 2;
    ring.set([Math.cos(a) * rr, 0, Math.sin(a) * rr], i * 3);
    rand[i] = Math.random();
  }
  const geometry = new BufferGeometry();
  geometry.setAttribute('position', new BufferAttribute(sphere, 3));
  geometry.setAttribute('aRing', new BufferAttribute(ring, 3));
  geometry.setAttribute('aRand', new BufferAttribute(rand, 1));

  const material = new ShaderMaterial({
    vertexShader, fragmentShader,
    transparent: true, depthWrite: false, blending: AdditiveBlending,
    uniforms: {
      uTime: { value: 0 }, uMorph: { value: 0 }, uPulse: { value: 0 },
      uPixel: { value: 2.6 * dpr }, uFade: { value: 1 },
      uRed: { value: new Color('#f0435e') }, uPink: { value: new Color('#ff8a9c') },
      uDeep: { value: new Color('#8a1630') },
    },
  });
  const group = new Group();
  group.add(new Points(geometry, material));
  scene.add(group);

  const pointer = { x: 0, y: 0, tx: 0, ty: 0 };
  window.addEventListener('pointermove', (e) => {
    pointer.tx = (e.clientX / window.innerWidth - 0.5) * 2;
    pointer.ty = (e.clientY / window.innerHeight - 0.5) * 2;
  }, { passive: true });

  // On wide screens the hero text sits on the left: the sphere moves right, behind the iPhone,
  // so it never runs under the text. It slides back to the centre as it turns into waves.
  let side = 0;
  function resize() {
    const w = window.innerWidth, h = window.innerHeight;
    side = w >= 900 && w / h > 1.1 ? Math.tan(Math.PI / 8) * 6 * (w / h) * 0.5 : 0;
    renderer.setSize(w, h, false);
    camera.aspect = w / h;
    // Keep the sphere fully visible on narrow (portrait) screens.
    camera.position.z = w / h < 0.8 ? 8.5 : 6;
    camera.updateProjectionMatrix();
  }
  window.addEventListener('resize', () => { resize(); if (reduce) requestAnimationFrame(frame); });
  resize();

  const clamp = (v) => Math.min(1, Math.max(0, v));
  let morph = 0;
  function frame(ms) {
    const t = reduce ? 0 : ms / 1000;
    const p = window.scrollY / window.innerHeight; // 1 = one screen scrolled
    const target = clamp((p - 0.1) / 0.9);
    morph += (target - morph) * (reduce ? 1 : 0.06);
    pointer.x += (pointer.tx - pointer.x) * 0.05;
    pointer.y += (pointer.ty - pointer.y) * 0.05;

    const u = material.uniforms;
    u.uTime.value = t;
    u.uMorph.value = morph;
    const beat = Math.pow(Math.sin(t * 2.4) * 0.5 + 0.5, 4);
    u.uPulse.value = reduce ? 0.3 : beat;
    // Dim the scene once the reader is past the first screens, so text stays readable.
    u.uFade.value = 1 - 0.7 * clamp((p - 1.2) / 1.0);

    group.rotation.y = t * 0.08 + pointer.x * 0.25;
    group.rotation.x = morph * 1.05 + pointer.y * 0.12;
    group.position.y = morph * -0.4;
    group.position.x = side * (1 - morph);
    renderer.render(scene, camera);
    raf = 0;
    schedule();
  }
  // Animate only while useful: tab visible and the reader within the first screens.
  let raf = 0;
  function schedule() {
    if (raf || reduce || document.hidden) return;
    if (window.scrollY > window.innerHeight * 3.5) return;
    raf = requestAnimationFrame(frame);
  }
  const once = () => requestAnimationFrame(frame);
  window.addEventListener('scroll', reduce ? once : schedule, { passive: true });
  document.addEventListener('visibilitychange', schedule);
  canvas.classList.add('ready');
  if (reduce) once(); else schedule();
}
