(function () {
  var grid = document.getElementById('grid');
  if (!grid) return;
  var cards = Array.prototype.slice.call(grid.querySelectorAll('.card'));
  var chips = Array.prototype.slice.call(document.querySelectorAll('.chip[data-filter]'));
  var search = document.getElementById('search');
  var empty = document.getElementById('empty');
  var countEl = document.getElementById('count');
  var lang = (document.documentElement.lang || 'zh').toLowerCase().indexOf('zh') === 0 ? 'zh' : 'en';
  var unit = lang === 'zh' ? '个项目' : 'projects';
  var active = 'all';
  function apply() {
    var q = (search && search.value || '').trim().toLowerCase();
    var shown = 0;
    cards.forEach(function (card) {
      var catOk = active === 'all' || card.getAttribute('data-cat') === active;
      var text = (card.getAttribute('data-search') || '').toLowerCase();
      var qOk = !q || text.indexOf(q) !== -1;
      var ok = catOk && qOk;
      card.classList.toggle('is-hidden', !ok);
      if (ok) shown += 1;
    });
    if (empty) empty.classList.toggle('show', shown === 0);
    if (countEl) countEl.textContent = String(shown);
  }
  chips.forEach(function (chip) {
    chip.addEventListener('click', function () {
      active = chip.getAttribute('data-filter') || 'all';
      chips.forEach(function (c) { c.classList.toggle('active', c === chip); });
      apply();
    });
  });
  if (search) search.addEventListener('input', apply);
  apply();
})();
