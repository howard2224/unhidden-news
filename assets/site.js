/* Unhidden News feed behaviour: read the feed by mark, by beat, and by
   lane, in house order or newest first. State rides in the URL hash so a
   filtered view can be linked and read back: #mark=Proven&beat=good-news
   &lane=Western&sort=newest. With no script, every card stands visible. */
(function () {
  var grid = document.querySelector('[data-feed-grid]');
  if (!grid) return;
  var cards = Array.prototype.slice.call(grid.querySelectorAll('.card'));
  var count = document.querySelector('[data-feed-count]');
  var empty = document.querySelector('[data-feed-empty]');
  var state = { mark: 'all', beat: 'all', lane: 'all', sort: 'house' };

  function readHash() {
    var h = window.location.hash.replace(/^#/, '');
    h.split('&').forEach(function (pair) {
      var kv = pair.split('=');
      if (kv.length === 2 && state.hasOwnProperty(kv[0])) {
        state[kv[0]] = decodeURIComponent(kv[1]);
      }
    });
  }
  function writeHash() {
    var parts = [];
    Object.keys(state).forEach(function (k) {
      if (state[k] !== 'all' && !(k === 'sort' && state[k] === 'house')) {
        parts.push(k + '=' + encodeURIComponent(state[k]));
      }
    });
    var url = parts.length ? '#' + parts.join('&') : window.location.pathname;
    window.history.replaceState(null, '', url);
  }
  function press(group, value) {
    document.querySelectorAll('[data-filter="' + group + '"]').forEach(function (b) {
      b.setAttribute('aria-pressed', b.getAttribute('data-value') === value ? 'true' : 'false');
    });
  }
  function apply() {
    var shown = 0;
    var ordered = cards.slice();
    if (state.sort === 'newest') {
      ordered.sort(function (a, b) {
        return (b.getAttribute('data-created') || '').localeCompare(a.getAttribute('data-created') || '');
      });
    } else {
      ordered.sort(function (a, b) {
        return Number(a.getAttribute('data-house')) - Number(b.getAttribute('data-house'));
      });
    }
    ordered.forEach(function (c) { grid.appendChild(c); });
    cards.forEach(function (c) {
      var ok = (state.mark === 'all' || c.getAttribute('data-mark') === state.mark) &&
               (state.beat === 'all' || c.getAttribute('data-beat') === state.beat) &&
               (state.lane === 'all' || c.getAttribute('data-region') === state.lane);
      c.hidden = !ok;
      if (ok) shown += 1;
    });
    if (count) {
      count.textContent = 'Showing ' + shown + ' of ' + cards.length + ' stories in the feed.';
    }
    if (empty) empty.hidden = shown !== 0;
    ['mark', 'beat', 'lane', 'sort'].forEach(function (g) { press(g, state[g]); });
    writeHash();
  }
  document.querySelectorAll('[data-filter]').forEach(function (b) {
    b.addEventListener('click', function () {
      state[b.getAttribute('data-filter')] = b.getAttribute('data-value');
      apply();
    });
  });
  readHash();
  apply();
})();
