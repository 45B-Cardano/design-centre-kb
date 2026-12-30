/* design.45b.io/pages - a video with a scroll of its scenes beside it
   (2026-12-18). Markup in the page: <div class="vscroll"> holding one <video>
   and an <ol class="vscroll-cards"> (a filmstrip under the video) whose <li data-t="seconds"> are the
   scenes. Clicking a card plays the video from that moment; while it plays,
   the current card is marked and scrolled into view along the strip.
   Candidate for the core's kb.js as a fenced block once it has settled. */
(function () {
  function wire(box) {
    if (box.dataset.wired) return; box.dataset.wired = '1';
    var v = box.querySelector('video'), list = box.querySelector('.vscroll-cards');
    if (!v || !list) return;
    var cards = [].slice.call(list.querySelectorAll('li[data-t]'));
    var ts = cards.map(function (c) { return parseFloat(c.dataset.t) || 0; });
    var cur = -1;
    function mark(i) {
      if (i === cur) return; cur = i;
      cards.forEach(function (c, j) { c.classList.toggle('is-now', j === i); });
      if (i < 0 || v.paused) return;
      var c = cards[i], left = c.offsetLeft - list.offsetLeft - 8;
      list.scrollTo({ left: left, behavior: 'smooth' });
    }
    v.addEventListener('timeupdate', function () {
      var t = v.currentTime, i = -1;
      for (var j = 0; j < ts.length; j++) if (t >= ts[j]) i = j;
      mark(i);
    });
    cards.forEach(function (c, j) {
      c.tabIndex = 0; c.setAttribute('role', 'button');
      function go() { v.currentTime = ts[j]; cur = -2; mark(j); var p = v.play(); if (p && p.catch) p.catch(function () {}); }
      // A still is the core's image viewer's (zoom-in cursor): clicking it
      // opens the still, as a pop-up (below), and leaves the video alone.
      // Only the rest of the card - its text, its frame - plays from there.
      c.addEventListener('click', function (e) {
        if (e.target.closest && e.target.closest('img')) { stripZoom(); return; }
        go();
      });
      c.addEventListener('keydown', function (e) {
        if (e.target !== c) { if (e.target.tagName === 'IMG') stripZoom(); return; }
        if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); go(); }
      });
    });
  }
  // The viewer (45b-ui.js) opens full page; a still from the strip opens as a
  // smaller pop-up instead, with the page still visible around it. The class
  // on <html> marks it for kb-design.css and goes when the viewer closes.
  var root = document.documentElement;
  // Remove the mark only when it is there: classList.remove() rewrites the
  // class attribute even when nothing changes, which would wake the observer
  // again, and again - the loop that froze the tab when the pop-up closed.
  function unstrip() {
    var c = root.classList;
    if (c.contains('zoom-from-strip') && !c.contains('zoom-open')) c.remove('zoom-from-strip');
  }
  function stripZoom() {
    root.classList.add('zoom-from-strip');
    setTimeout(unstrip, 0);
    if (stripZoom.watch) return;
    stripZoom.watch = new MutationObserver(function () {
      unstrip();
    });
    stripZoom.watch.observe(root, { attributes: true, attributeFilter: ['class'] });
  }
  var plugin = function (hook) {
    hook.doneEach(function () { [].forEach.call(document.querySelectorAll('.vscroll'), wire); });
  };
  window.$docsify = window.$docsify || {};
  window.$docsify.plugins = (window.$docsify.plugins || []).concat(plugin);
})();
