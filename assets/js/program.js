/* CEYTEQ — Digital Race · Program detail page behaviour
   Front-end only. Persists only the chosen interface language. */
(function () {
  'use strict';

  var WA_NUMBER = '94788607143';
  var LANG_KEY = 'ceyteq_lang';
  var lang = 'en';

  var WA_TEXT = {
    en: {
      ask: 'Hello CEYTEQ,\n\nI would like to know more about the Digital Race program. Please share the details and the next steps.\n\nThank you.',
      consult: 'Hello CEYTEQ,\n\nI would like to request a business consultation for the Digital Race program. Please let me know a suitable time to talk.\n\nThank you.',
      join: 'Hello CEYTEQ,\n\nI am interested in joining the Digital Race monthly promotional program (USD 50). Please share the registration details and the next steps.\n\nThank you.'
    },
    si: {
      ask: 'ආයුබෝවන් CEYTEQ,\n\nDigital Race ක්‍රමය ගැන මට වැඩි තොරතුරු දැනගන්න ඕන. කරුණාකර විස්තර සහ ඊළඟ පියවර කියන්න.\n\nඔබට ස්තුතියි.',
      consult: 'ආයුබෝවන් CEYTEQ,\n\nDigital Race ක්‍රමය සඳහා ව්‍යාපාර උපදේශනයක් ඉල්ලමි. කතා කිරීමට සුදුසු වේලාවක් කියන්න.\n\nඔබට ස්තුතියි.',
      join: 'ආයුබෝවන් CEYTEQ,\n\nමම Digital Race මාසික ප්‍රචාරණ ක්‍රමයට (USD 50) සම්බන්ධ වීමට උනන්දුවෙන් සිටිමි. කරුණාකර ලියාපදිංචි තොරතුරු සහ ඊළඟ පියවර කියන්න.\n\nඔබට ස්තුතියි.'
    }
  };

  function $(s, c) { return (c || document).querySelector(s); }
  function $$(s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); }
  function waLink(text) { return 'https://wa.me/' + WA_NUMBER + '?text=' + encodeURIComponent(text); }

  function applyLanguage(next) {
    lang = next === 'si' ? 'si' : 'en';
    $$('[data-en]').forEach(function (el) {
      var v = el.getAttribute('data-' + lang);
      if (v !== null) el.textContent = v;
    });
    $$('[data-en-aria]').forEach(function (el) {
      var v = el.getAttribute('data-' + lang + '-aria');
      if (v !== null) el.setAttribute('aria-label', v);
    });
    $$('[data-en-alt]').forEach(function (el) {
      var v = el.getAttribute('data-' + lang + '-alt');
      if (v !== null) el.setAttribute('alt', v);
    });
    $$('[data-lang-btn]').forEach(function (b) {
      b.setAttribute('aria-pressed', b.getAttribute('data-lang-btn') === lang ? 'true' : 'false');
      b.setAttribute('aria-label', b.getAttribute('data-lang-btn') === 'si' ? 'සිංහල භාෂාවට මාරු වන්න' : 'Switch to English');
    });
    document.documentElement.setAttribute('lang', lang);
    document.documentElement.setAttribute('data-lang', lang);
    refreshWhatsAppLinks();
    updateShareLinks();
    try { localStorage.setItem(LANG_KEY, lang); } catch (e) {}
  }

  function refreshWhatsAppLinks() {
    $$('[data-wa]').forEach(function (a) {
      var key = a.getAttribute('data-wa');
      var msg = (WA_TEXT[lang] && WA_TEXT[lang][key]) || WA_TEXT.en[key] || '';
      a.setAttribute('href', waLink(msg));
      a.setAttribute('target', '_blank');
      a.setAttribute('rel', 'noopener');
    });
  }

  function pageUrl() {
    var canonical = document.querySelector('link[rel="canonical"]');
    return canonical ? canonical.href : window.location.href.split('#')[0];
  }

  function updateShareLinks() {
    var url = pageUrl();
    var title = document.title;
    var fb = $('#shareFacebook');
    if (fb) fb.href = 'https://www.facebook.com/sharer/sharer.php?u=' + encodeURIComponent(url);
    var wa = $('#shareWhatsApp');
    if (wa) {
      var msg = lang === 'si'
        ? 'CEYTEQ Digital Race — ' + title + '\n' + url
        : 'CEYTEQ Digital Race — ' + title + '\n' + url;
      wa.href = 'https://wa.me/?text=' + encodeURIComponent(msg);
      wa.target = '_blank';
      wa.rel = 'noopener';
    }
  }

  function initShare() {
    var copy = $('#copyLink');
    if (!copy) return;
    copy.addEventListener('click', function () {
      var done = function () {
        var original = copy.getAttribute('data-' + lang) || copy.textContent;
        copy.textContent = copy.getAttribute('data-copied-' + lang) || 'Copied';
        setTimeout(function () { copy.textContent = original; }, 2200);
      };
      var text = pageUrl();
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(done).catch(function () { fallback(text, done); });
      } else { fallback(text, done); }
    });
    function fallback(text, done) {
      var ta = document.createElement('textarea');
      ta.value = text; ta.setAttribute('readonly', '');
      ta.style.position = 'fixed'; ta.style.opacity = '0';
      document.body.appendChild(ta); ta.select();
      try { document.execCommand('copy'); done(); } catch (e) {}
      document.body.removeChild(ta);
    }
  }

  function initNav() {
    var burger = $('#burger');
    var panel = $('#mobilenav');
    if (!burger || !panel) return;
    function close() { panel.classList.remove('is-open'); burger.setAttribute('aria-expanded', 'false'); }
    burger.addEventListener('click', function () {
      var open = panel.classList.toggle('is-open');
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    $$('#mobilenav a').forEach(function (a) { a.addEventListener('click', close); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
    window.addEventListener('resize', function () { if (window.innerWidth >= 1000) close(); });
  }

  function initReveal() {
    var items = $$('.reveal');
    if (!('IntersectionObserver' in window)) {
      items.forEach(function (el) { el.classList.add('is-in'); });
      return;
    }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) { entry.target.classList.add('is-in'); io.unobserve(entry.target); }
      });
    }, { rootMargin: '0px 0px -6% 0px', threshold: 0.05 });
    items.forEach(function (el) { io.observe(el); });
  }

  function initToTop() {
    var btn = $('#toTop');
    if (!btn) return;
    var ticking = false;
    window.addEventListener('scroll', function () {
      if (ticking) return;
      ticking = true;
      window.requestAnimationFrame(function () {
        btn.classList.toggle('is-on', window.pageYOffset > 620);
        ticking = false;
      });
    }, { passive: true });
    btn.addEventListener('click', function () { window.scrollTo({ top: 0, behavior: 'smooth' }); });
  }

  function boot() {
    var saved = null;
    try { saved = localStorage.getItem(LANG_KEY); } catch (e) {}
    if (!saved) {
      var nav = (navigator.language || 'en').toLowerCase();
      if (nav.indexOf('si') === 0) saved = 'si';
    }
    applyLanguage(saved || 'en');
    $$('.lang-btn').forEach(function (b) {
      b.addEventListener('click', function () { applyLanguage(b.getAttribute('data-lang-btn')); });
    });
    initNav();
    initShare();
    initReveal();
    initToTop();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
