/* ============================================================
   NOBLE INK TATTOO — script.js
   Lightweight, dependency-free, accessible interactions.
   ============================================================ */
(function () {
  "use strict";
  var rm = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  document.addEventListener("DOMContentLoaded", function () {
    initHeader();
    initMobileMenu();
    initReveal();
    initGallery();
    initLightbox();
    initFaq();
    initForms();
    initYear();
  });

  /* Header — translucent glass after scroll */
  function initHeader() {
    var header = document.querySelector(".site-header");
    if (!header) return;
    var onScroll = function () {
      header.classList.toggle("scrolled", window.scrollY > 24);
    };
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
  }

  /* Mobile menu */
  function initMobileMenu() {
    var toggle = document.querySelector(".nav-toggle");
    var menu = document.querySelector(".mobile-menu");
    if (!toggle || !menu) return;
    var setState = function (open) {
      toggle.classList.toggle("open", open);
      menu.classList.toggle("open", open);
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
      document.body.style.overflow = open ? "hidden" : "";
    };
    toggle.addEventListener("click", function () {
      setState(!menu.classList.contains("open"));
    });
    menu.querySelectorAll("a").forEach(function (a) {
      a.addEventListener("click", function () { setState(false); });
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape") setState(false);
    });
  }

  /* Scroll reveal */
  function initReveal() {
    var els = document.querySelectorAll("[data-reveal]");
    if (!els.length) return;
    if (rm || !("IntersectionObserver" in window)) {
      els.forEach(function (el) { el.classList.add("in"); });
      return;
    }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("in");
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -8% 0px" });
    els.forEach(function (el) { io.observe(el); });
  }

  /* Portfolio filtering */
  function initGallery() {
    var bar = document.querySelector(".filterbar");
    var gallery = document.querySelector(".gallery");
    if (!bar || !gallery) return;
    var tiles = Array.prototype.slice.call(gallery.querySelectorAll(".tile"));
    bar.addEventListener("click", function (e) {
      var btn = e.target.closest(".filterbtn");
      if (!btn) return;
      bar.querySelectorAll(".filterbtn").forEach(function (b) { b.classList.remove("active"); });
      btn.classList.add("active");
      var f = btn.getAttribute("data-filter");
      tiles.forEach(function (t) {
        var show = f === "all" || t.getAttribute("data-filter") === f;
        t.classList.toggle("is-hidden", !show);
      });
    });
  }

  /* Lightbox */
  function initLightbox() {
    var gallery = document.querySelector(".gallery");
    if (!gallery) return;
    var lb = document.querySelector(".lightbox");
    if (!lb) return;
    var img = lb.querySelector("img");
    var items = [];
    var idx = 0;

    function refresh() {
      items = Array.prototype.slice.call(gallery.querySelectorAll(".tile:not(.is-hidden) img"));
    }
    function open(i) {
      refresh();
      idx = i;
      show();
      lb.classList.add("open");
      lb.setAttribute("aria-hidden", "false");
      document.body.style.overflow = "hidden";
    }
    function close() {
      lb.classList.remove("open");
      lb.setAttribute("aria-hidden", "true");
      document.body.style.overflow = "";
    }
    function show() {
      if (!items[idx]) return;
      img.src = items[idx].getAttribute("data-full") || items[idx].src;
      img.alt = items[idx].alt || "";
    }
    function step(d) { idx = (idx + d + items.length) % items.length; show(); }

    gallery.addEventListener("click", function (e) {
      var tImg = e.target.closest(".tile img");
      if (!tImg) return;
      refresh();
      open(items.indexOf(tImg));
    });
    lb.querySelector(".lb-close").addEventListener("click", close);
    lb.querySelector(".lb-next").addEventListener("click", function () { step(1); });
    lb.querySelector(".lb-prev").addEventListener("click", function () { step(-1); });
    lb.addEventListener("click", function (e) { if (e.target === lb) close(); });
    document.addEventListener("keydown", function (e) {
      if (!lb.classList.contains("open")) return;
      if (e.key === "Escape") close();
      if (e.key === "ArrowRight") step(1);
      if (e.key === "ArrowLeft") step(-1);
    });
  }

  /* FAQ accordion */
  function initFaq() {
    document.querySelectorAll(".faq-item").forEach(function (item) {
      var q = item.querySelector(".faq-q");
      var a = item.querySelector(".faq-a");
      if (!q || !a) return;
      q.setAttribute("aria-expanded", "false");
      q.addEventListener("click", function () {
        var open = item.classList.toggle("open");
        q.setAttribute("aria-expanded", open ? "true" : "false");
        a.style.maxHeight = open ? a.scrollHeight + "px" : null;
      });
    });
    window.addEventListener("resize", function () {
      document.querySelectorAll(".faq-item.open .faq-a").forEach(function (a) {
        a.style.maxHeight = a.scrollHeight + "px";
      });
    });
  }

  /* Forms — front-end validation + graceful success state.
     NOTE: This is a static demo handler. Connect to a backend,
     Formspree, or your booking provider before going live. */
  function initForms() {
    document.querySelectorAll("form[data-demo]").forEach(function (form) {
      var fileInput = form.querySelector('input[type="file"]');
      var fileLabel = form.querySelector(".file");
      if (fileInput && fileLabel) {
        fileInput.addEventListener("change", function () {
          var n = fileInput.files.length;
          fileLabel.textContent = n
            ? n + " image" + (n > 1 ? "s" : "") + " attached"
            : fileLabel.getAttribute("data-default");
        });
      }
      form.addEventListener("submit", function (e) {
        e.preventDefault();
        if (!form.checkValidity()) { form.reportValidity(); return; }
        var card = form.closest(".form-card") || form.parentElement || form;
        var success = card.querySelector(".form-success");
        var fields = form.querySelector(".form-fields");
        if (success && fields) {
          fields.style.display = "none";
          success.classList.add("show");
          success.scrollIntoView({ behavior: rm ? "auto" : "smooth", block: "center" });
        }
      });
    });
  }

  /* Footer year */
  function initYear() {
    var y = document.getElementById("year");
    if (y) y.textContent = new Date().getFullYear();
  }
})();
