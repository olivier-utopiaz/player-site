// player.utopiaz.net: small progressive enhancements. The page works without this file.
(() => {
  const root = document.documentElement;
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  root.classList.add("js");

  document.addEventListener("DOMContentLoaded", () => {
    // Header background once the page scrolls.
    const header = document.querySelector(".site-header");
    const vinyl = document.querySelector(".vinyl-top");
    let ticking = false;
    const onScroll = () => {
      ticking = false;
      const y = scrollY;
      header && header.classList.toggle("scrolled", y > 10);
      vinyl && vinyl.classList.toggle("show", y > innerHeight * 0.8);
      parallax(y);
    };
    addEventListener("scroll", () => { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });

    // Mobile menu.
    const toggle = document.querySelector(".menu-toggle");
    if (toggle) {
      const close = () => { document.body.classList.remove("menu-open"); toggle.setAttribute("aria-expanded", "false"); };
      toggle.addEventListener("click", () => {
        const open = !document.body.classList.contains("menu-open");
        document.body.classList.toggle("menu-open", open);
        toggle.setAttribute("aria-expanded", String(open));
      });
      document.querySelectorAll(".nav a").forEach(a => a.addEventListener("click", close));
      addEventListener("keydown", e => { if (e.key === "Escape") close(); });
    }

    // Reveal on scroll.
    const items = document.querySelectorAll("[data-reveal]");
    if (reduce || !("IntersectionObserver" in window)) {
      items.forEach(el => el.classList.add("in"));
    } else {
      const io = new IntersectionObserver(entries => entries.forEach(e => {
        if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
      }), { rootMargin: "0px 0px -8% 0px" });
      items.forEach(el => io.observe(el));
    }

    // Lists: lines start when the list itself is on screen (not when its section is).
    const lists = document.querySelectorAll(".ticks, .extras-list");
    if (reduce || !("IntersectionObserver" in window)) {
      lists.forEach(el => el.classList.add("shown"));
    } else {
      const lio = new IntersectionObserver(es => es.forEach(e => {
        if (e.isIntersecting) { e.target.classList.add("shown"); lio.unobserve(e.target); }
      }), { rootMargin: "0px 0px -15% 0px" });
      lists.forEach(el => lio.observe(el));
    }

    // Spectrum bars only dance while visible (no work off screen, none with reduced motion).
    const eqs = document.querySelectorAll(".eq");
    if (!reduce && "IntersectionObserver" in window) {
      const eio = new IntersectionObserver(es => es.forEach(e => e.target.classList.toggle("playing", e.isIntersecting)));
      eqs.forEach(el => eio.observe(el));
    }

    // Scroll-linked motion: each [data-scroll] element gets --p, from 0 (just entering the
    // screen) to 1 (settled). CSS turns it into transforms. Only visible elements are updated,
    // only on scroll, and nothing runs when motion is reduced.
    const scrollers = new Set();
    const tracked = [...document.querySelectorAll("[data-scroll]")];
    if (reduce || !("IntersectionObserver" in window)) {
      tracked.forEach(el => el.style.setProperty("--p", 1));
    } else {
      const sio = new IntersectionObserver(es => es.forEach(e => e.isIntersecting ? scrollers.add(e.target) : scrollers.delete(e.target)));
      tracked.forEach(el => sio.observe(el));
    }
    function parallax() {
      const vh = innerHeight;
      scrollers.forEach(el => {
        const top = el.getBoundingClientRect().top;
        const span = el.dataset.scroll === "stage" ? vh * 0.75 : vh * 0.7;
        const p = Math.min(1, Math.max(0, (vh - top) / span));
        el.style.setProperty("--p", p.toFixed(3));
      });
    }

    // Count-up on the first figure (50 000+) when it appears.
    document.querySelectorAll("[data-count]").forEach(el => {
      const m = el.textContent.match(/^([\d\s\u00a0\u202f,]+)(.*)$/);
      const target = m ? parseInt(m[1].replace(/\D/g, ""), 10) : 0;
      if (reduce || target < 100 || !("IntersectionObserver" in window)) return;
      const sep = m[1].replace(/\d/g, "").charAt(0) || "";
      const fmt = n => String(n).replace(/\B(?=(\d{3})+(?!\d))/g, sep) + m[2];
      const io2 = new IntersectionObserver(([e]) => {
        if (!e.isIntersecting) return;
        io2.disconnect();
        const t0 = performance.now();
        const step = t => {
          const k = Math.min(1, (t - t0) / 1400);
          el.textContent = fmt(Math.round(target * (1 - Math.pow(1 - k, 3)) / 100) * 100);
          if (k < 1) requestAnimationFrame(step);
        };
        requestAnimationFrame(step);
      }, { threshold: 0.6 });
      io2.observe(el);
    });

    // Download buttons: suggest the visitor's system, and put its card first.
    const os = detectOS();
    if (os) {
      document.querySelectorAll("[data-os-links]").forEach(btn => {
        const match = btn.dataset.osLinks.split(";").map(x => x.split("|")).find(([k]) => k === os);
        if (!match) return;
        btn.href = match[2];
        btn.querySelector("[data-os-label]").textContent = match[1];
      });
      const card = document.querySelector(`.platform[data-os="${os}"]`);
      card && card.classList.add("is-detected");
    }

    // Themes gallery: accessible tabs (arrow keys, Home, End).
    document.querySelectorAll("[data-gallery]").forEach(gallery => {
      const tabs = [...gallery.querySelectorAll('[role="tab"]')];
      const select = (tab, focus) => {
        tabs.forEach(t => {
          const on = t === tab;
          t.setAttribute("aria-selected", String(on));
          t.tabIndex = on ? 0 : -1;
          const pane = document.getElementById(t.getAttribute("aria-controls"));
          pane.hidden = !on;
          pane.classList.toggle("on", on);
        });
        if (focus) tab.focus();
        if (focus) tab.scrollIntoView({ block: "nearest", inline: "nearest", behavior: reduce ? "auto" : "smooth" });
        else { const bar = tab.parentElement; if (bar.scrollWidth > bar.clientWidth) bar.scrollTo({ left: tab.offsetLeft - 24, behavior: reduce ? "auto" : "smooth" }); }
      };
      // Autoplay while the gallery is on screen; any interaction stops it for good.
      let timer = 0, stopped = reduce, onScreen = false;
      const DELAY = 4200;
      const next = () => {
        const i = tabs.findIndex(t => t.getAttribute("aria-selected") === "true");
        select(tabs[(i + 1) % tabs.length]);
        arm();
      };
      const arm = () => {
        clearTimeout(timer);
        gallery.classList.toggle("autoplay", !stopped && onScreen);
        if (stopped || !onScreen) return;
        const cur = gallery.querySelector('[aria-selected="true"]');
        cur.classList.remove("tick"); void cur.offsetWidth; cur.classList.add("tick");
        timer = setTimeout(next, DELAY);
      };
      const stop = () => { stopped = true; clearTimeout(timer); gallery.classList.remove("autoplay"); };
      gallery.addEventListener("pointerdown", stop);
      gallery.addEventListener("keydown", stop);
      gallery.addEventListener("mouseenter", () => { clearTimeout(timer); gallery.classList.add("paused"); });
      gallery.addEventListener("mouseleave", () => { gallery.classList.remove("paused"); arm(); });
      if ("IntersectionObserver" in window) new IntersectionObserver(([e]) => { onScreen = e.isIntersecting; arm(); }, { threshold: 0.5 }).observe(gallery);
      tabs.forEach((tab, i) => {
        tab.addEventListener("click", () => select(tab));
        tab.addEventListener("keydown", e => {
          const n = { ArrowDown: i + 1, ArrowRight: i + 1, ArrowUp: i - 1, ArrowLeft: i - 1, Home: 0, End: tabs.length - 1 }[e.key];
          if (n === undefined) return;
          e.preventDefault();
          select(tabs[(n + tabs.length) % tabs.length], true);
        });
      });
      // Warm up the other screenshots once the gallery is close, so switching is instant.
      if ("IntersectionObserver" in window) {
        const warm = new IntersectionObserver(es => {
          if (!es[0].isIntersecting) return;
          gallery.querySelectorAll("img[loading=lazy]").forEach(img => { img.loading = "eager"; });
          warm.disconnect();
        }, { rootMargin: "400px" });
        warm.observe(gallery);
      }
    });

    // FAQ: open and close the answers smoothly (native <details>, so it still works without JS).
    document.querySelectorAll("details").forEach(d => {
      const summary = d.querySelector("summary");
      const body = document.createElement("div");
      body.className = "details-body";
      while (summary.nextSibling) body.appendChild(summary.nextSibling);
      d.appendChild(body);
      if (reduce || !body.animate) return;
      let anim = null;
      summary.addEventListener("click", e => {
        e.preventDefault();
        const opening = !d.open || d.dataset.closing === "1";
        const from = body.getBoundingClientRect().height;
        anim && anim.cancel();
        if (opening) { d.open = true; delete d.dataset.closing; }
        else d.dataset.closing = "1";
        const to = opening ? body.scrollHeight : 0;
        anim = body.animate(
          [{ height: from + "px", opacity: opening ? 0.4 : 1 }, { height: to + "px", opacity: opening ? 1 : 0 }],
          { duration: 380, easing: "cubic-bezier(.2,.7,.2,1)" });
        anim.onfinish = () => { anim = null; if (!opening) { d.open = false; delete d.dataset.closing; } };
      });
    });

    // Vinyl back-to-top.
    vinyl && vinyl.addEventListener("click", e => {
      e.preventDefault();
      scrollTo({ top: 0, behavior: reduce ? "auto" : "smooth" });
      document.getElementById("contenu")?.focus({ preventScroll: true });
    });

    onScroll();
    loadScene();
  });

  function detectOS() {
    const ua = navigator.userAgent;
    const platform = (navigator.userAgentData && navigator.userAgentData.platform) || navigator.platform || "";
    if (/iPhone|iPad|iPod/.test(ua) || (platform === "MacIntel" && navigator.maxTouchPoints > 1)) return "ios";
    if (/Android/i.test(ua)) return "android";
    if (/Win/i.test(platform) || /Windows/.test(ua)) return "windows";
    if (/Mac/i.test(platform) || /Mac OS X/.test(ua)) return "mac";
    if (/Linux|X11|CrOS/i.test(platform + ua)) return "linux";
    return "";
  }

  // The 3D scene is decoration: it loads after the page, only with WebGL, only on capable devices.
  function loadScene() {
    const canvas = document.getElementById("scene");
    if (!canvas) return;
    const saveData = navigator.connection && navigator.connection.saveData;
    const weak = (navigator.hardwareConcurrency || 4) <= 2 || (navigator.deviceMemory && navigator.deviceMemory <= 2);
    if (saveData || weak) return;
    try {
      const gl = document.createElement("canvas").getContext("webgl2") || document.createElement("canvas").getContext("webgl");
      if (!gl) return;
    } catch (e) { return; }
    const go = () => import("/assets/js/scene.min.js").then(m => m.start(canvas, { reduce })).catch(() => {});
    if ("requestIdleCallback" in window) requestIdleCallback(go, { timeout: 2500 });
    else setTimeout(go, 1200);
  }
})();
