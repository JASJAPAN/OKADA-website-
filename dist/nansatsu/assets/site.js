/* 南薩農場 鹿児島天文館店 */
(function () {
  /* 主力コースの献立：鍋なし／鍋ありの切り替え */
  document.querySelectorAll('[data-course]').forEach(function (box) {
    function nabe(v) {
      box.querySelectorAll('[data-nabe]').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.nabe === v ? 'true' : 'false'); });
      box.querySelectorAll('[data-kon]').forEach(function (k) { k.hidden = k.dataset.kon !== v; });
    }
    box.addEventListener('click', function (ev) { var n = ev.target.closest('[data-nabe]'); if (n) nabe(n.dataset.nabe); });
    nabe('no');
  });
  /* #c8000 のようなリンクで来たら、その価格の献立を開く */
  function openHash() { var el = document.getElementById((location.hash || '#').slice(1)); if (el && el.tagName === 'DETAILS') el.open = true; }
  window.addEventListener('hashchange', openHash); openHash();

  /* 営業中の表示（日本時間 16:00〜24:00、毎日） */
  document.querySelectorAll('[data-status]').forEach(function (el) {
    var now = new Date(Date.now() + 9 * 3600 * 1000), open = now.getUTCHours() >= 16;
    el.classList.toggle('on', open);
    el.querySelector('span').textContent = (open ? 'ただいま営業中' : 'ただいま準備中') + '　16:00〜24:00　毎日営業';
  });

  /* 住所コピー */
  document.addEventListener('click', function (ev) {
    var b = ev.target.closest('[data-copy]'); if (!b) return;
    var addr = b.closest('.mapbox').querySelector('[data-addr]').textContent, label = b.textContent;
    try { navigator.clipboard.writeText(addr).then(function () { b.textContent = b.dataset.done; setTimeout(function () { b.textContent = label; }, 1800); }, function () {}); } catch (e) {}
  });

  /* 下の固定バーは、最初の画面を過ぎてから出す */
  var bar = document.querySelectorAll('.bar');
  function onScroll() { var on = window.scrollY > 500; bar.forEach(function (b) { b.classList.toggle('show', on); }); }
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
})();
