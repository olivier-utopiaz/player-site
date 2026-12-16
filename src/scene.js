// Hero background: vinyl records and album sleeves floating in depth, in Player red.
// Decoration only: loaded after the page by site.js, never blocks reading.
// Bundle: npx esbuild src/scene.js --bundle --minify --format=esm --target=es2020 --outfile=assets/js/scene.min.js
import {
  WebGLRenderer, Scene, PerspectiveCamera, Group, Mesh, CylinderGeometry, PlaneGeometry,
  MeshStandardMaterial, MeshBasicMaterial, CanvasTexture, SRGBColorSpace, AmbientLight, DirectionalLight, Fog, Color,
} from "three";

const RED = "#f0435e", RED_DEEP = "#d81e45", NIGHT = "#0c0e15", INK = "#1b1f2a", PAPER = "#e9ebf2", AMBER = "#ffb340", CYAN = "#35d0e6";

function canvas(size, draw) {
  const c = document.createElement("canvas");
  c.width = c.height = size;
  draw(c.getContext("2d"), size);
  const tex = new CanvasTexture(c);
  tex.colorSpace = SRGBColorSpace;
  tex.anisotropy = 4;
  return tex;
}

// A record seen from above: grooves, a soft sheen and a red label.
function vinylTexture(label) {
  return canvas(512, (g, s) => {
    const r = s / 2;
    g.fillStyle = "#08090c"; g.beginPath(); g.arc(r, r, r, 0, Math.PI * 2); g.fill();
    for (let i = 0; i < 70; i++) {
      const rr = r * (0.38 + 0.6 * i / 70);
      g.strokeStyle = `rgba(255,255,255,${0.02 + (i % 7 === 0 ? 0.05 : 0.015)})`;
      g.lineWidth = 1; g.beginPath(); g.arc(r, r, rr, 0, Math.PI * 2); g.stroke();
    }
    const sheen = g.createConicGradient(0.6, r, r);
    sheen.addColorStop(0, "rgba(255,255,255,0)"); sheen.addColorStop(0.08, "rgba(255,255,255,.13)"); sheen.addColorStop(0.16, "rgba(255,255,255,0)");
    sheen.addColorStop(0.5, "rgba(255,255,255,0)"); sheen.addColorStop(0.58, "rgba(255,255,255,.1)"); sheen.addColorStop(0.66, "rgba(255,255,255,0)");
    g.fillStyle = sheen; g.beginPath(); g.arc(r, r, r * 0.98, 0, Math.PI * 2); g.fill();
    g.fillStyle = label; g.beginPath(); g.arc(r, r, r * 0.33, 0, Math.PI * 2); g.fill();
    g.strokeStyle = "rgba(0,0,0,.25)"; g.lineWidth = 2; g.beginPath(); g.arc(r, r, r * 0.25, 0, Math.PI * 2); g.stroke();
    g.fillStyle = "#08090c"; g.beginPath(); g.arc(r, r, r * 0.03, 0, Math.PI * 2); g.fill();
  });
}

// Abstract sleeves: shapes only, no text, so nothing pretends to be a real album.
const SLEEVES = [
  (g, s) => { g.fillStyle = PAPER; g.fillRect(0, 0, s, s); g.fillStyle = RED; g.beginPath(); g.arc(s * .5, s * .56, s * .3, 0, Math.PI * 2); g.fill(); g.fillStyle = NIGHT; g.fillRect(0, s * .86, s, s * .14); },
  (g, s) => { g.fillStyle = NIGHT; g.fillRect(0, 0, s, s); g.strokeStyle = RED; g.lineWidth = s * .045; for (let i = -s; i < s * 2; i += s * .13) { g.beginPath(); g.moveTo(i, 0); g.lineTo(i - s, s); g.stroke(); } },
  (g, s) => { g.fillStyle = RED_DEEP; g.fillRect(0, 0, s, s); g.fillStyle = "rgba(255,255,255,.9)"; for (let y = 0; y < 8; y++) for (let x = 0; x < 8; x++) { g.beginPath(); g.arc(s * (x + .5) / 8, s * (y + .5) / 8, s * .022 * (1 + ((x + y) % 3)), 0, Math.PI * 2); g.fill(); } },
  (g, s) => { const gr = g.createLinearGradient(0, 0, 0, s); gr.addColorStop(0, "#2a1530"); gr.addColorStop(.55, RED); gr.addColorStop(1, AMBER); g.fillStyle = gr; g.fillRect(0, 0, s, s); g.fillStyle = NIGHT; for (let i = 0; i < 6; i++) g.fillRect(0, s * (.6 + i * .07), s, s * .018 * (i + 1)); },
  (g, s) => { g.fillStyle = INK; g.fillRect(0, 0, s, s); g.strokeStyle = CYAN; g.lineWidth = s * .02; for (let i = 0; i < 9; i++) { g.beginPath(); for (let x = 0; x <= s; x += 8) g.lineTo(x, s * (.2 + i * .075) + Math.sin(x / s * Math.PI * 3 + i * .6) * s * .03); g.stroke(); } },
  (g, s) => { g.fillStyle = "#f6d8dc"; g.fillRect(0, 0, s, s); g.fillStyle = NIGHT; g.beginPath(); g.arc(s * .5, s, s * .5, Math.PI, 0); g.fill(); g.fillStyle = RED; g.beginPath(); g.arc(s * .5, s, s * .26, Math.PI, 0); g.fill(); },
];

