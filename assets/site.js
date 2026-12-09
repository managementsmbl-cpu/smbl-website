/* SMBL 2027 · kleines Skript, keine Abhängigkeiten, kein Tracking */
(function () {
  'use strict';
  var d = document, root = d.documentElement;

  /* Akzent-Vergleich: ?accent=gelb */
  try {
    var q = new URLSearchParams(location.search);
    if (q.get('accent') === 'gelb') root.setAttribute('data-accent', 'gelb');
  } catch (e) {}

  /* Header: Linie beim Scrollen, Menü mobil */
  var hdr = d.querySelector('.hdr');
  if (hdr) {
    var onScroll = function () { hdr.classList.toggle('is-scrolled', window.scrollY > 8); };
    onScroll(); window.addEventListener('scroll', onScroll, { passive: true });
    var mb = hdr.querySelector('.menu-btn');
    if (mb) {
      mb.addEventListener('click', function () {
        var open = hdr.classList.toggle('is-open');
        mb.setAttribute('aria-expanded', String(open));
        mb.textContent = open ? 'Schließen' : 'Menü';
        d.body.style.overflow = open ? 'hidden' : '';
      });
      hdr.querySelectorAll('.nav a').forEach(function (a) {
        a.addEventListener('click', function () {
          hdr.classList.remove('is-open'); mb.setAttribute('aria-expanded', 'false'); mb.textContent = 'Menü'; d.body.style.overflow = '';
        });
      });
    }
  }

  /* HUD-Timecode zählt mit (nicht bei reduzierter Bewegung) */
  var still = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var tcs = [].slice.call(d.querySelectorAll('[data-tc]'));
  var pad = function (n) { return (n < 10 ? '0' : '') + n; };
  var fmt = function (s) { return pad(Math.floor(s / 3600)) + ':' + pad(Math.floor(s / 60) % 60) + ':' + pad(s % 60); };
  tcs.forEach(function (el) { el._s = parseInt(el.getAttribute('data-tc'), 10) || 0; el.textContent = fmt(el._s); });
  if (tcs.length && !still) setInterval(function () { tcs.forEach(function (el) { el._s++; el.textContent = fmt(el._s); }); }, 1000);

  /* Ortszeit Bayreuth im Footer */
  var clocks = d.querySelectorAll('[data-clock]');
  var tick = function () {
    var t;
    try { t = new Intl.DateTimeFormat('de-DE', { timeZone: 'Europe/Berlin', hour: '2-digit', minute: '2-digit' }).format(new Date()); }
    catch (e) { t = ''; }
    clocks.forEach(function (c) { c.textContent = t; });
  };
  if (clocks.length) { tick(); setInterval(tick, 30000); }
  d.querySelectorAll('[data-year]').forEach(function (y) { y.textContent = new Date().getFullYear(); });

  /* Thema per URL vorauswählen: ?thema=fahrschule */
  try {
    var thema = new URLSearchParams(location.search).get('thema');
    if (thema) {
      var r = d.querySelector('input[name="thema"][value="' + thema.replace(/[^a-z-]/g, '') + '"]');
      if (r) r.checked = true;
    }
  } catch (e) {}

  /* Formulare: öffnen das Mailprogramm mit vorausgefüllter Nachricht (kein Server, kein Dienstleister) */
  d.querySelectorAll('form[data-mailto]').forEach(function (form) {
    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      if (form.querySelector('.hp input') && form.querySelector('.hp input').value) return;
      if (!form.reportValidity()) return;
      var lines = [];
      form.querySelectorAll('[data-label]').forEach(function (el) {
        var label = el.getAttribute('data-label'), val = '';
        if (el.tagName === 'FIELDSET') {
          var picked = [].slice.call(el.querySelectorAll('input:checked')).map(function (i) { return i.getAttribute('data-text') || i.value; });
          val = picked.join(', ');
        } else { val = (el.value || '').trim(); }
        if (val) lines.push(label + ': ' + val);
      });
      var src = form.getAttribute('data-source') || '';
      try {
        var sp = new URLSearchParams(location.search), extra = [];
        ['q', 'utm_source', 'utm_medium', 'utm_campaign'].forEach(function (k) { var v = sp.get(k); if (v) extra.push(k + '=' + v.slice(0, 60)); });
        if (extra.length) src += ' (' + extra.join(', ') + ')';
      } catch (e) {}
      if (src) lines.push('Quelle: ' + src);
      var subject = form.getAttribute('data-subject') || 'Anfrage über smblmedia.com';
      var who = form.querySelector('[name="name"]');
      if (who && who.value) subject += ' · ' + who.value.trim();
      location.href = 'mailto:' + form.getAttribute('data-mailto') + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(lines.join('\n') + '\n');
      var ok = form.querySelector('.form__ok');
      if (ok) ok.hidden = false;
    });
  });

  /* Kalender erst nach Klick laden (Calendly, USA) */
  d.querySelectorAll('[data-cal]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var box = btn.closest('.box');
      var url = btn.getAttribute('data-cal');
      var f = d.createElement('iframe');
      f.src = url + (url.indexOf('?') > -1 ? '&' : '?') + 'hide_gdpr_banner=1&embed_type=Inline&embed_domain=' + encodeURIComponent(location.hostname || 'smblmedia.com');
      f.title = 'Termin buchen (Calendly)';
      f.loading = 'lazy';
      f.style.cssText = 'width:100%;height:680px;border:0;display:block;background:#fff';
      var wrap = d.createElement('div'); wrap.className = 'cal-frame'; wrap.appendChild(f);
      box.replaceWith(wrap);
    });
  });
})();
