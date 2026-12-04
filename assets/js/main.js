/* 李冠毅 · personal site — language switch, navigation, reveals. */
(function () {
  "use strict";

  var root = document.documentElement;
  var header = document.getElementById("siteHeader");
  var nav = document.getElementById("nav");
  var menuBtn = document.getElementById("menuBtn");
  var langBtn = document.getElementById("langBtn");

  /* ---------------------------------------------------------- language */
  var META = {
    zh: {
      lang: "zh-CN",
      title: "李冠毅 · 分数阶偏微分方程数值方法",
      desc: "李冠毅，山东大学数学与统计学院计算数学硕士研究生。研究分数阶偏微分方程的高精度数值格式与物理信息神经网络（PINNs）。",
      next: "EN"
    },
    en: {
      lang: "en",
      title: "Li Guanyi · Numerical Methods for Fractional PDEs",
      desc: "Li Guanyi is a master's student in Computational Mathematics at Shandong University, working on high-order schemes for fractional PDEs and physics-informed neural networks.",
      next: "中文"
    }
  };

  function storedLang() {
    try { return localStorage.getItem("lg-lang"); } catch (e) { return null; }
  }

  function applyLang(lang) {
    var meta = META[lang] || META.zh;
    root.setAttribute("data-lang", lang);
    root.setAttribute("lang", meta.lang);
    document.title = meta.title;

    var description = document.querySelector('meta[name="description"]');
    if (description) description.setAttribute("content", meta.desc);

    var ogTitle = document.querySelector('meta[property="og:title"]');
    if (ogTitle) ogTitle.setAttribute("content", meta.title);

    if (langBtn) {
      langBtn.setAttribute("aria-label", lang === "zh" ? "Switch to English" : "切换到中文");
      langBtn.setAttribute("aria-pressed", lang === "en" ? "true" : "false");
    }
    try { localStorage.setItem("lg-lang", lang); } catch (e) { /* ignore */ }
  }

  var queryLang = null;
  try {
    queryLang = new URLSearchParams(window.location.search).get("lang");
  } catch (e) { /* very old browsers */ }

  var initial = (queryLang === "en" || queryLang === "zh") ? queryLang : storedLang();
  if (initial !== "zh" && initial !== "en") initial = "zh";
  applyLang(initial);

  if (langBtn) {
    langBtn.addEventListener("click", function () {
      applyLang(root.getAttribute("data-lang") === "zh" ? "en" : "zh");
    });
  }

  /* ---------------------------------------------------------- header state */
  function onScroll() {
    if (header) header.classList.toggle("is-stuck", window.scrollY > 8);
  }
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });

  /* ---------------------------------------------------------- mobile menu */
  function closeMenu() {
    if (!nav) return;
    nav.classList.remove("open");
    if (menuBtn) menuBtn.setAttribute("aria-expanded", "false");
  }

  if (menuBtn && nav) {
    menuBtn.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
    });
    nav.addEventListener("click", function (event) {
      if (event.target.closest("a")) closeMenu();
    });
    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape") closeMenu();
    });
    document.addEventListener("click", function (event) {
      if (!nav.classList.contains("open")) return;
      if (nav.contains(event.target) || menuBtn.contains(event.target)) return;
      closeMenu();
    });
  }

  /* ---------------------------------------------------------- active link */
  var sections = Array.prototype.slice.call(
    document.querySelectorAll("main section[id]")
  );
  var navLinks = Array.prototype.slice.call(
    document.querySelectorAll(".nav a[href^='#']")
  );

  function setActive(id) {
    navLinks.forEach(function (link) {
      var match = link.getAttribute("href") === "#" + id;
      link.classList.toggle("is-active", match);
      if (match) link.setAttribute("aria-current", "true");
      else link.removeAttribute("aria-current");
    });
  }

  if ("IntersectionObserver" in window && sections.length) {
    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) setActive(entry.target.id);
      });
    }, { rootMargin: "-42% 0px -52% 0px", threshold: 0 });
    sections.forEach(function (section) { observer.observe(section); });
  }

  /* ---------------------------------------------------------- reveals */
  var revealItems = Array.prototype.slice.call(document.querySelectorAll(".reveal"));
  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  if (!("IntersectionObserver" in window) || reduceMotion) {
    revealItems.forEach(function (item) { item.classList.add("is-in"); });
  } else {
    var revealObserver = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-in");
          revealObserver.unobserve(entry.target);
        }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    revealItems.forEach(function (item) { revealObserver.observe(item); });
  }

  /* Failsafe: never leave content hidden if the observer misbehaves. */
  window.setTimeout(function () {
    revealItems.forEach(function (item) { item.classList.add("is-in"); });
  }, 3000);
})();