export function start(el, { reduce = false } = {}) {
  const small = innerWidth < 760;
  const renderer = new WebGLRenderer({ canvas: el, antialias: !small, alpha: true, powerPreference: "low-power" });
  renderer.setPixelRatio(Math.min(devicePixelRatio || 1, small ? 1.25 : 1.5));
  renderer.outputColorSpace = SRGBColorSpace;

  const scene = new Scene();
  scene.fog = new Fog(new Color("#0a0c12"), 9, 22);
  const camera = new PerspectiveCamera(40, 1, 0.1, 60);
  camera.position.set(0, 0, 12);
  scene.add(new AmbientLight(0xffffff, 1.6));
  const sun = new DirectionalLight(0xffffff, 2.2); sun.position.set(-4, 6, 8); scene.add(sun);

  const world = new Group();
  scene.add(world);
  const items = [];
  const sleeveTex = SLEEVES.map(d => canvas(256, d));
  const labels = [RED, RED_DEEP, AMBER, RED, PAPER];
  const vinylGeo = new CylinderGeometry(1, 1, 0.035, 72);
  const sleeveGeo = new PlaneGeometry(1, 1);
  const edge = new MeshStandardMaterial({ color: 0x050507, roughness: .4 });

  // Positions keep the middle column clear for the headline and the screenshots.
  const spots = [
    [-6.4, 2.6, -2], [6.2, 2.9, -3], [-7.6, -1.4, -5], [7.4, -0.8, -1.5], [-4.9, -3.6, -3.5], [5.2, -3.9, -4.5],
    [-9.5, 3.8, -8], [9.6, 1.2, -7], [-3.8, 4.4, -6], [3.9, 4.7, -6.5], [-10.4, -3.4, -9], [10.2, -3.8, -10],
  ];
  const count = small ? 6 : spots.length;
  for (let i = 0; i < count; i++) {
    const [x, y, z] = spots[i];
    const isVinyl = i % 2 === 0;
    let mesh;
    if (isVinyl) {
      const face = new MeshStandardMaterial({ map: vinylTexture(labels[i % labels.length]), roughness: .35, metalness: .1 });
      mesh = new Mesh(vinylGeo, [edge, face, face]);
      mesh.scale.setScalar(1.05 + (i % 3) * .2);
      mesh.rotation.x = Math.PI / 2 - .5 + (i % 3) * .2;
    } else {
      mesh = new Mesh(sleeveGeo, new MeshBasicMaterial({ map: sleeveTex[i % sleeveTex.length] }));
      mesh.scale.setScalar(1.9 + (i % 3) * .25);
      mesh.rotation.set(-.15 + (i % 3) * .1, (x > 0 ? -1 : 1) * (.35 + (i % 2) * .2), (i % 4 - 1.5) * .08);
    }
    mesh.position.set(x, y, z);
    world.add(mesh);
    items.push({ mesh, isVinyl, base: mesh.position.clone(), rot: mesh.rotation.clone(), phase: i * 1.7, speed: .5 + (i % 4) * .12 });
  }

  let w = 0, h = 0;
  const resize = () => {
    const r = el.getBoundingClientRect();
    if (r.width === w && r.height === h) return;
    w = r.width; h = r.height;
    renderer.setSize(w, h, false);
    camera.aspect = w / Math.max(h, 1);
    // Narrow screens: pull back so the objects stay at the edges instead of covering the text.
    camera.position.z = camera.aspect < 1 ? 17 : 12;
    camera.updateProjectionMatrix();
  };
  resize();
  addEventListener("resize", resize, { passive: true });

  const pointer = { x: 0, y: 0, tx: 0, ty: 0 };
  if (matchMedia("(pointer: fine)").matches) {
    addEventListener("pointermove", e => { pointer.tx = e.clientX / innerWidth - .5; pointer.ty = e.clientY / innerHeight - .5; }, { passive: true });
  }

  const draw = t => {
    const scroll = Math.min(scrollY / Math.max(h, 1), 1.5);
    pointer.x += (pointer.tx - pointer.x) * .05;
    pointer.y += (pointer.ty - pointer.y) * .05;
    camera.position.x = pointer.x * 1.2;
    camera.position.y = -pointer.y * .8;
    camera.lookAt(0, 0, 0);
    world.position.y = scroll * 3.2;
    for (const it of items) {
      const k = t * .001 * it.speed + it.phase;
      it.mesh.position.y = it.base.y + Math.sin(k) * .18;
      it.mesh.position.x = it.base.x + Math.cos(k * .7) * .08;
      if (it.isVinyl) it.mesh.rotation.y = it.rot.y + t * .00035 * it.speed + scroll * 2;
      else it.mesh.rotation.z = it.rot.z + Math.sin(k * .6) * .04 + scroll * .25;
    }
    renderer.render(scene, camera);
  };

  // Static frame for reduced motion. Otherwise animate only while the hero is on screen and the tab is visible.
  el.classList.add("ready");
  if (reduce) { draw(0); return; }
  let visible = true, raf = 0;
  const loop = t => { raf = 0; draw(t); schedule(); };
  const schedule = () => { if (!raf && visible && !document.hidden) raf = requestAnimationFrame(loop); };
  new IntersectionObserver(([e]) => { visible = e.isIntersecting; schedule(); }).observe(el);
  document.addEventListener("visibilitychange", schedule);
  schedule();
}
