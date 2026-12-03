/*
 * main.js — language switching, mobile navigation, e-mail link and contact
 * form validation. No dependencies. Content lives in i18n/{kk,ru,en}.js.
 */
(function () {
  'use strict';

  var SUPPORTED = ['kk', 'ru', 'en'];
  var DEFAULT_LANG = 'en';
  var STORAGE_KEY = 'site-lang';
  var dict = window.I18N || {};
  var currentLang = DEFAULT_LANG;

  document.documentElement.classList.add('js');

  /* ---------- storage (may throw in private mode or when blocked) ---------- */
  function readStoredLang() {
    try { return window.localStorage.getItem(STORAGE_KEY); } catch (e) { return null; }
  }
  function storeLang(lang) {
    try { window.localStorage.setItem(STORAGE_KEY, lang); } catch (e) { /* ignore */ }
  }

  function isSupported(lang) { return SUPPORTED.indexOf(lang) !== -1; }

  /* Priority: ?lang= in URL > saved choice > browser language > English. */
  function detectLang() {
    var fromUrl = new URLSearchParams(window.location.search).get('lang');
    if (isSupported(fromUrl)) return fromUrl;
    var saved = readStoredLang();
    if (isSupported(saved)) return saved;
    var nav = (navigator.language || '').slice(0, 2).toLowerCase();
    if (isSupported(nav)) return nav;
    return DEFAULT_LANG;
  }

  /* Look up a key; fall back to English so the page never shows a raw key. */
  function t(key) {
    var table = dict[currentLang] || {};
    if (Object.prototype.hasOwnProperty.call(table, key)) return table[key];
    var en = dict.en || {};
    if (Object.prototype.hasOwnProperty.call(en, key)) {
      if (window.console) console.warn('[i18n] missing "' + key + '" for ' + currentLang);
      return en[key];
    }
    return null;
  }

  /* Add ?lang=xx to internal page links so a shared link keeps the language. */
  function updateInternalLinks(lang) {
    var links = document.querySelectorAll('a[href]');
    for (var i = 0; i < links.length; i++) {
      var a = links[i];
      var href = a.getAttribute('href');
      if (!href || href.charAt(0) === '#' || /^[a-z][a-z0-9+.-]*:/i.test(href)) continue;
      if (!/\.html(\?|#|$)/.test(href)) continue;
      var hashIndex = href.indexOf('#');
      var hash = hashIndex >= 0 ? href.slice(hashIndex) : '';
      var path = (hashIndex >= 0 ? href.slice(0, hashIndex) : href).split('?')[0];
      a.setAttribute('href', path + '?lang=' + lang + hash);
    }
  }

  function applyLang(lang, persist) {
    if (!isSupported(lang)) lang = DEFAULT_LANG;
    currentLang = lang;
    document.documentElement.setAttribute('lang', lang);

    var nodes = document.querySelectorAll('[data-i18n]');
    for (var i = 0; i < nodes.length; i++) {
      var value = t(nodes[i].getAttribute('data-i18n'));
      if (value !== null) nodes[i].textContent = value;
    }

    /* data-i18n-attr="aria-label:key;placeholder:key2" */
    var attrNodes = document.querySelectorAll('[data-i18n-attr]');
    for (var j = 0; j < attrNodes.length; j++) {
      var pairs = attrNodes[j].getAttribute('data-i18n-attr').split(';');
      for (var k = 0; k < pairs.length; k++) {
        var parts = pairs[k].split(':');
        var v = t((parts[1] || '').trim());
        if (parts[0] && v !== null) attrNodes[j].setAttribute(parts[0].trim(), v);
      }
    }

    var page = document.body.getAttribute('data-page');
    var title = t('meta.' + page + '.title');
    var desc = t('meta.' + page + '.desc');
    if (title) document.title = title;
    if (desc) {
      var metaDesc = document.querySelector('meta[name="description"]');
      if (metaDesc) metaDesc.setAttribute('content', desc);
    }

    var buttons = document.querySelectorAll('.lang-btn');
    for (var b = 0; b < buttons.length; b++) {
      buttons[b].setAttribute('aria-pressed', String(buttons[b].getAttribute('data-lang') === lang));
    }

    updateInternalLinks(lang);

    if (persist) {
      storeLang(lang);
      try {
        var url = new URL(window.location.href);
        url.searchParams.set('lang', lang);
        window.history.replaceState(null, '', url.toString());
      } catch (e) { /* file:// or old browser: ignore */ }
    }

    refreshFormMessages();
  }

  /* ---------- mobile navigation ---------- */
  function initNav() {
    var toggle = document.querySelector('.nav-toggle');
    var nav = document.getElementById('site-nav');
    if (!toggle || !nav) return;

    function setOpen(open) {
      toggle.setAttribute('aria-expanded', String(open));
      nav.classList.toggle('is-open', open);
    }
    toggle.addEventListener('click', function () {
      setOpen(toggle.getAttribute('aria-expanded') !== 'true');
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') {
        setOpen(false);
        toggle.focus();
      }
    });
  }

  /* ---------- e-mail link (assembled to reduce harvesting by simple bots) ---------- */
  function initEmail() {
    var link = document.getElementById('email-link');
    if (!link) return;
    var address = link.getAttribute('data-user') + '@' + link.getAttribute('data-domain');
    var a = document.createElement('a');
    a.id = link.id;
    a.className = link.className;
    a.setAttribute('data-user', link.getAttribute('data-user'));
    a.setAttribute('data-domain', link.getAttribute('data-domain'));
    a.href = 'mailto:' + address;
    a.textContent = address;
    link.parentNode.replaceChild(a, link);
  }

  /* ---------- contact form ---------- */
  var EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  var formState = null; /* remembers the last result so it can be re-translated */

  function validate(values) {
    var errors = {};
    var name = values.name.trim();
    var message = values.message.trim();
    if (name.length < 2 || name.length > 60) errors.name = 'contact.err.name';
    if (!EMAIL_RE.test(values.email.trim()) || values.email.length > 120) errors.email = 'contact.err.email';
    if (message.length < 10 || message.length > 1000) errors.message = 'contact.err.message';
    return errors;
  }

  function buildMailto(values) {
    var link = document.getElementById('email-link');
    var to = link ? link.getAttribute('data-user') + '@' + link.getAttribute('data-domain') : '';
    var subject = t('contact.subject') + ' — ' + values.name.trim();
    var body = values.message.trim() + '\n\n— ' + values.name.trim() + ' <' + values.email.trim() + '>';
    return 'mailto:' + to + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
  }

  function showFieldErrors(form, errors) {
    ['name', 'email', 'message'].forEach(function (field) {
      var input = form.elements[field];
      var box = document.getElementById('cf-' + field + '-err');
      if (!input || !box) return;
      if (errors[field]) {
        input.setAttribute('aria-invalid', 'true');
        box.textContent = t(errors[field]);
        box.hidden = false;
      } else {
        input.removeAttribute('aria-invalid');
        box.textContent = '';
        box.hidden = true;
      }
    });
  }

  function renderStatus() {
    var status = document.getElementById('form-status');
    var form = document.getElementById('contact-form');
    if (!status || !form || !formState) return;
    status.className = 'form-status';
    status.textContent = '';
    if (formState.type === 'error') {
      status.classList.add('is-error');
      status.textContent = t('contact.err.summary');
      showFieldErrors(form, formState.errors);
    } else if (formState.type === 'success') {
      status.classList.add('is-success');
      status.appendChild(document.createTextNode(t('contact.ok') + ' '));
      var a = document.createElement('a');
      a.id = 'mailto-fallback';
      a.href = formState.mailto;
      a.textContent = t('contact.ok.link');
      status.appendChild(a);
    }
  }

  function refreshFormMessages() { if (formState) renderStatus(); }

  function initForm() {
    var form = document.getElementById('contact-form');
    if (!form) return;
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var values = {
        name: form.elements.name.value,
        email: form.elements.email.value,
        message: form.elements.message.value
      };
      var errors = validate(values);
      if (Object.keys(errors).length) {
        formState = { type: 'error', errors: errors };
        renderStatus();
        var first = form.querySelector('[aria-invalid="true"]');
        if (first) first.focus();
        return;
      }
      showFieldErrors(form, {});
      var mailto = buildMailto(values);
      formState = { type: 'success', mailto: mailto };
      renderStatus();
      window.location.href = mailto;
    });
  }

  /* ---------- start ---------- */
  function init() {
    initNav();
    initEmail();
    initForm();
    var buttons = document.querySelectorAll('.lang-btn');
    for (var i = 0; i < buttons.length; i++) {
      buttons[i].addEventListener('click', function () {
        applyLang(this.getAttribute('data-lang'), true);
      });
    }
    applyLang(detectLang(), false);
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
