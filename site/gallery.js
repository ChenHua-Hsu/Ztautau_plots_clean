// Filter the figure cards of a version page by name or caption; hides sections left without a match.
(function () {
  var box = document.getElementById('filter');
  if (!box) return;
  var cards = Array.prototype.slice.call(document.querySelectorAll('.card'));
  var shown = document.getElementById('shown');
  function apply() {
    var q = box.value.trim().toLowerCase().split(/\s+/).filter(Boolean), n = 0;
    cards.forEach(function (c) {
      var k = c.getAttribute('data-key'), ok = q.every(function (w) { return k.indexOf(w) >= 0; });
      c.classList.toggle('hidden', !ok); if (ok) n++;
    });
    document.querySelectorAll('section[id]').forEach(function (s) {
      if (s.id === 'readme') return;
      var any = s.querySelector('.card:not(.hidden)');
      s.classList.toggle('hidden', q.length > 0 && !any);
    });
    shown.textContent = q.length ? n + ' of ' + cards.length + ' figures' : cards.length + ' figures';
  }
  box.addEventListener('input', apply); apply();
})();
