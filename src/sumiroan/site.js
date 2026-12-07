/* 炭炉庵 天文館店 */
(function () {
  var PREVIEW = !!window.SR_PREVIEW;
  var LANGS = 'ja|en', PAGES = '[a-z0-9-]+';

  /* プレビュー専用: 1ファイルの中で言語とページを切り替える */
  function show(lang, page, anchor) {
    var id = lang + '-' + page;
    var target = document.querySelector('.view[data-view="' + id + '"]');
    if (!target) return;
    document.querySelectorAll('.view').forEach(function (v) { v.hidden = v !== target; });
    document.documentElement.lang = lang;
    target.querySelectorAll('img[data-img]').forEach(function (im) {
      var k = im.getAttribute('data-img');
      if (window.SR_IMG && window.SR_IMG[k]) { im.src = window.SR_IMG[k]; im.removeAttribute('data-img'); }
    });
    setStatus(target); reveal();
    var el = anchor ? target.querySelector('#' + anchor) : null;
    if (el) el.scrollIntoView(); else window.scrollTo(0, 0);
    try { history.replaceState(null, '', '#' + id); } catch (e) {}
  }
  if (PREVIEW) {
    document.addEventListener('click', function (ev) {
      var a = ev.target.closest('a[data-go]');
      if (!a) return;
      ev.preventDefault();
      closeDrawer();
      var p = a.getAttribute('data-go').split(':');
      show(p[0], p[1], p[2]);
    });
    window.addEventListener('hashchange', function () {
      var h = (location.hash || '').replace('#', '').match(new RegExp('^(' + LANGS + ')-(' + PAGES + ')$'));
      if (h) show(h[1], h[2], '');
    });
  }

  /* 営業中の表示（日本時間 16:00〜24:00、無休） */
  function setStatus(scope) {
    (scope || document).querySelectorAll('.status').forEach(function (el) {
      var now = new Date(Date.now() + 9 * 3600 * 1000);
      var open = now.getUTCHours() >= 16;
      el.querySelector('span').textContent = (open ? el.dataset.open : el.dataset.closed) + '｜16:00–24:00';
      el.classList.toggle('on', open);
    });
  }

  /* 出現の動き */
  function reveal() {
    var h = window.innerHeight || 800;
    document.querySelectorAll('.rv:not(.in)').forEach(function (x) {
      if (!x.offsetParent) return;
      if (x.getBoundingClientRect().top < h * 0.94) x.classList.add('in');
    });
  }
  var tick = false;
  window.addEventListener('scroll', function () {
    if (tick) return; tick = true;
    requestAnimationFrame(function () {
      tick = false; reveal();
      var on = window.scrollY > (window.innerHeight || 700) * 0.7;
      document.querySelectorAll('.hd').forEach(function (h) { h.classList.toggle('solid', window.scrollY > 40); });
      document.querySelectorAll('.bar').forEach(function (b) {
        if (!b.offsetParent && getComputedStyle(b).display === 'none') return;
        var scope = b.closest('.view') || document, hb = scope.querySelector('.hero .btns'), show = on;
        if (hb) show = hb.getBoundingClientRect().bottom < 64;   /* ヒーローの予約ボタンが画面から出てから */
        var rs = scope.querySelector('.rsv');
        if (rs && rs.getBoundingClientRect().top < (window.innerHeight || 700) * 0.6) show = false;   /* 最後の予約の段では重ねない */
        b.classList.toggle('show', show);
      });
    });
  }, { passive: true });
  window.addEventListener('resize', reveal);
  window.addEventListener('load', reveal);
  setTimeout(function () { document.querySelectorAll('.rv').forEach(function (x) { if (x.offsetParent) x.classList.add('in'); }); }, 2500);

  /* スマホのメニュー */
  function closeDrawer() {
    document.querySelectorAll('.drawer.open').forEach(function (d) { d.classList.remove('open'); });
    document.querySelectorAll('.burger').forEach(function (b) { b.setAttribute('aria-expanded', 'false'); });
    document.body.style.overflow = '';
  }
  document.addEventListener('click', function (ev) {
    var bg = ev.target.closest('.burger');
    if (bg) {
      var d = bg.closest('.hd').nextElementSibling, on = !d.classList.contains('open');
      closeDrawer();
      if (on) { d.classList.add('open'); bg.setAttribute('aria-expanded', 'true'); document.body.style.overflow = 'hidden'; }
    } else if (ev.target.closest('.drawer a')) closeDrawer();
  });

  /* 住所コピー */
  document.addEventListener('click', function (ev) {
    var b = ev.target.closest('[data-copy]');
    if (!b) return;
    var addr = b.closest('.mapbox').querySelector('[data-addr]').textContent, label = b.textContent;
    try { navigator.clipboard.writeText(addr).then(function () { b.textContent = b.dataset.done; setTimeout(function () { b.textContent = label; }, 1800); }, function () {}); } catch (e) {}
  });

  /* 予約リクエスト: 受け口が使えるときだけフォームを出す。使えない間は電話の案内だけ */
  var API = window.SR_API || '';
  function setForm(on) { document.querySelectorAll('[data-rsv-box]').forEach(function (x) { x.hidden = !on; }); }
  setForm(false);
  if (!PREVIEW && API) {
    fetch(API + '/status?store=' + encodeURIComponent(window.SR_STORE || '')).then(function (r) { return r.json(); })
      .then(function (j) { if (j.configured) setForm(true); }).catch(function () {});
  }
  document.querySelectorAll('form[data-rsv]').forEach(function (form) {
    var dateEl = form.querySelector('input[type="date"]');
    if (dateEl) dateEl.min = new Date(Date.now() + 9 * 3600 * 1000).toISOString().slice(0, 10);
    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var msg = form.querySelector('.msg'), btn = form.querySelector('button[type="submit"]');
      msg.textContent = '';
      if (!form.checkValidity()) { msg.textContent = msg.dataset.req; var bad = form.querySelector(':invalid'); if (bad) bad.focus(); return; }
      var fd = new FormData(form);
      btn.disabled = true; btn.textContent = btn.dataset.sending;
      fetch(API + '/reserve', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams(fd).toString() })
        .then(function (r) {
          if (!r.ok) throw new Error(r.status);
          var done = form.nextElementSibling, ul = done.querySelector('ul');
          ul.innerHTML = '';
          ['date', 'time', 'people', 'course', 'name', 'email'].forEach(function (k) { var li = document.createElement('li'); li.textContent = fd.get(k); ul.appendChild(li); });
          form.hidden = true; done.hidden = false; done.focus();
        })
        .catch(function () { msg.textContent = msg.dataset.err; btn.disabled = false; btn.textContent = btn.dataset.label; });
    });
  });

  if (PREVIEW) {
    var m0 = (location.hash || '').replace('#', '').match(new RegExp('^(' + LANGS + ')-(' + PAGES + ')$'));
    show(m0 ? m0[1] : 'ja', m0 ? m0[2] : 'top', '');
  } else { setStatus(document); reveal(); }

  /* 見取り図：押すと大きく表示 */
  document.addEventListener('click', function (ev) {
    var li = ev.target.closest && ev.target.closest('.floor li');
    if (!li) return;
    var was = li.classList.contains('zoom');
    li.parentNode.querySelectorAll('li.zoom').forEach(function (x) { x.classList.remove('zoom'); });
    if (!was) { li.classList.add('zoom'); li.scrollIntoView({ block: 'center', behavior: 'smooth' }); }
    track('floorplan_select', { label: (li.querySelector('h3') || {}).textContent });
  });
  /* 計測：GA4（gtag／dataLayer）が入っていれば送る。入っていなければ何もしない */
  function track(name, p) {
    p = p || {}; p.language = document.documentElement.lang || 'ja';
    if (typeof window.gtag === 'function') window.gtag('event', name, p);
    else if (Array.isArray(window.dataLayer)) { p.event = name; window.dataLayer.push(p); }
  }
  document.addEventListener('click', function (ev) {
    var a = ev.target.closest && ev.target.closest('a[href]');
    if (!a) return;
    var h = a.getAttribute('href');
    if (h.indexOf('hotpepper.jp') > -1) track('reservation_click', { booking_provider: 'hotpepper', cta_position: a.getAttribute('data-cta') || 'other' });
    else if (h.indexOf('tel:') === 0) track('phone_click', { cta_position: a.closest('.bar') ? 'sticky' : a.closest('.hero') ? 'hero' : a.closest('#layout') ? 'floorplan' : 'other' });
  });
})();

/* 最初の画面の写真を切り替える */
(function () {
  var box = document.querySelector('.hero-media');
  if (!box || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var sl = [].slice.call(box.querySelectorAll('img.sl'));
  if (sl.length < 2) return;
  function start() {
    sl.forEach(function (im) { if (im.dataset.src) { im.src = im.dataset.src; im.removeAttribute('data-src'); } });
    var i = 0;
    setInterval(function () {
      if (document.hidden) return;
      var n = (i + 1) % sl.length;
      if (!sl[n].complete) return;
      sl[n].classList.remove('on'); void sl[n].offsetWidth; sl[n].classList.add('on');
      var p = sl[i]; p.classList.add('out'); p.classList.remove('on');
      setTimeout(function () { p.classList.remove('out'); }, 2000);
      i = n;
    }, 6500);
  }
  if (document.readyState === 'complete') setTimeout(start, 1200); else window.addEventListener('load', function () { setTimeout(start, 1200); });
})();
