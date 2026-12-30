/* 45b-core 0.4.1 - the shared behaviours that need a script. Served as
 * /assets/45b-ui.js, loaded with `defer`. No dependencies, no globals.
 * Authority: notes/45b-design/45b-design.md, "Shared behaviours" (HQ).
 *
 * 1. EXTERNAL LINKS (2026-12-15). A link to another origin opens in a new
 *    tab with rel=noopener, and gets .ext-mark (a small ↗, drawn by
 *    45b-base.css) when it has text to carry it. Links within the property
 *    (same origin) stay in the same tab. Left alone:
 *      - a link that already says where it opens (any target attribute)
 *        - it only gains the arrow if that target is _blank;
 *      - mailto:, tel:, javascript: and same-page links;
 *      - a link with data-same-tab, or inside an element with it;
 *      - the arrow only: a link whose text already ends in ↗, with no text
 *        (an icon or a logo), laid out as a column, that already draws an
 *        ::after of its own, or with data-no-mark.
 *    Links added later (Docsify, a script) are handled as they appear.
 *
 * 2. STICKY TABLE HEADERS. Sets --stickytop on <html> to the height of the
 *    page's sticky .site-head, again whenever it changes size, so a table
 *    header pins just under it. A property with another masthead sets
 *    --stickytop itself (learn: layout_foot.php).
 *
 * 3. IMAGE VIEWER (0.3.0). An image opts in with data-zoom, by sitting inside
 *    an element with data-zoom-images, or by being knowledgebase content
 *    (.markdown-section). It becomes focusable and opens full page on click,
 *    Enter or Space; a click outside the image, Esc, the close button or the
 *    browser's back closes it and returns focus to the image. data-zoom-src
 *    names a larger file to show; data-no-zoom, or a link or button around
 *    the image, keeps it out. Drawn by 45b-overlays.css.
 *
 * 4. THE 45B BADGE (0.3.0). The bare 45B logo at the bottom right, linking to
 *    https://45b.io in a new tab. Injected on every page unless <html> or
 *    <body> carries data-no-badge, or the page is framed. On a phone it sits
 *    after the footer instead of over the content (45b-overlays.css).
 *
 * 5. THE ACCOUNT MENU (0.3.4). In the site header, [data-site-acct]: its
 *    .site-acct-btn (the round picture) opens the [role=menu] beside it, a
 *    WAI-ARIA "menu button". Click, Enter, Space or ArrowDown open it on the
 *    first item, ArrowUp on the last; inside, the arrows, Home and End move,
 *    Esc closes and returns to the button, Tab closes. A click or tap outside
 *    closes it. Markup and look in 45b-header.css.
 *
 * 6. THE NAV MENU (0.3.9). In a bar with [data-site-menu]: sets .is-inline
 *    when the brand, the links (.site-menu-panel) and the account corner fit
 *    on one row, and otherwise leaves the links folded behind the menu
 *    button (.site-menu-btn), measured again on resize and once the fonts
 *    load. The button opens and closes the menu (.is-open, aria-expanded);
 *    Esc, a click outside, choosing a link, or focus leaving the bar closes
 *    it. Markup and look in 45b-header.css.
 *
 * 7. VIDEOS LET GO OF THE CONNECTION (0.4.1). Leaving a page, a browser may
 *    keep it whole for the Back button, with its video's download open but
 *    unread. Every page of a property shares one connection, whose allowance
 *    of unread data those downloads use up: after two or three calls the
 *    server may send nothing more, and pages and videos hang until the tab is
 *    closed. So a page being kept drops its videos' downloads, and on Back
 *    each returns to where it was, paused (a muted clip plays on).
 */
