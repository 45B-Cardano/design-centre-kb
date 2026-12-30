/* 45b-core 0.3.0 - page/kb.js. Properties carry a vendored copy of this file:
   edit it in 45b-core/, bump the version, then run 45b-core/bin/vendor.sh. */
/* learn.45b.io/pages - the knowledgebase's own Docsify plugins.
 *
 * Four of them, all small, all running in `doneEach` over the rendered page:
 *
 *   1. ```quiz    fenced blocks become interactive exercises.  MOCKS - see below
 *   2. ```diagram fenced blocks become interactive inline SVG
 *   3. draft blockquotes get their banner styling, in every language
 *   4. the language menu is kept in step with the route
 *
 * WHY THE QUIZZES ARE MOCKS AND SAY SO ON THEIR FACE.
 * The stack decision of 2026-09-14 put H5P out of MVP scope, and it is still
 * out: real H5P is an authoring tool, a content-type library and a player, and
 * adopting it is a project rather than a script tag. What Lucas asked for on
 * 2026-09-17 was mocks - the shape of the interaction, so the knowledgebase can
 * be looked at and judged. So these are hand-rolled, they keep no score, they
 * report nothing to anybody, and each one is labelled `mock` in the corner. The
 * day real H5P arrives, the markdown does not have to change: the fenced block
 * is the content, and this file is the player.
 *
 * NOTHING HERE READS THE CORPUS. Every quiz and every diagram is hand-authored
 * data living in the .md file beside the prose. That is the rule /pages exists
 * under - a client-side renderer ships every byte it can show and can hold no
 * depth cap, so nothing derived from the recordings may be served from here.
 * The diagrams are OURS, redrawn from what a session taught; lifting real
 * stills out of the recordings is M5 and stays behind PHP.
 *
 * NO STATE LEAVES THE BROWSER. No localStorage, no fetch, no analytics. A
 * learner answering a quiz here is answering it to themselves.
 */
