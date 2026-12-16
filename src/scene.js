// Hero background: a cloud of glowing particles that breathes like a speaker,
// then unfolds into radio waves as the page scrolls. Self-hosted three.js,
// no network request. Respects prefers-reduced-motion and falls back to a
// CSS gradient when WebGL is not available.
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
  uniform vec3 uViolet;
  uniform float uFade;
  varying float vTone;
  varying float vAlpha;

  void main() {
    float d = length(gl_PointCoord - 0.5);
    if (d > 0.5) discard;
    float a = smoothstep(0.5, 0.0, d);
    vec3 col = vTone < 0.5 ? mix(uViolet, uRed, vTone * 2.0) : mix(uRed, uPink, (vTone - 0.5) * 2.0);
    gl_FragColor = vec4(col, a * vAlpha * uFade);
  }
`;

function init() {
  const canvas = document.getElementById('scene');
  if (!canvas) return;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  let renderer;
  try {
    renderer = new WebGLRenderer({ canvas, antialias: false, alpha: true, powerPreference: 'high-performance' });
  } catch {
    document.documentElement.classList.add('no-webgl');
    return;
  }
  const dpr = Math.min(window.devicePixelRatio || 1, 2);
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
      uPixel: { value: 2.2 * dpr }, uFade: { value: 1 },
      uRed: { value: new Color('#f0435e') }, uPink: { value: new Color('#ff7aa8') },
      uViolet: { value: new Color('#6f63ff') },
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

  function resize() {
    const w = window.innerWidth, h = window.innerHeight;
    renderer.setSize(w, h, false);
    camera.aspect = w / h;
    // Keep the sphere fully visible on narrow (portrait) screens.
    camera.position.z = w / h < 0.8 ? 8.5 : 6;
    camera.updateProjectionMatrix();
  }
  window.addEventListener('resize', resize);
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
    renderer.render(scene, camera);
    if (!reduce) requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);
  if (reduce) window.addEventListener('scroll', () => requestAnimationFrame(frame), { passive: true });
  document.documentElement.classList.add('webgl-ready');
}

init();
