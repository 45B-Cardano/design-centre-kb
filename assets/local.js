/* Running the knowledgebase outside design.45b.io. The pages use that site's addresses; before each
   page is drawn, this points them at the right place:
     "/explainers/…"            -> explainers/ in this folder (video and audio)
     src="img/…"                -> pages/img/ in this folder
     [text](/calls ':ignore')   -> https://design.45b.io/calls (the parts of the site not in this repo)
   It also forwards the old addresses of renamed pages (moved.js). */
(function () {
  var SITE = 'https://design.45b.io/';
  window.$docsify.plugins.push(function (hook) {
    hook.beforeEach(function (md) {
      return md
        .replace(/((?:src|poster)=")\/explainers\//g, '$1explainers/')
        .replace(/(src=")img\//g, '$1pages/img/')
        .replace(/\]\(\/([^)\s]*) ':ignore'\)/g, '](' + SITE + '$1)');
    });
  });
  var moved = {};
  (window.KB_MOVED || []).forEach(function (m) { moved['/' + m.from] = '/' + m.to; });
  function go() {
    var h = location.hash.replace(/^#/, ''), p = h.split('?')[0];
    if (moved[p]) location.replace('#' + moved[p] + h.slice(p.length));
  }
  go(); window.addEventListener('hashchange', go);
})();
