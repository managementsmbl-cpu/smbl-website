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

  /* Formulare: senden an den Formular-Dienst aus assets/config.js. Steht dort noch der Platzhalter
     (oder schlägt das Senden fehl), öffnet sich wie bisher das Mailprogramm mit der fertigen Nachricht. */
  var EP = (window.SMBL_FORMS && window.SMBL_FORMS.endpoint) || '';
  var LIVE = /^https:\/\/\S+$/.test(EP) && EP.indexOf('DEINE-FORM-ID') < 0;
  var collect = function (form) {
    var lines = [], pairs = [];
    form.querySelectorAll('[data-label]').forEach(function (el) {
      var label = el.getAttribute('data-label'), val = '';
      if (el.tagName === 'FIELDSET') {
        val = [].slice.call(el.querySelectorAll('input:checked')).map(function (i) { return i.getAttribute('data-text') || i.value; }).join(', ');
      } else { val = (el.value || '').trim(); }
      if (val) { lines.push(label + ': ' + val); pairs.push([label, val]); }
    });
    var src = form.getAttribute('data-source') || '';
    try {
      var sp = new URLSearchParams(location.search), extra = [];
      ['q', 'utm_source', 'utm_medium', 'utm_campaign'].forEach(function (k) { var v = sp.get(k); if (v) extra.push(k + '=' + v.slice(0, 60)); });
      if (extra.length) src += ' (' + extra.join(', ') + ')';
    } catch (e) {}
    if (src) { lines.push('Quelle: ' + src); pairs.push(['Quelle', src]); }
    var subject = form.getAttribute('data-subject') || 'Anfrage über smblmedia.com';
    var who = form.querySelector('[name="name"]');
    if (who && who.value) subject += ' · ' + who.value.trim();
    return { lines: lines, pairs: pairs, subject: subject };
  };
  var mailto = function (form, msg) {
    location.href = 'mailto:' + form.getAttribute('data-mailto') + '?subject=' + encodeURIComponent(msg.subject) + '&body=' + encodeURIComponent(msg.lines.join('\n') + '\n');
  };
  d.querySelectorAll('form[data-mailto]').forEach(function (form) {
    var sie = !form.hasAttribute('data-du');
    var note = form.querySelector('[data-form-note]');
    if (LIVE && note) note.innerHTML = (sie ? 'Ihre Angaben gehen über unseren Formular-Dienst Formspree an info@smblmedia.com.' : 'Deine Angaben gehen über unseren Formular-Dienst Formspree an info@smblmedia.com.') + ' Mehr im <a href="datenschutz.html">Datenschutz</a>.';
    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var trap = form.querySelector('.hp input');
      if (trap && trap.value) return;
      if (!form.reportValidity()) return;
      var msg = collect(form), ok = form.querySelector('.form__ok'), btn = form.querySelector('button[type="submit"]');
      var show = function (txt) { if (ok) { ok.textContent = txt; ok.hidden = false; } };
      if (!LIVE) {
        mailto(form, msg);
        show(sie ? 'Ihr Mailprogramm sollte sich geöffnet haben. Wenn nicht, schreiben Sie direkt an info@smblmedia.com.' : 'Dein Mailprogramm sollte sich geöffnet haben. Wenn nicht, schreib direkt an info@smblmedia.com.');
        return;
      }
      var fd = new FormData();
      msg.pairs.forEach(function (p) { fd.append(p[0], p[1]); });
      var mail = form.querySelector('[name="email"]');
      if (mail && mail.value) fd.append('_replyto', mail.value.trim());
      fd.append('_subject', msg.subject);
      if (btn) { btn.disabled = true; btn.setAttribute('aria-busy', 'true'); }
      fetch(EP, { method: 'POST', body: fd, headers: { Accept: 'application/json' } })
        .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
        .then(function () {
          form.querySelectorAll('.field,.fieldset,.consent,.row2,button[type="submit"],[data-form-note]').forEach(function (el) { el.hidden = true; });
          show(sie ? 'Danke, ist angekommen. Wir melden uns innerhalb von 24 Stunden, meist schneller.' : 'Danke, ist angekommen. Wir melden uns innerhalb von 24 Stunden, meist schneller.');
          if (ok) { ok.classList.add('is-done'); ok.setAttribute('tabindex', '-1'); ok.focus(); }
        })
        .catch(function () {
          if (btn) { btn.disabled = false; btn.removeAttribute('aria-busy'); }
          show(sie ? 'Das hat nicht geklappt. Wir öffnen stattdessen Ihr Mailprogramm mit der fertigen Nachricht.' : 'Das hat nicht geklappt. Wir öffnen stattdessen dein Mailprogramm mit der fertigen Nachricht.');
          mailto(form, msg);
        });
    });
  });

  /* Reform-Check: Selbst-Check, rechnet nur im Browser. Nichts wird gespeichert. */
  var rc = d.querySelector('[data-rc]'), rcData = d.getElementById('rc-data');
  if (rc && rcData) {
    var RC = JSON.parse(rcData.textContent);
    var boxes = [].slice.call(rc.querySelectorAll('.rc__item input'));
    var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
    var verdict = function (t) {
      if (t < 40) return 'Online sieht man von Ihrer Fahrschule noch wenig. Die gute Nachricht: Mit wenigen Schritten heben Sie sich in Ihrem Ort ab.';
      if (t < 70) return 'Eine solide Basis. Was fehlt, sind vor allem Gesichter und Videos, also genau das, wonach 17-Jährige entscheiden.';
      return 'Gut aufgestellt. Jetzt geht es darum, vor Juli 2027 bekannter zu sein als die Fahrschulen in der Nachbarschaft.';
    };
    var touched = boxes.some(function (b) { return b.checked; });
    var update = function () {
      var on = {}, total = 0, per = {};
      boxes.forEach(function (b) { var k = b.value[0]; per[k] = per[k] || 0; if (b.checked) { on[b.value] = 1; per[k] += 5; total += 5; } });
      rc.querySelectorAll('[data-rc-area]').forEach(function (el) { el.textContent = per[el.getAttribute('data-rc-area')] + ' / 25'; });
      rc.querySelectorAll('[data-rc-bar]').forEach(function (el) { var v = per[el.getAttribute('data-rc-bar')]; el.style.width = (v * 4) + '%'; el.classList.toggle('lo', v <= 10); });
      rc.querySelectorAll('[data-rc-total]').forEach(function (el) { el.textContent = total; });
      if (!touched) return;
      rc.querySelector('[data-rc-verdict]').textContent = verdict(total);
      var fx = RC.prio.filter(function (c) { return !on[c]; }).slice(0, 3);
      var list = rc.querySelector('[data-rc-fixlist]');
      list.innerHTML = fx.length ? fx.map(function (c) { var f = RC.fixes[c]; return '<li><b>' + esc(f[0]) + '</b>' + esc(f[1]) + '</li>'; }).join('')
        : '<li><b>Tempo vor Juli 2027</b>Ihre Grundlagen stehen. Jetzt entscheidet, ob man Ihre Fahrlehrer kennt, bevor die Schüler im Sommer vergleichen.</li>';
      rc.querySelector('[data-rc-fixes]').hidden = false;
      var areas = [].slice.call(rc.querySelectorAll('.rc__area')).map(function (f) { return f.querySelector('legend > span').textContent.replace(/^\d+/, '') + ' ' + f.querySelector('[data-rc-area]').textContent; });
      var outs = { score: total + ' / 100', areas: areas.join(' · '), code: Object.keys(on).sort().join(' ') || '(keine Häkchen)' };
      rc.querySelectorAll('[data-rc-out]').forEach(function (el) { el.value = outs[el.getAttribute('data-rc-out')]; });
    };
    rc.addEventListener('change', function (e) { if (e.target.closest('.rc__item')) { touched = true; update(); } });
    update();
  }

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
