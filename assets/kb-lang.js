/* design.45b.io/pages - the knowledgebase's languages (2026-12-30): learn's ten.
   Load it after $docsify is set and BEFORE kb.js, which reads the menu and the banner made here.

   A language is a folder in the pages (pt/, es/, …) with the same file names and its own _sidebar.md.
   A page a language does not have shows the English one ($docsify.fallbackLanguages).

   WHICH LANGUAGE A READER GETS on arrival, in this order:
     1. the one in the address (#/pt/…);
     2. the one they chose here before, kept in this browser (design_kb_lang);
     3. signed in: the first language on their me.45b.io profile that we have (KB_USER_LANGS, from index.php);
     4. the first of the browser's languages that we have;
     5. English.
   Only this knowledgebase follows it; the rest of design.45b.io is in English. */
(function () {
  'use strict';
  var KEY = 'design_kb_lang';
  // route folder, language tag, name. The first is English, which has no folder.
  var LANGS = [
    ['', 'en', 'English'], ['pt', 'pt-PT', 'Português'], ['es', 'es', 'Español'], ['fr', 'fr', 'Français'],
    ['tr', 'tr', 'Türkçe'], ['ru', 'ru', 'Русский'], ['hi', 'hi', 'हिन्दी'], ['ja-jp', 'ja', '日本語'],
    ['zh-tw', 'zh-Hant-TW', '繁體中文'], ['sw', 'sw', 'Kiswahili'],
  ];
  var LOCS = LANGS.map(function (l) { return l[0]; }).filter(Boolean);
  // Every language has every page. One that has only some is listed here with those it has, and its
  // other pages say they are in English: { tr: ['', 'README', 'basic-concepts'] }
  var PAGES = {};

  /* banner: this page was translated by machine. english: this page is not translated yet.
     {a}…{/a} is the link to the page on contributing. */
  var T = {
    en: { copy: 'Copy', copied: 'Copied', select: 'Select and copy', jump: 'Jump to section {n}', lang: 'Language' },
    pt: { copy: 'Copiar', copied: 'Copiado', select: 'Seleciona e copia', jump: 'Ir para a secção {n}', lang: 'Língua',
      banner: 'Conteúdo traduzido automaticamente. Procuramos pessoas da comunidade que nos ajudem a rever tudo. {a}Ajuda-nos{/a}' },
    es: { copy: 'Copiar', copied: 'Copiado', select: 'Selecciona y copia', jump: 'Ir a la sección {n}', lang: 'Idioma',
      banner: 'Contenido traducido automáticamente. Buscamos personas de la comunidad que nos ayuden a revisarlo todo. {a}Ayúdanos{/a}' },
    fr: { copy: 'Copier', copied: 'Copié', select: 'Sélectionnez et copiez', jump: 'Aller à la section {n}', lang: 'Langue',
      banner: 'Contenu traduit automatiquement. Nous cherchons des membres de la communauté pour nous aider à tout relire. {a}Aidez-nous{/a}' },
    tr: { copy: 'Kopyala', copied: 'Kopyalandı', select: 'Seçip kopyalayın', jump: '{n}. bölüme git', lang: 'Dil',
      banner: 'İçerik otomatik olarak çevrildi. Tüm çevirileri gözden geçirmemize yardım edecek topluluk üyeleri arıyoruz. {a}Yardım edin{/a}',
      english: 'Bu sayfa henüz çevrilmedi, İngilizcesini görüyorsunuz. Çevirmemize yardım edecek topluluk üyeleri arıyoruz. {a}Yardım edin{/a}' },
    ru: { copy: 'Копировать', copied: 'Скопировано', select: 'Выделите и скопируйте', jump: 'Перейти к разделу {n}', lang: 'Язык',
      banner: 'Текст переведён автоматически. Мы ищем участников сообщества, которые помогут нам всё вычитать. {a}Помогите нам{/a}',
      english: 'Эта страница ещё не переведена, показан английский текст. Мы ищем участников сообщества, которые помогут с переводом. {a}Помогите нам{/a}' },
    hi: { copy: 'कॉपी करें', copied: 'कॉपी हो गया', select: 'चुनकर कॉपी करें', jump: 'भाग {n} पर जाएँ', lang: 'भाषा',
      banner: 'यह सामग्री मशीन से अनुवादित है। हमें समुदाय के ऐसे लोगों की तलाश है जो पूरे अनुवाद को जाँचने में मदद करें। {a}मदद करें{/a}',
      english: 'इस पृष्ठ का अनुवाद अभी नहीं हुआ है, आप अंग्रेज़ी पाठ देख रहे हैं। हमें अनुवाद में मदद के लिए समुदाय के लोगों की तलाश है। {a}मदद करें{/a}' },
    'ja-jp': { copy: 'コピー', copied: 'コピーしました', select: '選択してコピー', jump: 'セクション {n} へ', lang: '言語',
      banner: 'この内容は自動翻訳です。翻訳全体の確認を手伝ってくださるコミュニティの方を探しています。{a}協力する{/a}',
      english: 'このページはまだ翻訳されていないため、英語版を表示しています。翻訳を手伝ってくださるコミュニティの方を探しています。{a}協力する{/a}' },
    'zh-tw': { copy: '複製', copied: '已複製', select: '選取後複製', jump: '前往第 {n} 節', lang: '語言',
      banner: '本內容為自動翻譯。我們正在尋找社群成員協助校對所有內容。{a}協助我們{/a}',
      english: '本頁尚未翻譯，目前顯示英文版。我們正在尋找社群成員協助翻譯。{a}協助我們{/a}' },
    sw: { copy: 'Nakili', copied: 'Imenakiliwa', select: 'Chagua kisha unakili', jump: 'Nenda kwenye sehemu ya {n}', lang: 'Lugha',
      banner: 'Maudhui haya yametafsiriwa na mashine. Tunatafuta wanajamii watusaidie kuhakiki tafsiri zote. {a}Tusaidie{/a}',
      english: 'Ukurasa huu bado haujatafsiriwa, unaona toleo la Kiingereza. Tunatafuta wanajamii watusaidie kutafsiri. {a}Tusaidie{/a}' },
  };

  function route() { return location.hash.replace(/^#/, '') || '/'; }
  function locale() { var s = route().split('?')[0].split('/')[1] || ''; return LOCS.indexOf(s) !== -1 ? s : ''; }
  /** The open page without its language: '/beyond-ucd?id=…' */
  function page() {
    var r = route(), l = locale();
    if (l) r = r.slice(l.length + 1);
    return r.charAt(0) === '/' ? r : '/' + r;
  }
  window.KB_T = function (key, n) {
    var s = (T[locale() || 'en'] || T.en)[key] || T.en[key] || '';
    return n == null ? s : s.replace('{n}', n);
  };

  /** A language tag ('pt-BR', 'ja') to our folder; '' is English, null is one we do not have. */
  function toLoc(tag) {
    var t = String(tag || '').toLowerCase().replace(/_/g, '-'), base = t.split('-')[0];
    if (base === 'en') return '';
    if (base === 'ja') return 'ja-jp';
    if (base === 'zh') return /^zh$|hant|-tw|-hk|-mo/.test(t) ? 'zh-tw' : null;   // Simplified is another language here
    return LOCS.indexOf(base) !== -1 ? base : null;
  }
  function firstOf(list) {
    for (var i = 0; i < (list || []).length; i++) { var l = toLoc(list[i]); if (l !== null) return l; }
    return null;
  }
  function saved() {
    var v = null; try { v = localStorage.getItem(KEY); } catch (e) { /* storage blocked */ }
    return v === null ? null : toLoc(v);
  }
  function save(loc) { try { localStorage.setItem(KEY, loc || 'en'); } catch (e) { /* storage blocked */ } }

  /* kb.js has its own rule for arriving readers, made for learn's four interface languages and its l45b_ui
     cookie. "en" there turns it off, so the rule below is the only one. */
  try { document.cookie = 'l45b_ui=en; path=/; max-age=31536000; SameSite=Lax'; } catch (e) { /* cookies blocked */ }

  if (!locale()) {
    var want = saved();
    if (want === null) want = firstOf(window.KB_USER_LANGS);
    if (want === null) want = firstOf(navigator.languages || [navigator.language]);
    if (want) location.replace('#/' + want + page());
  }

  /* ---- the menu: after the site's links, outside them, so it never folds into the menu button ---- */
  var bar = document.querySelector('.kbbar'), menu = document.createElement('details');
  menu.className = 'kblang';
  menu.innerHTML = '<summary><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c5 5 5 13 0 18M12 3c-5 5-5 13 0 18"/></svg><span class="kblangnow"></span></summary><ul></ul>';
  LANGS.forEach(function (l) {
    var li = document.createElement('li'), a = document.createElement('a');
    a.textContent = l[2]; a.lang = a.hreflang = l[1]; a.setAttribute('data-loc', l[0]);
    a.addEventListener('click', function () { save(l[0]); menu.removeAttribute('open'); });
    li.appendChild(a); menu.lastChild.appendChild(li);
  });
  bar.insertBefore(menu, bar.querySelector('.site-acct, .site-menu-btn'));
  document.addEventListener('click', function (e) { if (!menu.contains(e.target)) menu.removeAttribute('open'); });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && menu.open) { menu.removeAttribute('open'); menu.firstChild.focus(); }
  });

  /* ---- the banner, as on learn's knowledgebase (.kbbanner in kb.css); none in English ---- */
  var banner = document.createElement('div');
  banner.className = 'kbbanner'; banner.hidden = true;
  bar.parentNode.insertBefore(banner, bar.nextSibling);

  function sync() {
    var loc = locale(), p = page();
    [].forEach.call(menu.querySelectorAll('a'), function (a) {
      var l = a.getAttribute('data-loc');
      a.href = '#' + (l ? '/' + l : '') + p;
    });
    menu.firstChild.setAttribute('aria-label', window.KB_T('lang'));
    var name = p.split('?')[0].replace(/^\//, '').replace(/\.md$/, '');
    var text = loc && T[loc][PAGES[loc] && PAGES[loc].indexOf(name) === -1 ? 'english' : 'banner'];
    banner.hidden = !text;
    if (text) banner.innerHTML = '<span>' + text.replace('{a}', ' <a href="#/' + loc + '/contributing">').replace('{/a}', '</a>') + '</span>';
    // kb.js measures the banner only while it shows.
    else document.documentElement.style.setProperty('--kbbanner-h', '0px');
  }
  window.addEventListener('hashchange', sync);
  sync();
})();