(function () {
  'use strict';

  /* ------------------------------------------------------------ utilities */

  /** Text into a DOM node, never innerHTML: this content is authored, but the
   *  habit is what keeps an authored file from becoming an injection point. */
  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) { n.className = cls; }
    if (text != null) { n.textContent = String(text); }
    return n;
  }

  function svgEl(tag, attrs) {
    var n = document.createElementNS('http://www.w3.org/2000/svg', tag);
    for (var k in attrs) {
      if (Object.prototype.hasOwnProperty.call(attrs, k)) {
        n.setAttribute(k, String(attrs[k]));
      }
    }
    return n;
  }

  /** Read a fenced block's JSON. A malformed one leaves the page alone and says
   *  so in the console rather than replacing prose with an error box: a broken
   *  exercise must never eat the paragraph above it. */
  function readSpec(pre, kind) {
    var code = pre.querySelector('code');
    if (!code) { return null; }
    try {
      return JSON.parse(code.textContent);
    } catch (e) {
      console.warn('[kb] malformed ' + kind + ' block, left as source:', e.message);
      return null;
    }
  }

  function replace(pre, node) {
    pre.parentNode.replaceChild(node, pre);
  }

  /** Fisher-Yates. Options are shuffled per render so the right answer is not
   *  always in the position the author happened to type it in. */
  function shuffle(a) {
    var out = a.slice();
    for (var i = out.length - 1; i > 0; i--) {
      var j = Math.floor(Math.random() * (i + 1));
      var t = out[i]; out[i] = out[j]; out[j] = t;
    }
    return out;
  }

  /* ---------------------------------------------------------------- quizzes
   *
   * Three kinds, chosen because they are the three the workshops actually use:
   *
   *   choice  one right answer out of several          {"kind":"choice"}
   *   multi   several right answers, checked together  {"kind":"multi"}
   *   match   pair a term with its meaning             {"kind":"match"}
   *
   * Every one carries `why`, and the explanation is shown whether the learner
   * was right or wrong. A quiz that only explains itself to people who got it
   * wrong teaches the ones who guessed nothing at all.
   */

  var LABEL = {
    mock: 'mock', again: 'Try again',
    right: 'Right.', wrong: 'Not quite.',
    choice: 'Pick one', multi: 'Pick every one that applies', match: 'Match the pairs',
    check: 'Check', done: 'All matched.',
  };

  function buildQuiz(spec) {
    var wrap = el('div', 'kbquiz');
    wrap.setAttribute('role', 'group');

    var kindRow = el('div', 'kbquiz-kind');
    kindRow.appendChild(el('span', null, LABEL[spec.kind] || LABEL.choice));
    kindRow.appendChild(el('span', 'kbquiz-mock', LABEL.mock));
    wrap.appendChild(kindRow);

    wrap.appendChild(el('p', 'kbquiz-q', spec.q || ''));

    if (spec.kind === 'match') {
      buildMatch(wrap, spec);
    } else {
      buildChoice(wrap, spec);
    }
    return wrap;
  }

  function explain(wrap, ok, spec) {
    var old = wrap.querySelector('.kbquiz-why');
    if (old) { old.remove(); }
    var why = el('div', 'kbquiz-why');
    why.appendChild(el('b', null, ok ? LABEL.right : LABEL.wrong));
    if (spec.why) { why.appendChild(document.createTextNode(' ' + spec.why)); }
    wrap.appendChild(why);

    var again = el('button', 'kbquiz-again', LABEL.again);
    again.type = 'button';
    again.addEventListener('click', function () {
      var fresh = buildQuiz(spec);
      wrap.parentNode.replaceChild(fresh, wrap);
    });
    wrap.appendChild(again);
  }

  function buildChoice(wrap, spec) {
    var multi = spec.kind === 'multi';
    var opts = shuffle((spec.options || []).map(function (o, i) {
      return typeof o === 'string' ? { text: o, right: i === 0 } : o;
    }));
    var list = el('ul', 'kbquiz-opts');
    var picked = [];

    opts.forEach(function (o) {
      var li = el('li');
      var b = el('button', null, o.text);
      b.type = 'button';
      b.addEventListener('click', function () {
        if (multi) {
          var at = picked.indexOf(o);
          if (at >= 0) { picked.splice(at, 1); b.classList.remove('is-picked'); }
          else { picked.push(o); b.classList.add('is-picked'); }
          return;
        }
        reveal([o]);
      });
      li.appendChild(b);
      list.appendChild(li);
      o._btn = b;
    });
    wrap.appendChild(list);

    function reveal(chosen) {
      var ok = true;
      opts.forEach(function (o) {
        o._btn.disabled = true;
        var isChosen = chosen.indexOf(o) >= 0;
        if (o.right) { o._btn.classList.add('is-right'); }
        if (isChosen && !o.right) { o._btn.classList.add('is-wrong'); }
        if (o.right !== isChosen) { ok = false; }
      });
      explain(wrap, ok, spec);
    }

    if (multi) {
      var check = el('button', 'kbquiz-again', LABEL.check);
      check.type = 'button';
      check.addEventListener('click', function () { check.remove(); reveal(picked); });
      wrap.appendChild(check);
    }
  }

  function buildMatch(wrap, spec) {
    var pairs = (spec.pairs || []).map(function (p, i) {
      return { id: i, a: p[0], b: p[1] };
    });
    var grid = el('div', 'kbmatch');
    var left = el('div', 'kbmatch-col');
    var right = el('div', 'kbmatch-col');
    var pick = null;
    var left_ = 0;

    function cell(col, text, id, side) {
      var b = el('button', null, text);
      b.type = 'button';
      b.addEventListener('click', function () {
        if (b.classList.contains('is-done')) { return; }
        if (!pick) {
          pick = { b: b, id: id, side: side };
          b.classList.add('is-picked');
          return;
        }
        if (pick.b === b) { pick.b.classList.remove('is-picked'); pick = null; return; }
        if (pick.side === side) {          // two from the same column: move the pick
          pick.b.classList.remove('is-picked');
          pick = { b: b, id: id, side: side };
          b.classList.add('is-picked');
          return;
        }
        if (pick.id === id) {
          pick.b.classList.remove('is-picked');
          pick.b.classList.add('is-done');
          b.classList.add('is-done');
          pick = null;
          if (++left_ === pairs.length) { explain(wrap, true, spec); }
        } else {
          var missed = pick.b;
          b.classList.add('is-miss');
          missed.classList.add('is-miss');
          pick.b.classList.remove('is-picked');
          pick = null;
          setTimeout(function () {
            b.classList.remove('is-miss');
            missed.classList.remove('is-miss');
          }, 550);
        }
      });
      col.appendChild(b);
    }

    shuffle(pairs).forEach(function (p) { cell(left, p.a, p.id, 'a'); });
    shuffle(pairs).forEach(function (p) { cell(right, p.b, p.id, 'b'); });
    grid.appendChild(left);
    grid.appendChild(right);
    wrap.appendChild(grid);
  }

  /* --------------------------------------------------------------- diagrams
   *
   * A diagram is DATA, not a drawing: boxes with an id, a position and a
   * detail, plus edges between them. Three reasons it is shaped that way.
   *
   *   - It is translatable. A locale copies the block and rewrites the labels;
   *     nobody has to re-draw anything in an editor.
   *   - It is interactive for a reason rather than for effect. Clicking a node
   *     lights its edges and explains that one piece, which is how these were
   *     actually taught on the calls - one box at a time.
   *   - It is a text file. It diffs, it reviews, and it is obviously ours.
   *
   * The viewBox does the scaling, so the picture fits a 320px phone without a
   * media query and without taking the page sideways.
   */

  function wrapLabel(text, maxChars) {
    var words = String(text).split(/\s+/);
    var lines = [];
    var line = '';
    words.forEach(function (w) {
      if (!line.length) { line = w; }
      else if ((line + ' ' + w).length <= maxChars) { line += ' ' + w; }
      else { lines.push(line); line = w; }
    });
    if (line.length) { lines.push(line); }
    return lines;
  }

  /** Where the line from one box's centre leaves that box. Straight edges,
   *  clipped at the border - deliberately not a routing engine. */
  function anchor(from, to) {
    var cx = from.x + from.w / 2, cy = from.y + from.h / 2;
    var dx = (to.x + to.w / 2) - cx, dy = (to.y + to.h / 2) - cy;
    if (!dx && !dy) { return { x: cx, y: cy }; }
    var sx = dx ? (from.w / 2) / Math.abs(dx) : Infinity;
    var sy = dy ? (from.h / 2) / Math.abs(dy) : Infinity;
    var s = Math.min(sx, sy);
    return { x: cx + dx * s, y: cy + dy * s };
  }

  function buildDiagram(spec) {
    var wrap = el('figure', 'kbdiagram');
    wrap.style.margin = '1.8rem 0';
    if (spec.title) { wrap.appendChild(el('figcaption', 'kbdiagram-title', spec.title)); }
    wrap.appendChild(el('div', 'kbdiagram-hint', spec.hint || 'Select a part to read about it.'));

    var W = spec.width || 720, H = spec.height || 300;
    var svg = svgEl('svg', {
      viewBox: '0 0 ' + W + ' ' + H,
      role: 'img',
      'aria-label': spec.title || 'diagram',
    });

    var byId = {};
    (spec.nodes || []).forEach(function (n) { byId[n.id] = n; });

    var edgeEls = [];
    (spec.edges || []).forEach(function (e) {
      var a = byId[e.from], b = byId[e.to];
      if (!a || !b) { return; }
      var p1 = anchor(a, b), p2 = anchor(b, a);
      var line = svgEl('line', { class: 'kbedge', x1: p1.x, y1: p1.y, x2: p2.x, y2: p2.y });
      line.setAttribute('marker-end', 'url(#kbarrow)');
      svg.appendChild(line);
      if (e.label) {
        var t = svgEl('text', {
          class: 'kbedge-label',
          x: (p1.x + p2.x) / 2, y: (p1.y + p2.y) / 2 - 6,
          'text-anchor': 'middle',
        });
        t.textContent = e.label;
        svg.appendChild(t);
      }
      edgeEls.push({ el: line, from: e.from, to: e.to });
    });

    var defs = svgEl('defs');
    var marker = svgEl('marker', {
      id: 'kbarrow', viewBox: '0 0 8 8', refX: 7, refY: 4,
      markerWidth: 6, markerHeight: 6, orient: 'auto-start-reverse',
    });
    var head = svgEl('path', { d: 'M0,0 L8,4 L0,8 z' });
    head.setAttribute('fill', 'currentColor');
    marker.appendChild(head);
    defs.appendChild(marker);
    svg.insertBefore(defs, svg.firstChild);

    var detail = el('div', 'kbdiagram-detail is-empty',
      spec.hint || 'Select a part to read about it.');

    var groups = [];
    (spec.nodes || []).forEach(function (n) {
      var g = svgEl('g', { class: 'kbnode', tabindex: 0, role: 'button' });
      g.setAttribute('aria-label', n.label);
      g.appendChild(svgEl('rect', {
        x: n.x, y: n.y, width: n.w, height: n.h, rx: 10,
      }));
      var lines = wrapLabel(n.label, Math.max(8, Math.floor(n.w / 8)));
      var startY = n.y + n.h / 2 - ((lines.length - 1) * 8);
      lines.forEach(function (ln, i) {
        var t = svgEl('text', {
          x: n.x + n.w / 2, y: startY + i * 16 + 5, 'text-anchor': 'middle',
        });
        t.textContent = ln;
        g.appendChild(t);
      });

      function select() {
        groups.forEach(function (o) { o.classList.remove('is-on'); });
        edgeEls.forEach(function (e) { e.el.classList.remove('is-on'); });
        g.classList.add('is-on');
        edgeEls.forEach(function (e) {
          if (e.from === n.id || e.to === n.id) { e.el.classList.add('is-on'); }
        });
        detail.textContent = '';
        detail.classList.remove('is-empty');
        detail.appendChild(el('b', null, n.label + ' — '));
        detail.appendChild(document.createTextNode(n.detail || ''));
      }
      g.addEventListener('click', select);
      g.addEventListener('keydown', function (ev) {
        if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); select(); }
      });
      svg.appendChild(g);
      groups.push(g);
    });

    wrap.appendChild(svg);
    wrap.appendChild(detail);
    return wrap;
  }

  /* ------------------------------------------------------- draft blockquotes
   *
   * Every locale writes its own word for "draft", so the marker is the FIRST
   * <strong> in the blockquote matching one of them - not an English string
   * search, and not markup each translator has to remember to copy.
   */
  var DRAFT_WORDS = [
    'draft', 'rascunho', 'borrador', 'brouillon', 'taslak',
    'черновик', 'मसौदा', '下書き', '草稿', 'rasimu',
  ];

  function tagDrafts(root) {
    root.querySelectorAll('blockquote').forEach(function (bq) {
      var strong = bq.querySelector('strong');
      if (!strong) { return; }
      /* Trailing punctuation differs by script and the first cut only stripped
         the Latin ones, so Hindi's danda and the CJK full stop both missed:
         "मसौदा।" and "下書き。" never matched. */
      var w = strong.textContent.trim().toLowerCase().replace(/[.:。．।｡︒:：]+$/, '');
      if (DRAFT_WORDS.indexOf(w) >= 0) { bq.classList.add('kb-draft'); }
    });
  }

  /* ----------------------------------------------------------- language
   *
   * Docsify owns the route; this reads it. The masthead's language switch is
   * the portal's (2026-09-25): EN PT FR ES are the portal's interface
   * languages, and choosing one here also sets the portal's own cookie, so the
   * portal keeps the choice and its Knowledgebase link brings the reader back
   * to the same tree. The chrome's labels follow in those four; the six locales
   * only this tree has keep the English chrome.
   */
  var UI_COOKIE = 'l45b_ui';
  var UI_LANGS = ['en', 'pt', 'fr', 'es'];
  var LOCALES = ['pt', 'es', 'fr', 'tr', 'ru', 'hi', 'ja-jp', 'zh-tw', 'sw'];
  /* The portal's own strings (src/ui-strings.php), copied - this stack has no
     PHP. Keep in step: nav.apply, nav.cohorts, nav.topics, nav.knowledgebase,
     search.placeholder, search.aria, ui.label, banner.experimental. */
  var MAIL = '<a href="mailto:hello@45b.io">hello@45b.io</a>';
  var SITE = '<a href="https://lucas.45b.io" target="_blank" rel="noopener">lucas.45b.io</a>';
  var CHROME = {
    en: { apply: 'Apply to join!', cohorts: 'Cohorts', topics: 'Topics', kb: 'Knowledgebase',
          search: 'Search…', searcharia: 'Search the workshop recordings', ui: 'Interface', menu: 'Menu',
          banner: 'All the content and interface is experimental. Please provide feedback to ' + MAIL + ' or by reaching out to ' + SITE + '.' },
    pt: { apply: 'Inscreva-se aqui!', cohorts: 'Turmas', topics: 'Tópicos', kb: 'Base de conhecimento',
          search: 'Pesquisar…', searcharia: 'Pesquisar nas gravações dos workshops', ui: 'Interface', menu: 'Menu',
          banner: 'Todo o conteúdo e a interface são experimentais. Envie-nos o seu feedback para ' + MAIL + ' ou contacte-nos através de ' + SITE + '.' },
    fr: { apply: 'Inscrivez-vous ici !', cohorts: 'Groupes', topics: 'Sujets', kb: 'Base de connaissances',
          search: 'Rechercher…', searcharia: 'Rechercher dans les enregistrements des ateliers', ui: 'Interface', menu: 'Menu',
          banner: 'Tout le contenu et l’interface sont expérimentaux. Merci d’envoyer vos retours à ' + MAIL + ' ou de nous contacter via ' + SITE + '.' },
    es: { apply: '¡Apúntate aquí!', cohorts: 'Grupos', topics: 'Temas', kb: 'Base de conocimiento',
          search: 'Buscar…', searcharia: 'Buscar en las grabaciones de los talleres', ui: 'Interfaz', menu: 'Menú',
          banner: 'Todo el contenido y la interfaz son experimentales. Envíe sus comentarios a ' + MAIL + ' o contáctenos a través de ' + SITE + '.' },
  };

  function routeLocale() {
    var seg = (location.hash.replace(/^#/, '') || '/').split('/')[1] || '';
    return LOCALES.indexOf(seg) !== -1 ? seg : '';
  }

  function readCookie() {
    var m = document.cookie.match(/(?:^|;\s*)l45b_ui=([a-z]{2})/);
    return m && UI_LANGS.indexOf(m[1]) !== -1 ? m[1] : null;
  }

  function writeCookie(lang) {
    // Same cookie the portal writes (Ui::COOKIE): a year, whole site, Lax.
    document.cookie = UI_COOKIE + '=' + lang + '; path=/; max-age=31536000; SameSite=Lax';
  }

  /* The portal's rule for a reader who never chose (Ui::resolve): their earlier
     choice, else the browser's languages in order, else English. */
  function preferredUi() {
    var c = readCookie();
    if (c) { return c; }
    var list = navigator.languages || [navigator.language || ''];
    for (var i = 0; i < list.length; i++) {
      var p = String(list[i]).toLowerCase().split('-')[0];
      if (UI_LANGS.indexOf(p) !== -1) { return p; }
    }
    return 'en';
  }

  /* On arrival only: a route with no locale in it (/pages/, /pages/#/glossary)
     goes to the reader's language's tree. A route that names a locale is a
     choice already made and is left alone. Runs before Docsify reads the hash. */
  (function landInLanguage() {
    if (routeLocale() !== '') { return; }
    var want = preferredUi();
    if (want === 'en') { return; }
    var path = location.hash.replace(/^#/, '') || '/';
    location.replace('#/' + want + (path.charAt(0) === '/' ? path : '/' + path));
  })();

  function applyChrome(loc) {
    var t = CHROME[loc] || CHROME.en;
    document.querySelectorAll('[data-t]').forEach(function (n) {
      if (t[n.getAttribute('data-t')]) { n.textContent = t[n.getAttribute('data-t')]; }
    });
    document.querySelectorAll('[data-t-html]').forEach(function (n) {
      if (t[n.getAttribute('data-t-html')]) { n.innerHTML = t[n.getAttribute('data-t-html')]; }
    });
    document.querySelectorAll('[data-t-ph]').forEach(function (n) {
      n.setAttribute('placeholder', t[n.getAttribute('data-t-ph')] || '');
    });
    document.querySelectorAll('[data-t-aria]').forEach(function (n) {
      n.setAttribute('aria-label', t[n.getAttribute('data-t-aria')] || '');
    });
  }

  function syncLang() {
    var loc = routeLocale();
    var here = null;
    document.querySelectorAll('.kbbar a[data-loc]').forEach(function (a) {
      var on = a.getAttribute('data-loc') === loc;
      if (on) { a.setAttribute('aria-current', 'true'); here = a; }
      else { a.removeAttribute('aria-current'); }
    });
    var menu = document.querySelector('.kblang');
    if (menu) {
      var inMore = here && menu.contains(here);
      menu.classList.toggle('is-on', !!inMore);
      var now = menu.querySelector('.kblangnow');
      if (now) { now.textContent = inMore ? here.textContent : '+6'; }
      menu.removeAttribute('open');
    }
    // The document's own language, so :lang() in kb.css can give Devanagari and
    // CJK the extra leading they need, and a screen reader switches voice.
    document.documentElement.lang = here ? (here.getAttribute('lang') || 'en') : 'en';
    applyChrome(loc);
    syncTopMargin();
  }

  // A click on EN/PT/FR/ES is the reader choosing: remember it for the portal.
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('.kbuiopt');
    if (!a) { return; }
    writeCookie(a.getAttribute('data-loc') || 'en');
  });
  window.addEventListener('hashchange', syncLang);

  /* --------------------------------------------- the fixed masthead's height */

  /* Docsify scrolls the WINDOW itself (Tweezer, to the heading's document top),
     so `scroll-margin-top` in kb.css - which only the browser's own anchor jump
     obeys - cannot reach it. Left alone, every in-page heading link lands the
     heading at y=0, underneath the fixed .kbbar + .kbbanner: the page appears
     to have scrolled too far and the heading clicked is the one thing hidden.
     Docsify's `topMargin` is exactly that offset, and it is read at scroll
     time, so keeping it in step with the real bar is enough.

     MEASURED, not read from --kbtop-h: that variable is a calc() and resolves
     differently across the 768px breakpoint, the bar wraps to two rows, and the
     banner's height depends on how its text wraps at this width in this
     language. getBoundingClientRect knows all of that; a constant here would be
     wrong on exactly the layouts that matter. */
  function syncTopMargin() {
    var gap = 12; // keep in step with --kbanchor-gap in kb.css
    var h = 0;
    /* The bar wraps (more on a phone, and by how much depends on the language
       of its labels), so its height and the banner's are measured and handed
       to kb.css as --kbbar-h / --kbbanner-h, which everything below them
       offsets by. Since 2026-09-25; they were fixed guesses before. */
    [['.kbbar', '--kbbar-h'], ['.kbbanner', '--kbbanner-h']].forEach(function (pair) {
      var n = document.querySelector(pair[0]);
      if (!n) { return; }
      var nh = Math.ceil(n.getBoundingClientRect().height);
      if (nh > 0) { document.documentElement.style.setProperty(pair[1], nh + 'px'); }
      h += nh;
    });
    window.$docsify = window.$docsify || {};
    window.$docsify.topMargin = Math.round(h) + gap;
  }

  /* ------------------------------------------------------------- the plugin */

  function kbPlugin(hook) {
    hook.doneEach(function () {
      var root = document.querySelector('.markdown-section');
      if (!root) { return; }
      root.querySelectorAll('pre[data-lang="quiz"]').forEach(function (pre) {
        var spec = readSpec(pre, 'quiz');
        if (spec) { replace(pre, buildQuiz(spec)); }
      });
      root.querySelectorAll('pre[data-lang="diagram"]').forEach(function (pre) {
        var spec = readSpec(pre, 'diagram');
        if (spec) { replace(pre, buildDiagram(spec)); }
      });
      tagDrafts(root);
      syncLang();
      syncTopMargin();
    });
  }

  window.$docsify = window.$docsify || {};
  window.$docsify.plugins = (window.$docsify.plugins || []).concat(kbPlugin);

  /* Before Docsify loads (this file is the script tag above it), so the very
     first hash - somebody opening a deep link to a heading - is already
     offset, and again whenever a resize rewraps the bar or the banner. */
  syncTopMargin();
  window.addEventListener('resize', syncTopMargin);
  // The brand's webfont changes the bar's height when it lands.
  if (document.fonts && document.fonts.ready) { document.fonts.ready.then(syncTopMargin); }
  // The chrome in the route's language from the first paint, not after Docsify.
  syncLang();
})();
