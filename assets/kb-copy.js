/* design.45b.io/pages - a Copy button on every code block (2026-12-30).
   It takes the place of the theme's language label ("text"), top right.
   ```quiz and ```diagram blocks are drawn by kb.js and are left alone.
   Candidate for the core's kb.js once it has settled. */
(function () {
  function fallback(text) {                    // no clipboard API: http pages, older browsers
    var a = document.createElement('textarea');
    a.value = text; a.readOnly = true; a.style.cssText = 'position:fixed;top:0;left:0;opacity:0';
    document.body.appendChild(a); a.select(); a.setSelectionRange(0, text.length);
    var ok = false; try { ok = document.execCommand('copy'); } catch (e) {}
    a.remove(); return ok;
  }
  var T = window.KB_T || function (k) { return { copy: 'Copy', copied: 'Copied', select: 'Select and copy' }[k]; };   // kb-lang.js
  function wire(pre) {
    var code = pre.querySelector('code');
    if (!code || pre.querySelector('.kbcopy') || /^(quiz|diagram)$/.test(pre.dataset.lang || '')) return;
    var b = document.createElement('button'), timer;
    b.type = 'button'; b.className = 'kbcopy'; b.textContent = T('copy'); b.setAttribute('aria-live', 'polite');
    pre.classList.add('has-copy'); pre.appendChild(b);
    function say(ok) {
      b.textContent = T(ok ? 'copied' : 'select'); b.classList.toggle('is-done', ok);
      clearTimeout(timer); timer = setTimeout(function () { b.textContent = T('copy'); b.classList.remove('is-done'); }, 2000);
    }
    b.addEventListener('click', function () {
      var text = code.textContent.replace(/\s+$/, '') + '\n';
      if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(text).then(function () { say(true); }, function () { say(fallback(text)); });
      } else say(fallback(text));
    });
  }
  var plugin = function (hook) {
    hook.doneEach(function () { [].forEach.call(document.querySelectorAll('.markdown-section pre[data-lang]'), wire); });
  };
  window.$docsify = window.$docsify || {};
  window.$docsify.plugins = (window.$docsify.plugins || []).concat(plugin);
})();
