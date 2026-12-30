/* design.45b.io/pages - keeps the open page highlighted in the left sidebar (2026-12-30).
   On a link to a heading (#/page?id=heading) Docsify moves the highlight to that heading's own entry
   in the sidebar. This sidebar lists pages only (subMaxLevel 0), so it cleared the page's highlight
   and set none. Whenever no entry is highlighted, this highlights the open page's again. */
(function () {
  function route(href) {
    var p = String(href || '').replace(/^[^#]*#/, '').split('?')[0];
    try { p = decodeURIComponent(p); } catch (e) { /* keep it as written */ }
    return p.replace(/\.md$/, '').replace(/\/README$/, '/').replace(/^\/?/, '/');
  }
  function mark() {
    var nav = document.querySelector('.sidebar-nav');
    if (!nav || nav.querySelector('li.active')) return;
    var here = route(location.hash), links = nav.querySelectorAll('a[href*="#/"]');
    for (var i = 0; i < links.length; i++) {
      var li = links[i].closest('li');
      if (li && route(links[i].getAttribute('href')) === here) { li.classList.add('active'); return; }
    }
  }
  function start() {
    // The sidebar is drawn after the page loads and redrawn on each route.
    new MutationObserver(mark).observe(document.body, { subtree: true, childList: true, attributes: true, attributeFilter: ['class'] });
    mark();
  }
  if (document.body) start(); else document.addEventListener('DOMContentLoaded', start);
})();
