/* 定額個室居酒屋 ここまで西郷 */
(function () {
  var CAP = 3850;
  function fmt(n) { return n.toLocaleString('ja-JP') + '円'; }

  /* 最初の画面のレシート：見えたら印字して、判を押す */
  var rcs = document.querySelectorAll('.rc-anim');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('go'); io.unobserve(en.target); } }); }, { threshold: .3 });
    rcs.forEach(function (r) { io.observe(r); });
  } else rcs.forEach(function (r) { r.classList.add('go'); });

  /* 定額のグラフ：見えたら線を引く */
  var ccs = document.querySelectorAll('.cchart');
  if ('IntersectionObserver' in window) {
    var io2 = new IntersectionObserver(function (es) { es.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io2.unobserve(en.target); } }); }, { threshold: .4 });
    ccs.forEach(function (c) { io2.observe(c); });
  } else ccs.forEach(function (c) { c.classList.add('in'); });

  /* お会計の計算 */
  document.querySelectorAll('.calc').forEach(function (box) {
    var cap = +box.dataset.cap || CAP, tEl = box.querySelector('[data-total]'), pEl = box.querySelector('[data-pay]'), mEl = box.querySelector('[data-msg]');
    function update() {
      var total = 0, n = 0;
      box.querySelectorAll('.calc-l li').forEach(function (li) {
        var q = +li.querySelector('output').value || 0; total += q * li.dataset.p; n += q; li.classList.toggle('on', q > 0);
      });
      var pay = Math.min(total, cap);
      tEl.textContent = fmt(total); tEl.classList.toggle('over', total > cap); pEl.textContent = fmt(pay);
      var bar = box.querySelector('[data-bar]'); if (bar) { bar.style.width = Math.min(100, total / cap * 100) + '%'; bar.parentNode.classList.toggle('full', total >= cap); }
      if (!n) mEl.textContent = 'まだ何も頼んでいません。';
      else if (total > cap) mEl.innerHTML = '<strong>' + fmt(total - cap) + '分は0円。</strong>ここから先は、いくら頼んでも' + fmt(cap) + '（税込3,850円）です。';
      else mEl.textContent = '上限まで、あと' + fmt(cap - total) + '。食べた分だけのお支払いです。';
      var inEl = box.querySelector('[data-in]'); if (inEl) inEl.textContent = '税込 ' + fmt(Math.round(pay * 1.1));
    }
    box.addEventListener('click', function (ev) {
      var b = ev.target.closest('button'); if (!b) return;
      if (b.hasAttribute('data-reset')) { box.querySelectorAll('output').forEach(function (o) { o.value = 0; o.textContent = '0'; }); update(); return; }
      var o = b.parentNode.querySelector('output'), v = Math.max(0, Math.min(20, (+o.value || 0) + (+b.dataset.d)));
      o.value = v; o.textContent = v; update();
    });
    box.querySelectorAll('.calc-l li').forEach(function (li) { var o = li.querySelector('output'); o.value = +li.dataset.q || 0; o.textContent = o.value; });
    update();
  });

  /* 下の固定バーは、最初の画面を過ぎてから出す */
  var bar = document.querySelectorAll('.bar');
  function onScroll() { var on = window.scrollY > 420; bar.forEach(function (b) { b.classList.toggle('show', on); }); }
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
})();