(function () {
  'use strict';
  var ARROW = '\u2197';
  var seen = window.WeakSet ? new WeakSet() : null;

  function mark(a) {
    if (seen) { if (seen.has(a)) return; seen.add(a); }
    var href = a.getAttribute('href');
    if (!href || href.charAt(0) === '#') return;
    var url;
    try { url = new URL(href, document.baseURI); } catch (e) { return; }
    if (url.protocol !== 'http:' && url.protocol !== 'https:') return;
    if (url.origin === location.origin) return;
    if (a.closest('[data-same-tab]')) return;

    var target = a.getAttribute('target');
    if (target === null) {
      a.setAttribute('target', '_blank');
      target = '_blank';
    }
    if (target !== '_blank') return;
    var rel = (a.getAttribute('rel') || '').split(/\s+/).filter(Boolean);
    if (rel.indexOf('noopener') < 0) { rel.push('noopener'); a.setAttribute('rel', rel.join(' ')); }

    var text = (a.textContent || '').trim();
    if (!text || text.slice(-1) === ARROW || a.closest('[data-no-mark]')) return;
    var cs = getComputedStyle(a);
    if (/flex|grid/.test(cs.display) && /column/.test(cs.flexDirection)) return;
    // A link that already draws something in ::after (learn's shining Apply
    // pill) keeps it: the arrow would replace it.
    var after = getComputedStyle(a, '::after').content;
    if (after && after !== 'none' && after !== 'normal') return;
    a.classList.add('ext-mark');
  }

  function scan(root) {
    if (root.nodeType !== 1) return;
    if (root.matches('a[href]')) mark(root);
    var list = root.querySelectorAll('a[href]');
    for (var i = 0; i < list.length; i++) mark(list[i]);
    if (root.matches('img')) zoomable(root);
    var imgs = root.querySelectorAll('img');
    for (var k = 0; k < imgs.length; k++) zoomable(imgs[k]);
  }

  // ---- 3. image viewer
  var ZOOM_SEL = 'img[data-zoom], [data-zoom-images] img, .markdown-section img';
  var view = null, opener = null, pushed = false;

  function zoomable(img) {
    if (img.classList.contains('zoomable')) return;
    if (!img.matches(ZOOM_SEL) || img.closest('[data-no-zoom], a, button, .zoom-view')) return;
    img.classList.add('zoomable');
    img.setAttribute('tabindex', '0');
    img.setAttribute('role', 'button');
    img.setAttribute('aria-haspopup', 'dialog');
    var alt = (img.getAttribute('alt') || '').trim();
    img.setAttribute('aria-label', (alt ? alt + ' - ' : '') + 'open the image full page');
  }

  function openView(img) {
    if (view) return;
    opener = img;
    var alt = (img.getAttribute('alt') || '').trim();
    view = document.createElement('figure');
    view.className = 'zoom-view';
    view.setAttribute('role', 'dialog');
    view.setAttribute('aria-modal', 'true');
    view.setAttribute('aria-label', alt || 'Image');
    var big = document.createElement('img');
    big.src = img.getAttribute('data-zoom-src') || img.currentSrc || img.src;
    big.alt = alt;
    var close = document.createElement('button');
    close.type = 'button';
    close.className = 'zoom-close';
    close.setAttribute('aria-label', 'Close the image');
    close.textContent = '\u00d7';
    view.appendChild(close);
    view.appendChild(big);
    if (alt) {
      var cap = document.createElement('figcaption');
      cap.textContent = alt;
      view.appendChild(cap);
    }
    view.addEventListener('click', function (e) {
      if (e.target === big || e.target.tagName === 'FIGCAPTION') return;
      dismiss();
    });
    document.documentElement.classList.add('zoom-open');
    document.body.appendChild(view);
    // Back closes it: one history entry, same URL, so hash routers (Docsify)
    // see no change.
    try { history.pushState({ zoom45b: true }, ''); pushed = true; } catch (e) { pushed = false; }
    close.focus();
  }

  function closeView() {
    if (!view) return;
    view.parentNode.removeChild(view);
    view = null;
    document.documentElement.classList.remove('zoom-open');
    if (opener && document.contains(opener)) opener.focus();
    opener = null;
  }

  function dismiss() {          // closed by the reader: undo our history entry
    if (!view) return;
    if (pushed) { pushed = false; history.back(); }   // popstate closes it
    else closeView();
  }

  function startViewer() {
    document.addEventListener('click', function (e) {
      var img = e.target.closest && e.target.closest('img.zoomable');
      if (img && !view) { e.preventDefault(); openView(img); }
    });
    document.addEventListener('keydown', function (e) {
      if (view) {
        if (e.key === 'Escape') { e.preventDefault(); dismiss(); }
        else if (e.key === 'Tab') {        // one control: focus stays on it
          e.preventDefault();
          var b = view.querySelector('.zoom-close'); if (b) b.focus();
        }
        return;
      }
      var t = e.target;
      if ((e.key === 'Enter' || e.key === ' ') && t && t.classList && t.classList.contains('zoomable')) {
        e.preventDefault(); openView(t);
      }
    });
    window.addEventListener('popstate', function () {
      if (view) { pushed = false; closeView(); }
    });
  }

  // ---- 4. the 45B badge: the bare logo (notes/45b-design/logos/45b-logo-on-dark.svg)
  var LOGO = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2111 726" aria-hidden="true" focusable="false">'
    + '<path fill="#fff" d="M457.76,471.23 L305.88,471.23 C235.43,509.82 181.61,553.01 145.15,599.75 L458.12,599.75 L458.12,726.14 L612.84,726.14 L612.84,599.75 L708.78,599.75 L708.78,471.23 L612.48,471.23 L612.48,355.46 C556.9,369.98 505.21,386.26 457.76,403.26 L457.76,471.24 L457.76,471.24 L457.76,471.23 Z"/>'
    + '<path fill="#868787" d="M173.11,471.23 L172.76,471.23 L458.12,161.09 L458.12,326.43 C508.04,309.08 559.73,293.86 612.84,280.4 L612.84,0.01 L409.27,0.01 L0,446.45 L0,600.1 L57.35,600.1 L70.45,580.27 C96.3,539.91 131.35,503.8 173.12,471.23 L173.12,471.23 L173.11,471.23 Z"/>'
    + '<path fill="#fff" d="M760.46,321.83 L760.46,423.44 L1078.39,423.44 C1136.1,423.44 1168.67,426.63 1182.83,433.35 C1209.03,445.39 1226.38,476.9 1226.38,511.59 C1226.38,542.04 1214.34,567.17 1191.68,581.34 C1175.39,591.25 1130.79,597.63 1078.39,597.63 L760.46,597.63 L760.46,726.15 L1078.39,726.15 C1178.58,726.15 1234.17,718.36 1279.84,697.83 C1354.9,662.07 1396.32,594.45 1396.32,504.17 C1396.32,432.3 1369.06,372.47 1320.2,334.23 C1283.03,305.91 1235.23,294.93 1144.95,294.93 L915.53,294.93 C892.52,298.47 869.5,302.01 846.49,305.91 C816.75,310.87 788.07,316.18 760.46,321.84 L760.46,321.84 L760.46,321.83 Z"/>'
    + '<path fill="#868787" d="M915.18,128.52 L1357.02,128.52 L1357.02,0 L760.46,0 L760.46,247.47 C812.5,237.2 864.19,228.71 915.18,221.27 L915.18,128.51 L915.18,128.51 L915.18,128.52 Z"/>'
    + '<path fill="#fff" d="M2100.86,250.31 L1929.86,250.31 C1924.2,262.35 1915.7,272.97 1905.79,281.11 C1887.38,295.27 1872.16,298.46 1828.61,298.46 L1618.66,298.46 L1618.66,250.31 L1463.94,250.31 L1463.94,726.14 L1865.78,726.14 C1935.53,726.14 1980.14,720.83 2009.52,707.73 C2073.6,679.41 2110.78,617.45 2110.78,533.54 C2110.78,449.63 2075.02,395.11 2005.28,363.6 C2049.18,344.48 2084.59,301.29 2100.87,250.31 L2100.87,250.31 L2100.86,250.31 Z M1906.85,579.21 C1888.44,593.37 1873.22,596.56 1828.61,596.56 L1618.66,596.56 L1618.66,427.68 L1832.15,427.68 C1873.57,427.68 1890.92,430.87 1909.33,442.9 C1928.8,456 1940.84,478.66 1940.84,506.98 C1940.49,535.66 1927.39,562.92 1906.85,579.2 L1906.85,579.2 L1906.85,579.21 Z"/>'
    + '<path fill="#868787" d="M1618.3,129.58 L1831.79,129.58 C1873.21,129.58 1889.5,132.77 1907.91,144.8 C1919.59,152.59 1928.44,163.92 1933.76,177.73 L2110.07,177.73 C2105.82,110.82 2069,49.57 2014.83,21.95 C1985.44,7.79 1939.77,0.35 1874.28,0.35 L1463.95,0.35 L1463.95,178.08 L1618.67,178.08 L1618.32,129.58 L1618.32,129.58 L1618.3,129.58 Z"/>'
    + '</svg>';

  function badge() {
    var de = document.documentElement, b = document.body;
    if (de.hasAttribute('data-no-badge') || b.hasAttribute('data-no-badge')) return;
    if (window.top !== window.self) return;             // framed: the host page has its own
    if (location.hostname === '45b.io' || location.hostname === 'www.45b.io') return;
    if (document.querySelector('.b45-badge')) return;
    var wrap = document.createElement('div');
    wrap.className = 'b45-badge-wrap';
    var a = document.createElement('a');
    a.className = 'b45-badge';
    a.href = 'https://45b.io';
    a.target = '_blank';
    a.rel = 'noopener';
    a.setAttribute('aria-label', '45B - Cardano Enablement, 45b.io (opens in a new tab)');
    a.setAttribute('data-no-mark', '');
    a.innerHTML = LOGO;
    wrap.appendChild(a);
    b.appendChild(wrap);
  }

  function stickyTop() {
    var head = document.querySelector('.site-head');
    if (!head || getComputedStyle(head).position !== 'sticky') return;
    var set = function () {
      document.documentElement.style.setProperty('--stickytop', head.offsetHeight + 'px');
    };
    set();
    if (window.ResizeObserver) new ResizeObserver(set).observe(head);
    else window.addEventListener('resize', set);
  }

  function accountMenu() {
    var root = document.querySelector('[data-site-acct]');
    if (!root) return;
    var btn = root.querySelector('.site-acct-btn');
    var menu = root.querySelector('[role="menu"]');
    if (!btn || !menu) return;
    var items = function () { return Array.prototype.slice.call(menu.querySelectorAll('[role="menuitem"]')); };
    var isOpen = function () { return btn.getAttribute('aria-expanded') === 'true'; };
    var open = function (at) {
      menu.hidden = false;
      btn.setAttribute('aria-expanded', 'true');
      var list = items();
      if (list.length) list[at === 'last' ? list.length - 1 : 0].focus();
    };
    var close = function (focusBtn) {
      if (!isOpen()) return;
      menu.hidden = true;
      btn.setAttribute('aria-expanded', 'false');
      if (focusBtn) btn.focus();
    };
    btn.addEventListener('click', function () { if (isOpen()) close(false); else open('first'); });
    btn.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowDown' || e.key === 'Enter' || e.key === ' ') { e.preventDefault(); open('first'); }
      else if (e.key === 'ArrowUp') { e.preventDefault(); open('last'); }
    });
    menu.addEventListener('keydown', function (e) {
      var list = items(), i = list.indexOf(document.activeElement);
      if (!list.length) return;
      if (e.key === 'Escape') { e.preventDefault(); close(true); }
      else if (e.key === 'ArrowDown') { e.preventDefault(); list[(i + 1) % list.length].focus(); }
      else if (e.key === 'ArrowUp') { e.preventDefault(); list[(i - 1 + list.length) % list.length].focus(); }
      else if (e.key === 'Home') { e.preventDefault(); list[0].focus(); }
      else if (e.key === 'End') { e.preventDefault(); list[list.length - 1].focus(); }
      else if (e.key === 'Tab') { close(false); }
    });
    document.addEventListener('click', function (e) { if (isOpen() && !root.contains(e.target)) close(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && isOpen()) close(true); });
  }

  function siteMenu() {
    document.documentElement.classList.add('site-menu-js');
    var bars = document.querySelectorAll('[data-site-menu]');
    Array.prototype.forEach.call(bars, function (bar) {
      var panel = bar.querySelector('.site-menu-panel');
      var btn = bar.querySelector('.site-menu-btn');
      if (!panel || !btn) return;
      var isOpen = function () { return bar.classList.contains('is-open'); };
      var open = function () { bar.classList.add('is-open'); btn.setAttribute('aria-expanded', 'true'); };
      var close = function (focusBtn) {
        if (!isOpen()) return;
        bar.classList.remove('is-open');
        btn.setAttribute('aria-expanded', 'false');
        if (focusBtn) btn.focus();
      };
      // Does the bar hold everything on one row? Laid out inline, every
      // child in the flow must start above the bottom of the shortest one,
      // and nothing may overflow sideways.
      var fits = function () {
        var kids = Array.prototype.filter.call(bar.children, function (k) {
          if (!k.getClientRects().length) return false;
          var p = getComputedStyle(k).position;
          return p !== 'absolute' && p !== 'fixed';
        });
        if (kids.length < 2) return true;
        var rects = kids.map(function (k) { return k.getBoundingClientRect(); });
        var minBottom = Math.min.apply(null, rects.map(function (r) { return r.bottom; }));
        for (var i = 0; i < rects.length; i++) if (rects[i].top >= minBottom - 1) return false;
        var squeezed = bar.querySelector('.site-acct-as');   // the corner's name cut short
        if (squeezed && squeezed.scrollWidth > squeezed.clientWidth + 1) return false;
        return bar.scrollWidth <= bar.clientWidth + 1 && panel.scrollWidth <= panel.clientWidth + 1;
      };
      var fit = function () {
        if (!bar.getClientRects().length) return;
        var wasInline = bar.classList.contains('is-inline');
        bar.classList.add('is-inline');
        if (fits()) { if (!wasInline) close(false); return; }
        bar.classList.remove('is-inline');
      };
      var queued = false;
      var refit = function () {
        if (queued) return;
        queued = true;
        requestAnimationFrame(function () { queued = false; fit(); });
      };
      fit();
      window.addEventListener('resize', refit);
      window.addEventListener('load', refit);
      if (document.fonts && document.fonts.ready) document.fonts.ready.then(refit);

      btn.addEventListener('click', function () { if (isOpen()) close(false); else open(); });
      panel.addEventListener('click', function (e) {
        if (e.target.closest && e.target.closest('a[href]')) close(false);
      });
      document.addEventListener('click', function (e) {
        if (isOpen() && !panel.contains(e.target) && !btn.contains(e.target)) close(false);
      });
      document.addEventListener('keydown', function (e) {
        if (e.key === 'Escape' && isOpen() && !bar.classList.contains('is-inline')) close(true);
      });
      bar.addEventListener('focusout', function (e) {
        if (isOpen() && e.relatedTarget && !panel.contains(e.relatedTarget) && e.relatedTarget !== btn) close(false);
      });
    });
  }

  /* ---- 7. videos let go of the connection ---- */
  var parked = [];
  window.addEventListener('pagehide', function (e) {
    if (!e.persisted) return;                   // the page is going for good, and its downloads with it
    [].forEach.call(document.querySelectorAll('video'), function (v) {
      if (v.readyState === 0 && v.networkState !== 2) return;       // nothing was loading
      // The file is named on the video itself or on <source>s inside it.
      var from = [v].concat([].slice.call(v.querySelectorAll('source')))
        .filter(function (el) { return el.hasAttribute('src'); })
        .map(function (el) { return { el: el, src: el.getAttribute('src') }; });
      if (!from.length) return;
      parked.push({ v: v, from: from, at: v.currentTime,
                    rate: v.playbackRate, on: v.muted && !v.paused });
      v.pause();
      from.forEach(function (f) { f.el.removeAttribute('src'); });
      v.load();                                 // this is what cancels the download
    });
  });
  window.addEventListener('pageshow', function (e) {
    if (!e.persisted) return;
    parked.splice(0).forEach(function (p) {
      var v = p.v;
      if (v.hasAttribute('src')) return;        // the page's own script already gave it one
      v.addEventListener('loadedmetadata', function () {
        v.currentTime = p.at;
        v.playbackRate = p.rate;
      }, { once: true });
      if (v.preload === 'none') v.preload = 'metadata';
      p.from.forEach(function (f) { f.el.setAttribute('src', f.src); });
      v.load();
      if (p.on) { var r = v.play(); if (r && r.catch) r.catch(function () {}); }
    });
  });

  function start() {
    scan(document.body);
    if (window.MutationObserver) {
      new MutationObserver(function (records) {
        for (var i = 0; i < records.length; i++) {
          var added = records[i].addedNodes;
          for (var j = 0; j < added.length; j++) scan(added[j]);
        }
      }).observe(document.body, { childList: true, subtree: true });
    }
    stickyTop();
    startViewer();
    badge();
    accountMenu();
    siteMenu();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();
})();
