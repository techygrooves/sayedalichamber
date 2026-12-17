/* Sayyed Law Chamber — site scripts (no dependencies) */
(function () {
  "use strict";

  /* Mobile navigation */
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.querySelector(".nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("is-open");
      toggle.classList.toggle("is-open", open);
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
    nav.querySelectorAll("a").forEach(function (link) {
      link.addEventListener("click", function () {
        nav.classList.remove("is-open");
        toggle.classList.remove("is-open");
        toggle.setAttribute("aria-expanded", "false");
      });
    });
  }

  /* Bar Council of India disclaimer — shown once per visitor */
  var KEY = "slc-disclaimer-accepted";
  var modal = document.getElementById("disclaimer");
  if (modal) {
    var accepted = false;
    try { accepted = localStorage.getItem(KEY) === "1"; } catch (e) {}
    if (!accepted) {
      modal.classList.add("is-open");
      document.body.style.overflow = "hidden";
    }
    var agree = modal.querySelector("[data-agree]");
    if (agree) {
      agree.addEventListener("click", function () {
        try { localStorage.setItem(KEY, "1"); } catch (e) {}
        modal.classList.remove("is-open");
        document.body.style.overflow = "";
      });
    }
  }

  /* Reveal on scroll */
  var items = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12 });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add("is-visible"); });
  }

  /* Consultation form: opens the visitor's e-mail app with the details filled in */
  var form = document.getElementById("consult-form");
  if (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var d = new FormData(form);
      var subject = "Consultation request: " + (d.get("matter") || "General");
      var body =
        "Name: " + d.get("name") + "\n" +
        "Phone: " + d.get("phone") + "\n" +
        "Email: " + d.get("email") + "\n" +
        "Matter: " + d.get("matter") + "\n\n" +
        d.get("message");
      window.location.href =
        "mailto:legalsayyed@gmail.com?subject=" + encodeURIComponent(subject) +
        "&body=" + encodeURIComponent(body);
    });
  }

  /* Blog category filter */
  var chips = document.querySelectorAll(".chip[data-filter]");
  if (chips.length) {
    var cards = document.querySelectorAll(".post-card[data-category]");
    var empty = document.querySelector(".empty-state");
    chips.forEach(function (chip) {
      chip.addEventListener("click", function () {
        var f = chip.getAttribute("data-filter");
        chips.forEach(function (c) { c.classList.toggle("is-active", c === chip); });
        var shown = 0;
        cards.forEach(function (card) {
          var match = f === "all" || card.getAttribute("data-category") === f;
          card.style.display = match ? "" : "none";
          if (match) shown++;
        });
        if (empty) empty.style.display = shown ? "none" : "block";
      });
    });
  }

  /* Footer year */
  document.querySelectorAll("[data-year]").forEach(function (el) {
    el.textContent = new Date().getFullYear();
  });
})();
