/*!
 * ZeroMiles website script
 * Version: 1.0.1 (see CHANGELOG.md)
 *
 * No dependencies. Every feature is progressive: the site stays readable
 * and navigable if this file fails to load.
 *
 * Modules:
 *   1. Mobile navigation
 *   2. Parallax
 *   3. Client carousel pause control
 *   4. Consent banner + consent-gated Vercel Web Analytics
 *   5. Forms (Web3Forms)
 *   6. Small helpers (current year)
 */
(function () {
  "use strict";

  /* ------------------------------------------------------------------
     Configuration
     ------------------------------------------------------------------ */
  var CONFIG = {
    consentKey: "zm-consent",
    consentVersion: "1.0.0",           // bump when the Cookie Policy changes materially
    analyticsSrc: "/_vercel/insights/script.js",
    web3formsEndpoint: "https://api.web3forms.com/submit",
    web3formsPlaceholder: "YOUR_WEB3FORMS_ACCESS_KEY"
  };

  /* ------------------------------------------------------------------
     1. Mobile navigation
     ------------------------------------------------------------------ */
  function initNav() {
    var toggle = document.querySelector("[data-nav-toggle]");
    var nav = document.getElementById("site-nav");
    if (!toggle || !nav) return;

    function setOpen(open) {
      toggle.setAttribute("aria-expanded", String(open));
      toggle.querySelector("[data-nav-label]").textContent = open ? "Close" : "Menu";
      // On desktop the stylesheet keeps the nav visible regardless of [hidden].
      nav.hidden = !open;
    }

    // Closed by default once JS runs. Without JS the nav stays visible.
    setOpen(false);

    // Close the mobile menu after choosing an in-page link.
    nav.addEventListener("click", function (e) {
      if (e.target.closest("a")) setOpen(false);
    });

    toggle.addEventListener("click", function () {
      setOpen(toggle.getAttribute("aria-expanded") !== "true");
    });

    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && toggle.getAttribute("aria-expanded") === "true") {
        setOpen(false);
        toggle.focus();
      }
    });
  }

  /* ------------------------------------------------------------------
     2. Parallax
     Elements with data-parallax="0.15" move by (distance from viewport
     centre x speed). Only elements currently on screen are updated, and
     updates are batched into one animation frame.
     ------------------------------------------------------------------ */
  function initParallax() {
    var items = Array.prototype.slice.call(document.querySelectorAll("[data-parallax]"));
    if (!items.length) return;

    var visible = new Set();
    var ticking = false;

    function update() {
      ticking = false;
      var vh = window.innerHeight;
      visible.forEach(function (el) {
        var speed = parseFloat(el.getAttribute("data-parallax")) || 0;
        var host = el.parentElement || el;
        var rect = host.getBoundingClientRect();
        // Positive speed = layer lags behind the scroll (reads as further away).
        var offset = (vh / 2 - (rect.top + rect.height / 2)) * speed;

        // Photos inside .frame have 8% of overscan; clamp so edges never show.
        if (el.tagName === "IMG") {
          var limit = rect.height * 0.08;
          offset = Math.max(-limit, Math.min(limit, offset));
        }
        el.style.transform = "translate3d(0," + offset.toFixed(1) + "px,0)";
      });
    }

    function requestUpdate() {
      if (!ticking) {
        ticking = true;
        window.requestAnimationFrame(update);
      }
    }

    if ("IntersectionObserver" in window) {
      // Observe the container (it does not move); update the child that does.
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          var child = entry.target.__parallaxChild;
          if (entry.isIntersecting) visible.add(child);
          else visible.delete(child);
        });
        requestUpdate();
      }, { rootMargin: "20% 0px" });
      items.forEach(function (el) {
        var host = el.parentElement || el;
        host.__parallaxChild = el;
        io.observe(host);
      });
    } else {
      items.forEach(function (el) { visible.add(el); });
    }

    window.addEventListener("scroll", requestUpdate, { passive: true });
    window.addEventListener("resize", requestUpdate);
    requestUpdate();
  }

  /* ------------------------------------------------------------------
     3. Client carousel
     Auto-scrolls with CSS. The button pauses/resumes it (WCAG 2.2.2).
     Starts paused when the visitor's device asks for reduced motion.
     ------------------------------------------------------------------ */
  function initMarquee() {
    var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    document.querySelectorAll("[data-marquee]").forEach(function (root) {
      var btn = root.querySelector("[data-marquee-toggle]");
      if (!btn) return;
      function setPaused(paused) {
        root.classList.toggle("is-paused", paused);
        btn.setAttribute("aria-pressed", String(paused));
        btn.textContent = paused ? "Play client list" : "Pause client list";
      }
      setPaused(reduce);
      btn.addEventListener("click", function () {
        setPaused(!root.classList.contains("is-paused"));
      });
    });
  }

  /* ------------------------------------------------------------------
     4. Consent banner + analytics
     Vercel Web Analytics is cookieless, but we still load it only after
     the visitor accepts. The stored choice is strictly necessary.
     ------------------------------------------------------------------ */
  function readConsent() {
    try {
      var raw = window.localStorage.getItem(CONFIG.consentKey);
      if (!raw) return null;
      var data = JSON.parse(raw);
      if (data.version !== CONFIG.consentVersion) return null; // re-ask after policy change
      return data;
    } catch (e) {
      return null; // storage blocked: treat as no choice, analytics stays off
    }
  }

  function writeConsent(analytics) {
    var data = { version: CONFIG.consentVersion, analytics: analytics, date: new Date().toISOString() };
    try { window.localStorage.setItem(CONFIG.consentKey, JSON.stringify(data)); } catch (e) { /* ignore */ }
    return data;
  }

  var analyticsLoaded = false;
  function loadAnalytics() {
    if (analyticsLoaded) return;
    analyticsLoaded = true;
    window.va = window.va || function () { (window.vaq = window.vaq || []).push(arguments); };
    var s = document.createElement("script");
    s.defer = true;
    s.src = CONFIG.analyticsSrc;
    document.head.appendChild(s);
  }

  function initConsent() {
    var banner = document.getElementById("consent");
    if (!banner) return;

    var status = document.querySelectorAll("[data-consent-status]");
    function renderStatus(choice) {
      status.forEach(function (el) {
        el.textContent = !choice
          ? "You have not made a choice yet. Analytics is off."
          : choice.analytics
            ? "Analytics is on. You accepted on " + new Date(choice.date).toLocaleDateString("en-IN") + "."
            : "Analytics is off. You declined on " + new Date(choice.date).toLocaleDateString("en-IN") + ".";
      });
    }

    var choice = readConsent();
    renderStatus(choice);
    if (choice && choice.analytics) loadAnalytics();
    if (!choice) banner.hidden = false;

    var lastFocus = null;

    banner.addEventListener("click", function (e) {
      var btn = e.target.closest("[data-consent]");
      if (!btn) return;
      var accepted = btn.getAttribute("data-consent") === "accept";
      var saved = writeConsent(accepted);
      renderStatus(saved);
      banner.hidden = true;
      if (accepted) {
        loadAnalytics();
      } else if (analyticsLoaded) {
        // Script already running from an earlier "accept": reload to stop it.
        window.location.reload();
        return;
      }
      if (lastFocus) lastFocus.focus();
    });

    document.querySelectorAll("[data-cookie-settings]").forEach(function (el) {
      el.addEventListener("click", function () {
        lastFocus = el;
        banner.hidden = false;
        var first = banner.querySelector("button");
        if (first) first.focus();
      });
    });
  }

  /* ------------------------------------------------------------------
     5. Forms (Web3Forms)
     - Native HTML validation, with messages shown next to each field.
     - Consent is recorded with a timestamp and policy version.
     - Honeypot field "botcheck" filters simple spam bots.
     ------------------------------------------------------------------ */
  function fieldMessage(input) {
    var v = input.validity;
    if (v.valueMissing) {
      return input.type === "checkbox" ? "Tick this box to continue." : "Enter " + (input.getAttribute("data-label") || "this field") + ".";
    }
    if (v.typeMismatch && input.type === "email") return "Enter an email address like name@company.com.";
    if (v.patternMismatch) return input.getAttribute("data-pattern-msg") || "Check the format of this field.";
    if (v.tooLong) return "Keep this under " + input.maxLength + " characters.";
    return "";
  }

  function showError(input, msg) {
    var err = document.getElementById(input.id + "-error");
    input.setAttribute("aria-invalid", msg ? "true" : "false");
    if (err) err.textContent = msg;
  }

  function initForms() {
    document.querySelectorAll("form[data-web3form]").forEach(function (form) {
      var statusEl = form.querySelector("[data-form-status]");
      var submitBtn = form.querySelector("[type=submit]");
      var submitLabel = submitBtn ? submitBtn.textContent : "";
      var fields = form.querySelectorAll("input:not([type=hidden]):not(.trap), select, textarea");

      form.setAttribute("novalidate", "");

      fields.forEach(function (input) {
        input.addEventListener("blur", function () {
          if (input.getAttribute("aria-invalid") === "true") showError(input, fieldMessage(input));
        });
        input.addEventListener("change", function () {
          if (input.getAttribute("aria-invalid") === "true") showError(input, fieldMessage(input));
        });
      });

      function setStatus(state, msg) {
        statusEl.setAttribute("data-state", state);
        statusEl.textContent = msg;
      }

      form.addEventListener("submit", function (e) {
        e.preventDefault();

        // Validate all fields, focus the first invalid one.
        var firstBad = null;
        fields.forEach(function (input) {
          var msg = input.checkValidity() ? "" : fieldMessage(input);
          showError(input, msg);
          if (msg && !firstBad) firstBad = input;
        });
        if (firstBad) {
          setStatus("error", "Some fields need attention. Check the messages above.");
          firstBad.focus();
          return;
        }

        var key = form.querySelector("[name=access_key]");
        if (!key || !key.value || key.value === CONFIG.web3formsPlaceholder) {
          setStatus("error", "This form is not connected yet. Email sales@zeromiles.net.in instead.");
          return;
        }

        // Record what the visitor agreed to, and when.
        var stamp = form.querySelector("[name=consent_recorded_at]");
        if (stamp) stamp.value = new Date().toISOString();

        var data = {};
        new FormData(form).forEach(function (value, name) { data[name] = value; });

        submitBtn.disabled = true;
        submitBtn.textContent = "Sending";
        setStatus("pending", "Sending your request.");

        fetch(CONFIG.web3formsEndpoint, {
          method: "POST",
          headers: { "Content-Type": "application/json", Accept: "application/json" },
          body: JSON.stringify(data)
        })
          .then(function (res) { return res.json().then(function (json) { return { ok: res.ok, json: json }; }); })
          .then(function (result) {
            if (result.ok && result.json && result.json.success) {
              form.reset();
              setStatus("ok", form.getAttribute("data-success") || "Sent. We will reply by email.");
            } else {
              throw new Error((result.json && result.json.message) || "Request failed");
            }
          })
          .catch(function () {
            setStatus("error", "Your request was not sent. Check your connection and try again, or email sales@zeromiles.net.in.");
          })
          .then(function () {
            submitBtn.disabled = false;
            submitBtn.textContent = submitLabel;
          });
      });
    });
  }

  /* ------------------------------------------------------------------
     6. Helpers
     ------------------------------------------------------------------ */
  function initYear() {
    document.querySelectorAll("[data-year]").forEach(function (el) {
      el.textContent = String(new Date().getFullYear());
    });
  }

  function init() {
    initNav();
    initParallax();
    initMarquee();
    initConsent();
    initForms();
    initYear();
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
