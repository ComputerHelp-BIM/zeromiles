/*!
 * ZeroMiles website script
 * Version 4.1.0 (see CHANGELOG.md)
 *
 * No dependencies. Every feature is progressive: without this file the
 * site stays readable, all links work and videos show their poster frame.
 *
 *   1. Header: solid-on-scroll, mobile menu, mega menu
 *   2. Background videos: play/pause control, pause when off screen
 *   3. Parallax
 *   4. Name strips (marquee) pause control
 *   4b. Hero reel caption, space tiles and space-row videos
 *   4c. Scroll reveals, counters, hide-on-scroll header
 *   5. Consent banner + consent-gated Vercel Web Analytics
 *   6. Forms (Web3Forms)
 *   7. Helpers
 */
(function () {
  "use strict";

  var CONFIG = {
    consentKey: "zm-consent",
    consentVersion: "2.0.0",          // bump when the Cookie Policy changes materially
    analyticsSrc: "/_vercel/insights/script.js",
    web3formsEndpoint: "https://api.web3forms.com/submit",
    web3formsPlaceholder: "YOUR_WEB3FORMS_ACCESS_KEY",
    desktopQuery: "(min-width: 1101px)",
    hoverOpenDelay: 120,
    hoverCloseDelay: 220
  };

  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var desktop = window.matchMedia(CONFIG.desktopQuery);

  /* ------------------------------------------------------------------
     1. Header
     ------------------------------------------------------------------ */
  function initHeader() {
    var header = document.querySelector(".site-header");
    if (!header) return;

    // 1a. Overlay header on the home page turns solid after scrolling.
    if (document.body.classList.contains("has-overlay-header")) {
      var onScroll = function () { header.classList.toggle("is-solid", window.scrollY > 40); };
      window.addEventListener("scroll", onScroll, { passive: true });
      onScroll();
    }

    var nav = document.getElementById("site-nav");
    var toggle = document.querySelector("[data-nav-toggle]");
    var triggers = Array.prototype.slice.call(document.querySelectorAll("[data-mega]"));
    var openTimer = null;
    var closeTimer = null;

    function panelFor(btn) { return document.getElementById(btn.getAttribute("aria-controls")); }

    function closeAll(except) {
      triggers.forEach(function (btn) {
        if (btn === except) return;
        btn.setAttribute("aria-expanded", "false");
        panelFor(btn).hidden = true;
      });
      updateHeaderState();
    }

    function setPanel(btn, open) {
      if (open) closeAll(btn);
      btn.setAttribute("aria-expanded", String(open));
      panelFor(btn).hidden = !open;
      updateHeaderState();
    }

    function updateHeaderState() {
      var anyOpen = triggers.some(function (b) { return b.getAttribute("aria-expanded") === "true"; });
      var mobileOpen = toggle && toggle.getAttribute("aria-expanded") === "true";
      header.classList.toggle("is-open", anyOpen || mobileOpen);
    }

    // 1b. Mega menu: click or Enter/Space toggles; hover opens on desktop.
    triggers.forEach(function (btn) {
      var item = btn.parentElement;
      btn.addEventListener("click", function () {
        setPanel(btn, btn.getAttribute("aria-expanded") !== "true");
      });
      item.addEventListener("mouseenter", function () {
        if (!desktop.matches) return;
        clearTimeout(closeTimer);
        clearTimeout(openTimer);
        openTimer = setTimeout(function () { setPanel(btn, true); }, CONFIG.hoverOpenDelay);
      });
      item.addEventListener("mouseleave", function () {
        if (!desktop.matches) return;
        clearTimeout(openTimer);
        closeTimer = setTimeout(function () { setPanel(btn, false); }, CONFIG.hoverCloseDelay);
      });
    });

    // Close when focus or a click leaves the header.
    document.addEventListener("click", function (e) {
      if (!header.contains(e.target)) closeAll();
    });
    header.addEventListener("focusout", function (e) {
      if (desktop.matches && e.relatedTarget && !header.contains(e.relatedTarget)) closeAll();
    });

    // 1c. Mobile menu.
    function setMobile(open) {
      if (!toggle || !nav) return;
      toggle.setAttribute("aria-expanded", String(open));
      toggle.querySelector("[data-nav-label]").textContent = open ? "Close" : "Menu";
      nav.hidden = !open;
      document.body.classList.toggle("menu-open", open && !desktop.matches);
      if (!open) closeAll();
      updateHeaderState();
    }
    if (toggle && nav) {
      setMobile(false);
      toggle.addEventListener("click", function () {
        setMobile(toggle.getAttribute("aria-expanded") !== "true");
      });
      desktop.addEventListener("change", function () { setMobile(false); });
    }

    // 1d. Escape closes the innermost open thing and returns focus.
    document.addEventListener("keydown", function (e) {
      if (e.key !== "Escape") return;
      var open = triggers.filter(function (b) { return b.getAttribute("aria-expanded") === "true"; })[0];
      if (open) {
        setPanel(open, false);
        open.focus();
      } else if (toggle && toggle.getAttribute("aria-expanded") === "true") {
        setMobile(false);
        toggle.focus();
      }
    });
  }

  /* ------------------------------------------------------------------
     2. Background videos
     - Muted, looping, decorative (aria-hidden), with a visible pause
       button (WCAG 2.2.2).
     - Start paused if the device asks for reduced motion.
     - Pause automatically while off screen to save battery and data.
     ------------------------------------------------------------------ */
  function initVideos() {
    var videos = Array.prototype.slice.call(document.querySelectorAll("video[data-bg-video]"));
    if (!videos.length) return;

    videos.forEach(function (video) {
      var btn = document.querySelector('[data-video-toggle="' + video.id + '"]');
      var userPaused = reduceMotion;
      var onScreen = false;

      function label(paused) {
        if (!btn) return;
        btn.setAttribute("aria-pressed", String(paused));
        btn.querySelector("[data-video-label]").textContent = paused ? "Play background video" : "Pause background video";
      }

      function sync() {
        if (!userPaused && onScreen) {
          var p = video.play();
          if (p && p.catch) p.catch(function () { /* autoplay blocked: poster stays */ });
        } else {
          video.pause();
        }
      }

      label(userPaused);
      if (btn) {
        btn.addEventListener("click", function () {
          userPaused = !userPaused;
          label(userPaused);
          sync();
        });
      }

      if ("IntersectionObserver" in window) {
        new IntersectionObserver(function (entries) {
          onScreen = entries[0].isIntersecting;
          sync();
        }, { threshold: 0.05 }).observe(video);
      } else {
        onScreen = true;
        sync();
      }
    });
  }

  /* ------------------------------------------------------------------
     3. Parallax
     Elements with data-parallax="0.2" lag behind the scroll by that
     factor, measured from the centre of the viewport. Only elements on
     screen are updated, batched into one animation frame.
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
        var offset = (vh / 2 - (rect.top + rect.height / 2)) * speed;
        // Media inside a frame has 8% overscan; clamp so edges never show.
        var limit = parseFloat(el.getAttribute("data-parallax-limit"));
        if (!isNaN(limit)) {
          var max = rect.height * limit;
          offset = Math.max(-max, Math.min(max, offset));
        }
        el.style.transform = "translate3d(0," + offset.toFixed(1) + "px,0)";
      });
    }

    function request() {
      if (!ticking) {
        ticking = true;
        window.requestAnimationFrame(update);
      }
    }

    if ("IntersectionObserver" in window) {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          var child = entry.target.__parallaxChild;
          if (entry.isIntersecting) visible.add(child);
          else visible.delete(child);
        });
        request();
      }, { rootMargin: "25% 0px" });
      items.forEach(function (el) {
        var host = el.parentElement || el;
        host.__parallaxChild = el;
        io.observe(host);
      });
    } else {
      items.forEach(function (el) { visible.add(el); });
    }

    window.addEventListener("scroll", request, { passive: true });
    window.addEventListener("resize", request);
    request();
  }

  /* ------------------------------------------------------------------
     4. Name strips
     ------------------------------------------------------------------ */
  function initMarquee() {
    document.querySelectorAll("[data-marquee]").forEach(function (root) {
      var btn = root.querySelector("[data-marquee-toggle]");
      if (!btn) return;
      var what = btn.getAttribute("data-what") || "list";
      function setPaused(paused) {
        root.classList.toggle("is-paused", paused);
        btn.setAttribute("aria-pressed", String(paused));
        btn.textContent = (paused ? "Play " : "Pause ") + what;
      }
      setPaused(reduceMotion);
      btn.addEventListener("click", function () { setPaused(!root.classList.contains("is-paused")); });
    });
  }

  /* ------------------------------------------------------------------
     4b. Meeting-space videos
     ------------------------------------------------------------------ */

  // Load a lazily declared <source data-src> the first time it is needed.
  function ensureSource(video) {
    var source = video.querySelector("source[data-src]");
    if (source) {
      source.src = source.getAttribute("data-src");
      source.removeAttribute("data-src");
      video.load();
    }
  }

  function tryPlay(video) {
    var p = video.play();
    if (p && p.catch) p.catch(function () { /* blocked: poster stays */ });
  }

  // Hero reel: caption shows which space the video is on.
  // data-chapters="0|Small meeting space;3.40|Huddle room;..."
  function initReel() {
    var video = document.querySelector("video[data-chapters]");
    if (!video) return;
    var label = document.querySelector("[data-reel-label]");
    var count = document.querySelector("[data-reel-count]");
    var bar = document.querySelector("[data-reel-bar]");
    var chapters = video.getAttribute("data-chapters").split(";").map(function (c) {
      var parts = c.split("|");
      return { t: parseFloat(parts[0]), name: parts[1] };
    });
    var total = String(chapters.length).padStart(2, "0");
    var current = -1;

    video.addEventListener("timeupdate", function () {
      var t = video.currentTime;
      var i = 0;
      for (var k = 0; k < chapters.length; k++) if (t >= chapters[k].t) i = k;
      var start = chapters[i].t;
      var end = i + 1 < chapters.length ? chapters[i + 1].t : (video.duration || start + 4);
      if (bar) bar.style.transform = "scaleX(" + Math.min(1, Math.max(0, (t - start) / (end - start))).toFixed(3) + ")";
      if (i === current) return;
      current = i;
      if (label) label.textContent = chapters[i].name;
      if (count) count.textContent = String(i + 1).padStart(2, "0") + " / " + total;
    });
  }

  // Home tiles: video plays while the pointer is over the tile or it has
  // keyboard focus. Touch screens and reduced-motion visitors see the poster.
  function initTileVideos() {
    var canHover = window.matchMedia("(hover: hover) and (pointer: fine)").matches;
    if (!canHover || reduceMotion) return;
    document.querySelectorAll("[data-space]").forEach(function (tile) {
      var video = tile.querySelector("video[data-tile-video]");
      if (!video) return;
      function start() { ensureSource(video); tryPlay(video); }
      function stop() { video.pause(); }
      tile.addEventListener("mouseenter", start);
      tile.addEventListener("mouseleave", stop);
      tile.addEventListener("focus", start);
      tile.addEventListener("blur", stop);
    });
  }

  // Spaces page: the row in view plays; one button pauses them all.
  function initRowVideos() {
    var videos = Array.prototype.slice.call(document.querySelectorAll("video[data-row-video]"));
    if (!videos.length) return;
    var btn = document.querySelector("[data-row-videos-toggle]");
    var paused = reduceMotion;
    var inView = new Set();

    function sync() {
      videos.forEach(function (v) {
        if (!paused && inView.has(v)) { ensureSource(v); tryPlay(v); }
        else v.pause();
      });
    }
    function label() {
      if (!btn) return;
      btn.setAttribute("aria-pressed", String(paused));
      btn.textContent = paused ? "Play videos" : "Pause videos";
    }
    label();
    if (btn) btn.addEventListener("click", function () { paused = !paused; label(); sync(); });

    if (!("IntersectionObserver" in window)) return;
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) inView.add(e.target); else inView.delete(e.target);
      });
      sync();
    }, { threshold: 0.5 });
    videos.forEach(function (v) { io.observe(v); });
  }

  /* ------------------------------------------------------------------
     4c. Motion: scroll reveals, counters, hide-on-scroll header.
     Nothing here runs for reduced-motion visitors. Content that is
     already on screen when the page loads is never hidden.
     ------------------------------------------------------------------ */
  var REVEAL = [
    [".frame, .card, .post__img, .space", "rv--wipe"],
    [".head-row h2, .dbm h3, .space-row h2, .help h2, .band h2, .visualise h2, .partner-cat h2, .intro h2", "rv--rise"],
    [".logo-grid li", "rv--cell"]
  ];

  function initReveal() {
    if (reduceMotion || !("IntersectionObserver" in window)) return;
    var fold = window.innerHeight * 0.92;
    var targets = [];

    REVEAL.forEach(function (pair) {
      document.querySelectorAll(pair[0]).forEach(function (el) {
        if (el.closest(".mega, .site-nav .mega, .marquee__viewport")) return;
        if (el.getBoundingClientRect().top < fold) return;
        el.classList.add("rv", pair[1]);
        // Stagger siblings in a grid or list, up to six steps
        var item = el.closest("li") || el;
        var parent = item.parentElement;
        if (parent) {
          var idx = Array.prototype.indexOf.call(parent.children, item);
          if (idx > 0) el.style.setProperty("--rv-delay", (idx % 6) * 80 + "ms");
        }
        targets.push(el);
      });
    });
    document.querySelectorAll(".dbm__item").forEach(function (el) {
      if (el.getBoundingClientRect().top >= fold) { el.classList.add("rv-pending"); targets.push(el); }
    });

    // A fully clipped element never counts as visible, so each target is
    // watched through its parent, which is never clipped.
    var watch = new Map();
    targets.forEach(function (el) {
      var host = el.classList.contains("rv") ? el.parentElement : el;
      if (!watch.has(host)) watch.set(host, []);
      watch.get(host).push(el);
    });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        watch.get(e.target).forEach(function (el) {
          el.classList.add("rv-in");
          el.classList.remove("rv-pending");
        });
        io.unobserve(e.target);
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0 });
    watch.forEach(function (_, host) { io.observe(host); });
  }

  // Figures such as "1000+" count up once when they come into view.
  function initCounters() {
    if (reduceMotion || !("IntersectionObserver" in window)) return;
    var els = Array.prototype.filter.call(document.querySelectorAll(".figures dd"), function (el) {
      var m = el.textContent.trim().match(/^(\d+)(\+?)$/);
      if (!m) return false;
      return m[2] === "+" || m[1].length < 4;   // skip years such as 2016
    });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        io.unobserve(e.target);
        var el = e.target;
        var m = el.textContent.trim().match(/^(\d+)(\+?)$/);
        var end = parseInt(m[1], 10), suffix = m[2], t0 = null, dur = 1400;
        function step(t) {
          if (t0 === null) t0 = t;
          var k = Math.min(1, (t - t0) / dur);
          var eased = 1 - Math.pow(1 - k, 3);
          el.textContent = Math.round(end * eased) + suffix;
          if (k < 1) window.requestAnimationFrame(step);
        }
        window.requestAnimationFrame(step);
      });
    }, { threshold: 0.6 });
    els.forEach(function (el) { io.observe(el); });
  }

  function initHideHeader() {
    var header = document.querySelector(".site-header");
    if (!header) return;
    var lastY = window.scrollY, ticking = false;
    function update() {
      ticking = false;
      var y = window.scrollY;
      var busy = header.classList.contains("is-open") || document.body.classList.contains("menu-open") || header.contains(document.activeElement);
      var hide = !busy && y > 320 && y > lastY + 4;
      var show = busy || y < lastY - 4 || y <= 320;
      if (hide) { header.classList.add("is-hidden"); document.body.classList.add("header-hidden"); }
      else if (show) { header.classList.remove("is-hidden"); document.body.classList.remove("header-hidden"); }
      if (Math.abs(y - lastY) > 4) lastY = y;
    }
    window.addEventListener("scroll", function () {
      if (!ticking) { ticking = true; window.requestAnimationFrame(update); }
    }, { passive: true });
    header.addEventListener("focusin", function () { header.classList.remove("is-hidden"); document.body.classList.remove("header-hidden"); });
  }

  /* ------------------------------------------------------------------
     5. Consent banner + analytics
     ------------------------------------------------------------------ */
  function readConsent() {
    try {
      var raw = window.localStorage.getItem(CONFIG.consentKey);
      if (!raw) return null;
      var data = JSON.parse(raw);
      return data.version === CONFIG.consentVersion ? data : null;
    } catch (e) {
      return null;
    }
  }

  function writeConsent(analytics) {
    var data = { version: CONFIG.consentVersion, analytics: analytics, date: new Date().toISOString() };
    try { window.localStorage.setItem(CONFIG.consentKey, JSON.stringify(data)); } catch (e) { /* storage blocked */ }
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
    var statusEls = document.querySelectorAll("[data-consent-status]");

    function renderStatus(choice) {
      statusEls.forEach(function (el) {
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

    var returnFocus = null;
    banner.addEventListener("click", function (e) {
      var btn = e.target.closest("[data-consent]");
      if (!btn) return;
      var accepted = btn.getAttribute("data-consent") === "accept";
      renderStatus(writeConsent(accepted));
      banner.hidden = true;
      if (accepted) loadAnalytics();
      else if (analyticsLoaded) { window.location.reload(); return; }
      if (returnFocus) returnFocus.focus();
    });

    document.querySelectorAll("[data-cookie-settings]").forEach(function (el) {
      el.addEventListener("click", function () {
        returnFocus = el;
        banner.hidden = false;
        banner.querySelector("button").focus();
      });
    });
  }

  /* ------------------------------------------------------------------
     6. Forms (Web3Forms)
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

  function prefillFromQuery(form) {
    // /request-demo?topic=contact-centre preselects the matching option.
    var topic = new URLSearchParams(window.location.search).get("topic");
    var select = form.querySelector("select[data-prefill]");
    if (!topic || !select) return;
    Array.prototype.forEach.call(select.options, function (o) {
      if (o.getAttribute("data-key") === topic) select.value = o.value;
    });
  }

  function initForms() {
    document.querySelectorAll("form[data-web3form]").forEach(function (form) {
      var statusEl = form.querySelector("[data-form-status]");
      var submitBtn = form.querySelector("[type=submit]");
      var submitLabel = submitBtn.textContent;
      var fields = form.querySelectorAll("input:not([type=hidden]):not(.trap), select, textarea");

      form.setAttribute("novalidate", "");
      prefillFromQuery(form);

      fields.forEach(function (input) {
        ["blur", "change"].forEach(function (evt) {
          input.addEventListener(evt, function () {
            if (input.getAttribute("aria-invalid") === "true") showError(input, fieldMessage(input));
          });
        });
      });

      function setStatus(state, msg) {
        statusEl.setAttribute("data-state", state);
        statusEl.textContent = msg;
      }

      form.addEventListener("submit", function (e) {
        e.preventDefault();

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
          .then(function (r) {
            if (r.ok && r.json && r.json.success) {
              form.reset();
              setStatus("ok", form.getAttribute("data-success") || "Sent. We will reply by email.");
            } else {
              throw new Error((r.json && r.json.message) || "Request failed");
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
     7. Helpers
     ------------------------------------------------------------------ */
  function initYear() {
    document.querySelectorAll("[data-year]").forEach(function (el) { el.textContent = String(new Date().getFullYear()); });
  }

  function init() {
    initHeader();
    initVideos();
    initParallax();
    initMarquee();
    initReel();
    initTileVideos();
    initRowVideos();
    initReveal();
    initCounters();
    initHideHeader();
    initConsent();
    initForms();
    initYear();
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
