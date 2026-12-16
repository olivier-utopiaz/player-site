// Small progressive enhancements. Every page stays readable without JavaScript.
(() => {
  const root = document.documentElement;
  root.classList.add('js');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Header gets a background once the page is scrolled.
  const header = document.querySelector('.site-header');
  const onScroll = () => header && header.classList.toggle('scrolled', window.scrollY > 8);
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // Mobile menu.
  const toggle = document.querySelector('.menu-toggle');
  if (toggle) {
    toggle.addEventListener('click', () => {
      const open = toggle.getAttribute('aria-expanded') === 'true';
      toggle.setAttribute('aria-expanded', String(!open));
      document.body.classList.toggle('menu-open', !open);
    });
    document.querySelectorAll('.nav a').forEach((a) => a.addEventListener('click', () => {
      toggle.setAttribute('aria-expanded', 'false');
      document.body.classList.remove('menu-open');
    }));
  }

  // Fade and lift elements in as they enter the screen.
  const reveals = document.querySelectorAll('[data-reveal]');
  if (reduce || !('IntersectionObserver' in window)) {
    reveals.forEach((el) => el.classList.add('in'));
  } else {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -10% 0px' });
    reveals.forEach((el) => io.observe(el));
  }

  // Big statement: words light up one by one while scrolling through it.
  const statement = document.querySelector('[data-words]');
  if (statement) {
    const words = statement.textContent.trim().split(/\s+/);
    statement.setAttribute('aria-label', statement.textContent.trim());
    statement.innerHTML = words.map((w) => `<span aria-hidden="true">${w} </span>`).join('');
    const spans = statement.querySelectorAll('span');
    const light = () => {
      const r = statement.getBoundingClientRect();
      const vh = window.innerHeight;
      const p = reduce ? 1 : Math.min(1, Math.max(0, (vh * 0.85 - r.top) / (r.height + vh * 0.35)));
      const lit = Math.round(p * spans.length);
      spans.forEach((s, i) => s.classList.toggle('lit', i < lit));
    };
    window.addEventListener('scroll', light, { passive: true });
    window.addEventListener('resize', light);
    light();
  }

  // Sticky phone: the screen follows the step being read.
  const phone = document.querySelector('[data-phone]');
  const steps = document.querySelectorAll('[data-step]');
  if (phone && steps.length && 'IntersectionObserver' in window) {
    const show = (name) => {
      phone.dataset.screen = name;
      steps.forEach((s) => s.classList.toggle('active', s.dataset.step === name));
    };
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => { if (e.isIntersecting) show(e.target.dataset.step); });
    }, { rootMargin: '-45% 0px -45% 0px' });
    steps.forEach((s) => io.observe(s));
  }

  // Live clock in the phone status bar, so the mockup feels alive.
  const clock = document.querySelectorAll('[data-clock]');
  const tick = () => {
    const d = new Date();
    const t = `${d.getHours()}:${String(d.getMinutes()).padStart(2, '0')}`;
    clock.forEach((c) => { c.textContent = t; });
  };
  if (clock.length) { tick(); setInterval(tick, 15000); }
})();

// Laptop screenshots: tabs, plus a gentle automatic rotation until the reader picks one.
(() => {
  const tabs = document.querySelectorAll('.tabs [data-tab]');
  const shots = document.querySelectorAll('.laptop-screen [data-shot]');
  if (!tabs.length) return;
  let current = 0, auto = !matchMedia('(prefers-reduced-motion: reduce)').matches, timer;
  const show = (i) => {
    current = i;
    tabs.forEach((t, k) => t.setAttribute('aria-selected', String(k === i)));
    shots.forEach((s, k) => s.classList.toggle('on', k === i));
  };
  tabs.forEach((t) => t.addEventListener('click', () => { auto = false; clearInterval(timer); show(Number(t.dataset.tab)); }));
  if (auto) timer = setInterval(() => show((current + 1) % tabs.length), 4500);
})();

// Vinyl back-to-top button: shows after one screen of scrolling.
(() => {
  const btn = document.querySelector('.vinyl-top');
  if (!btn) return;
  const toggle = () => btn.classList.toggle('show', window.scrollY > window.innerHeight * 0.8);
  window.addEventListener('scroll', toggle, { passive: true });
  toggle();
  btn.addEventListener('click', (e) => {
    e.preventDefault();
    const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
    window.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' });
    document.querySelector('.brand')?.focus({ preventScroll: true });
  });
})();
