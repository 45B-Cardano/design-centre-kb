/* design.45b.io/pages - an HTML "video" with chapter buttons (2026-12-21).
   Markup in the page: <div class="hvideo"> holding one same-origin <iframe>
   (an explainer's own animated page, which sets window.player) and an
   <ol class="hvideo-chapters"> whose <li data-t="seconds"> are its chapters.
   A click calls the player directly, inside the click, so iOS lets the
   audio start; the player posts its time back to mark the current chapter.
   With data-end on the <ol> (2026-12-22): while the time is inside a chapter
   (from the first one's start to data-end), a "Jump to section N" button
   under the chapters scrolls the page to that section's heading (the <h2>
   starting "N.") and leaves the video playing. */
(function () {
  var boxes = [];
  function wire(box) {
    if (box.dataset.wired) return; box.dataset.wired = '1';
    var f = box.querySelector('iframe'), list = box.querySelector('.hvideo-chapters');
    if (!f || !list) return;
    var cards = [].slice.call(list.querySelectorAll('li[data-t]'));
    var ts = cards.map(function (c) { return parseFloat(c.dataset.t) || 0; });
    var cur = -2;
    var end = parseFloat(list.dataset.end) || 0, jump = null, inRange = false;
    function num(j) { var n = cards[j].querySelector('.n'); return n ? n.textContent.trim() : String(j + 1); }
    function heading(j) {
      var want = num(j) + '.', hs = document.querySelectorAll('.markdown-section h2');
      for (var k = 0; k < hs.length; k++) if (hs[k].textContent.trim().indexOf(want) === 0) return hs[k];
      return null;
    }
    if (end) {
      jump = document.createElement('button');
      jump.type = 'button'; jump.className = 'hvideo-jump'; jump.hidden = true;
      list.parentNode.insertBefore(jump, list.nextSibling);
      jump.addEventListener('click', function () {
        var h = cur >= 0 && heading(cur);
        if (h) h.scrollIntoView({ behavior: 'smooth', block: 'start' });
      });
    }
    function mark(t) {
      var i = -1; for (var j = 0; j < ts.length; j++) if (t >= ts[j] - 0.05) i = j;
      if (jump) {
        var ok = i >= 0 && t < end;
        if (ok !== inRange || i !== cur) { inRange = ok; jump.hidden = !ok; if (ok) jump.textContent = window.KB_T ? KB_T('jump', num(i)) : 'Jump to section ' + num(i); }
      }
      if (i === cur) return; cur = i;
      cards.forEach(function (c, j) { c.classList.toggle('is-now', j === i); });
    }
    boxes.push({ frame: f, mark: mark });
    cards.forEach(function (c, j) {
      c.tabIndex = 0; c.setAttribute('role', 'button');
      function go() {
        var p = f.contentWindow && f.contentWindow.player;
        if (!p) { f.loading = 'eager'; return; }        // not loaded yet: the next click works
        p.seek(ts[j], true); mark(ts[j]);
        var r = f.getBoundingClientRect();
        if (r.top < 0 || r.bottom > innerHeight) f.scrollIntoView({ behavior: 'smooth', block: 'center' });
      }
      c.addEventListener('click', go);
      c.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); go(); } });
    });
  }
  addEventListener('message', function (e) {
    if (e.origin !== location.origin || !e.data || !e.data.kbhv) return;
    boxes.forEach(function (b) { if (b.frame.contentWindow === e.source) b.mark(e.data.t); });
  });
  var plugin = function (hook) {
    hook.doneEach(function () {
      boxes = boxes.filter(function (b) { return document.body.contains(b.frame); });
      [].forEach.call(document.querySelectorAll('.hvideo'), wire);
    });
  };
  window.$docsify = window.$docsify || {};
  window.$docsify.plugins = (window.$docsify.plugins || []).concat(plugin);
})();
