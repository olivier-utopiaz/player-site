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

    // Hero screenshots drift apart a little while scrolling (depth), nothing when motion is reduced.
    const stage = document.querySelector("[data-parallax]");
    const layers = stage ? [[".w-hero", 0.04], [".w-mini-hero", -0.1], [".p-hero", -0.16]]
      .map(([sel, k]) => [stage.querySelector(sel), k]).filter(([el]) => el) : [];
    function parallax(y) {
      if (reduce || !layers.length || innerWidth < 700 || y > innerHeight * 1.5) return;
      layers.forEach(([el, k]) => { el.style.transform = `translate3d(0, ${(y * k).toFixed(1)}px, 0)`; });
    }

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
        tab.scrollIntoView({ block: "nearest", inline: "nearest", behavior: reduce ? "auto" : "smooth" });
      };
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
