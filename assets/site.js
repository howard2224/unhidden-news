/* Unhidden News feed behaviour: the Space's filter line (Mark, Source,
   Sort) over the front page's fall sections and the beat hubs. State
   rides in the URL hash so a filtered view can be linked and read
   back: #mark=Proven&source=outlet&sort=newest. With no script, every
   card stands visible in the build's standing order. */
(function () {
  var scope = document.querySelector('[data-feed-scope]');
  if (!scope) return;
  var cards = Array.prototype.slice.call(scope.querySelectorAll('.card'));
  var empty = document.querySelector('[data-feed-empty]');
  var clearBtn = document.querySelector('[data-clear-filters]');
  var select = document.querySelector('[data-sort-select]');
  var state = { mark: 'All', source: 'All', sort: 'importance' };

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
    if (state.mark !== 'All') parts.push('mark=' + encodeURIComponent(state.mark));
    if (state.source !== 'All') parts.push('source=' + encodeURIComponent(state.source));
    if (state.sort !== 'importance') parts.push('sort=' + encodeURIComponent(state.sort));
    var url = parts.length ? '#' + parts.join('&') : window.location.pathname;
    window.history.replaceState(null, '', url);
  }
  function press(group, value) {
    document.querySelectorAll('[data-filter="' + group + '"]').forEach(function (b) {
      b.setAttribute('aria-pressed', b.getAttribute('data-value') === value ? 'true' : 'false');
    });
  }
  function sortKey(c) {
    return {
      imp: Number(c.getAttribute('data-importance') || 0),
      house: Number(c.getAttribute('data-house') || 0),
      created: c.getAttribute('data-created') || '',
      blind: c.getAttribute('data-blindspot') === '1' ? 1 : 0
    };
  }
  function apply() {
    var gridList = [];
    cards.forEach(function (c) {
      if (gridList.indexOf(c.parentNode) === -1) gridList.push(c.parentNode);
    });
    gridList.forEach(function (grid) {
      var mine = cards.filter(function (c) { return c.parentNode === grid; });
      mine.sort(function (a, b) {
        var ka = sortKey(a), kb = sortKey(b);
        if (state.sort === 'newest') return kb.created.localeCompare(ka.created) || kb.house - ka.house;
        if (state.sort === 'house') return ka.house - kb.house;
        if (state.sort === 'blindspot') return (kb.blind - ka.blind) || (kb.imp - ka.imp) || (ka.house - kb.house);
        return (kb.imp - ka.imp) || (ka.house - kb.house);
      });
      mine.forEach(function (c) { grid.appendChild(c); });
    });
    var shown = 0;
    cards.forEach(function (c) {
      var ok = (state.mark === 'All' || c.getAttribute('data-mark') === state.mark) &&
               (state.source === 'All' || c.getAttribute('data-source') === state.source);
      c.hidden = !ok;
      if (ok) shown += 1;
    });
    if (empty) empty.hidden = shown !== 0;
    if (clearBtn) clearBtn.hidden = !(state.mark !== 'All' || state.source !== 'All' || state.sort !== 'importance');
    press('mark', state.mark);
    press('source', state.source);
    if (select) select.value = state.sort;
    writeHash();
  }
  document.querySelectorAll('[data-filter]').forEach(function (b) {
    b.addEventListener('click', function () {
      state[b.getAttribute('data-filter')] = b.getAttribute('data-value');
      apply();
    });
  });
  if (select) {
    select.addEventListener('change', function () {
      state.sort = select.value;
      apply();
    });
  }
  if (clearBtn) {
    clearBtn.addEventListener('click', function () {
      state = { mark: 'All', source: 'All', sort: 'importance' };
      apply();
    });
  }
  readHash();
  apply();
})();

/* The copy-link way on article pages: a plain anchor carrying the
   article's own address; the script adds only the clipboard act,
   and without it the anchor still stands as a working link. No
   platform script, no tracker, no embedded widget stands anywhere
   in this file. */
(function () {
  document.querySelectorAll('[data-copy-link]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      if (!(navigator.clipboard && navigator.clipboard.writeText)) return;
      e.preventDefault();
      navigator.clipboard.writeText(a.href).then(function () {
        var old = a.textContent;
        a.textContent = 'Link copied';
        setTimeout(function () { a.textContent = old; }, 2000);
      }, function () {});
    });
  });
})();
