/* Tidewar user interface. Depends on tidewar-map.js and tidewar-engine.js. */
(function () {
  'use strict';
  var T = window.Tidewar;
  var MAP = T.MAP, PROV = T.PROV, POWER = T.POWER;
  var SVGNS = 'http://www.w3.org/2000/svg';
  var app = document.getElementById('tw-app');
  if (!app || !T) return;

  var ui = { state: null, power: null, drafts: {}, selected: null, codes: '', results: null };

  // ------------------------------------------------------------------ small DOM helpers
  function el(tag, attrs, kids) {
    var n = document.createElement(tag);
    for (var k in (attrs || {})) {
      if (k === 'text') n.textContent = attrs[k];
      else if (k === 'class') n.className = attrs[k];
      else if (k.slice(0, 2) === 'on') n.addEventListener(k.slice(2), attrs[k]);
      else if (attrs[k] !== null && attrs[k] !== undefined && attrs[k] !== false) n.setAttribute(k, attrs[k]);
    }
    (kids || []).forEach(function (c) { if (c) n.appendChild(typeof c === 'string' ? document.createTextNode(c) : c); });
    return n;
  }
  function svg(tag, attrs) {
    var n = document.createElementNS(SVGNS, tag);
    for (var k in attrs) n.setAttribute(k, attrs[k]);
    return n;
  }
  function option(value, label, selected) {
    var o = el('option', { value: value, text: label });
    if (selected) o.selected = true;
    return o;
  }
  function copyText(text, btn) {
    function done() { var t = btn.textContent; btn.textContent = 'Copied'; setTimeout(function () { btn.textContent = t; }, 1400); }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(done, function () { fallback(); });
    } else fallback();
    function fallback() {
      var ta = el('textarea', { class: 'tw-hidden-copy' }); ta.value = text;
      document.body.appendChild(ta); ta.select();
      try { document.execCommand('copy'); done(); } catch (e) {}
      document.body.removeChild(ta);
    }
  }
  function store(key, val) {
    try { if (val === undefined) return JSON.parse(localStorage.getItem(key) || 'null'); localStorage.setItem(key, JSON.stringify(val)); }
    catch (e) { return null; }
  }
  function powerName(id) {
    var n = ui.state && ui.state.names[id];
    return POWER[id].name + (n ? ' (' + n + ')' : '');
  }
  function provName(id) { return PROV[id].name + ' (' + id + ')'; }
  function gameLink(state) {
    return location.origin + location.pathname + '#g=' + T.encodeState(state);
  }

  // ------------------------------------------------------------------ routing
  function load() {
    var m = /[#&]g=([A-Za-z0-9_-]+)/.exec(location.hash);
    if (!m) { ui.state = null; ui.results = null; render(); return; }
    try {
      ui.state = T.decodeState(m[1]);
    } catch (e) {
      ui.state = null; ui.results = null; render(e.message); return;
    }
    var gid = T.gameId(ui.state);
    if (ui.results && ui.results.gid !== gid) ui.results = null;   // only show results right after resolving
    ui.drafts = store('tw:' + gid) || {};
    var avail = orderPowers();
    if (avail.indexOf(ui.power) === -1) ui.power = store('tw:me') && avail.indexOf(store('tw:me')) !== -1 ? store('tw:me') : null;
    ui.selected = null;
    render();
  }
  window.addEventListener('hashchange', load);

  function orderPowers() {
    return ui.state ? T.powersToOrder(ui.state) : [];
  }
  function saveDrafts() { store('tw:' + T.gameId(ui.state), ui.drafts); }

  // ------------------------------------------------------------------ rendering
  function render(error) {
    app.textContent = '';
    if (!ui.state) { app.appendChild(newGameView(error)); return; }
    app.appendChild(statusView());
    if (ui.results) app.appendChild(resultsView(ui.results.label, ui.results.orders, true));
    var wrap = el('div', { class: 'tw-board' });
    wrap.appendChild(mapView());
    wrap.appendChild(standingsView());
    app.appendChild(wrap);
    if (!ui.state.winner) {
      app.appendChild(ordersView());
      app.appendChild(resolveView());
    }
    if (ui.state.last && !ui.results) app.appendChild(resultsView(ui.state.last.label, ui.state.last.orders, false));
    app.appendChild(el('p', { class: 'tw-small' }, [
      el('a', { href: location.pathname, text: 'Start a different game' })]));
  }

  function newGameView(error) {
    var box = el('section', { class: 'tw-card' });
    box.appendChild(el('h3', { text: 'Start a new game' }));
    if (error) box.appendChild(el('p', { class: 'tw-error', text: error }));
    box.appendChild(el('p', { text: 'Pick the powers that have a player (3 to 5). Unplayed powers keep their starting units, which hold every turn.' }));
    var rows = el('div', { class: 'tw-newgame' });
    var inputs = {};
    MAP.powers.forEach(function (p) {
      var cb = el('input', { type: 'checkbox', id: 'tw-p-' + p.id, checked: 'checked' });
      var name = el('input', { type: 'text', maxlength: '24', placeholder: 'Player name (optional)', 'aria-label': p.name + ' player name' });
      inputs[p.id] = { cb: cb, name: name };
      rows.appendChild(el('div', { class: 'tw-newgame-row' }, [
        cb, el('span', { class: 'tw-swatch', style: 'background:' + p.color }),
        el('label', { for: 'tw-p-' + p.id, text: p.name }), name]));
    });
    box.appendChild(rows);
    var msg = el('p', { class: 'tw-error' });
    box.appendChild(el('button', { type: 'button', class: 'tw-primary', text: 'Create game', onclick: function () {
      var players = [], names = {};
      MAP.powers.forEach(function (p) {
        if (inputs[p.id].cb.checked) {
          players.push(p.id);
          var n = inputs[p.id].name.value.trim();
          if (n) names[p.id] = n.slice(0, 24);
        }
      });
      if (players.length < 3) { msg.textContent = 'Choose at least three powers.'; return; }
      location.hash = 'g=' + T.encodeState(T.newGame(players, names));
    } }));
    box.appendChild(msg);
    return box;
  }

  function statusView() {
    var s = ui.state;
    var box = el('section', { class: 'tw-card tw-status' });
    var head = el('div', { class: 'tw-status-head' }, [
      el('strong', { text: s.winner ? 'Game over' : T.seasonLabel(s) }),
      el('span', { class: 'tw-small', text: 'Turn code ' + T.gameId(s) })
    ]);
    box.appendChild(head);
    if (s.winner) {
      box.appendChild(el('p', { class: 'tw-winner', text: powerName(s.winner) + ' controls ' +
        T.scCount(s, s.winner) + ' supply centers and wins!' }));
    } else if (s.season === 'W') {
      box.appendChild(el('p', { text: 'Winter: powers with more supply centers than units build; powers with fewer disband. Only those powers send codes this phase.' }));
    }
    var input = el('input', { type: 'text', readonly: 'readonly', value: gameLink(s), 'aria-label': 'Game link', class: 'tw-link' });
    box.appendChild(el('div', { class: 'tw-share' }, [
      el('span', { class: 'tw-small', text: 'Game link for this turn:' }), input,
      el('button', { type: 'button', text: 'Copy link', onclick: function (e) { copyText(input.value, e.target); } })
    ]));
    return box;
  }

  function standingsView() {
    var s = ui.state;
    var table = el('table', { class: 'tw-standings' });
    table.appendChild(el('tr', {}, [el('th', { text: 'Power' }), el('th', { text: 'Centers' }), el('th', { text: 'Units' })]
      .concat(s.season === 'W' ? [el('th', { text: 'Winter' })] : [])));
    MAP.powers.slice().sort(function (a, b) { return T.scCount(s, b.id) - T.scCount(s, a.id); }).forEach(function (p) {
      var adj = T.adjustment(s, p.id);
      var row = el('tr', { class: s.players.indexOf(p.id) === -1 ? 'tw-unplayed' : '' }, [
        el('td', {}, [el('span', { class: 'tw-swatch', style: 'background:' + p.color }), powerName(p.id) +
          (s.players.indexOf(p.id) === -1 ? ' (unplayed)' : '')]),
        el('td', { text: String(T.scCount(s, p.id)) }),
        el('td', { text: String(T.unitsOf(s, p.id).length) })
      ]);
      if (s.season === 'W') row.appendChild(el('td', { text: adj > 0 ? 'build ' + Math.min(adj, T.buildSites(s, p.id).length) : adj < 0 ? 'disband ' + (-adj) : '—' }));
      table.appendChild(row);
    });
    return el('div', { class: 'tw-side' }, [table,
      el('p', { class: 'tw-small', text: MAP.victory + ' of ' + MAP.supplyCenters + ' supply centers wins. ● marks a supply center.' })]);
  }

  // ------------------------------------------------------------------ map
  function mapView() {
    var s = ui.state;
    var root = svg('svg', { viewBox: '0 0 ' + MAP.width + ' ' + MAP.height, class: 'tw-map', role: 'img',
      'aria-label': 'Map of the Tidewar board, ' + T.seasonLabel(s) });
    var targets = legalTargets();
    MAP.provinces.forEach(function (p) {
      var owner = s.owners[p.id];
      var cls = 'tw-prov tw-' + p.type + (targets[p.id] ? ' tw-target' : '');
      var path = svg('path', { d: p.d, class: cls });
      if (owner && p.type === 'land') path.style.fill = 'color-mix(in srgb, ' + POWER[owner].color + ' 50%, var(--tw-land))';
      var title = svg('title', {}); title.textContent = p.name + (p.sc ? ' (supply center' + (owner ? ', ' + POWER[owner].name : '') + ')' : '');
      path.appendChild(title);
      path.addEventListener('click', function () { clickProvince(p.id); });
      root.appendChild(path);
    });
    MAP.provinces.forEach(function (p) {
      if (p.sc) root.appendChild(svg('circle', { cx: p.x, cy: p.y + 15, r: 4.5, class: 'tw-sc' + (p.home ? ' tw-home' : '') }));
      var t = svg('text', { x: p.x, y: p.y + (p.sc ? 0 : 4), class: 'tw-label' + (p.type === 'sea' ? ' tw-label-sea' : '') });
      t.textContent = p.id;
      root.appendChild(t);
    });
    // draft order arrows for the selected power
    var draft = currentDraft();
    var defs = svg('defs', {});
    var marker = svg('marker', { id: 'tw-arrow', viewBox: '0 0 10 10', refX: 8, refY: 5, markerWidth: 6, markerHeight: 6, orient: 'auto-start-reverse' });
    marker.appendChild(svg('path', { d: 'M0,0L10,5L0,10z', class: 'tw-arrowhead' }));
    defs.appendChild(marker); root.appendChild(defs);
    if (s.season !== 'W') {
      Object.keys(draft).forEach(function (u) {
        var o = T.parseOrder(draft[u]);
        if (!o || T.checkOrder(s, ui.power, o)) return;
        var a = PROV[o.u];
        if (o.t === 'M') root.appendChild(arrow(a, PROV[o.to], 'tw-order-move'));
        if (o.t === 'S') root.appendChild(arrow(a, PROV[o.supTo], 'tw-order-support'));
      });
    }
    s.units.forEach(function (u) {
      var p = PROV[u[2]];
      var g = svg('g', { class: 'tw-unit' + (ui.selected === u[2] ? ' tw-selected' : '') + (u[0] === ui.power ? ' tw-mine' : ''),
        transform: 'translate(' + (p.x + 27) + ',' + (p.y - 5) + ')' });
      var shape = u[1] === 'A' ? svg('circle', { r: 11 }) : svg('rect', { x: -11, y: -9, width: 22, height: 18, rx: 4 });
      shape.style.fill = POWER[u[0]].color;
      g.appendChild(shape);
      var t = svg('text', { y: 4.5 }); t.textContent = u[1];
      g.appendChild(t);
      var title = svg('title', {}); title.textContent = POWER[u[0]].name + (u[1] === 'A' ? ' army' : ' fleet') + ' in ' + p.name;
      g.appendChild(title);
      g.addEventListener('click', function (e) { e.stopPropagation(); clickProvince(u[2]); });
      root.appendChild(g);
    });
    return el('div', { class: 'tw-map-wrap' }, [root,
      el('p', { class: 'tw-small', text: ui.power && ui.state.season !== 'W'
        ? 'Click one of your units, then a highlighted province to order a move. Use the order list for supports.'
        : 'Circles are armies, squares are fleets. Hover a province for its name.' })]);
  }
  function arrow(a, b, cls) {
    var dx = b.x - a.x, dy = b.y - a.y, len = Math.sqrt(dx * dx + dy * dy) || 1;
    var x1 = a.x + 27 + dx / len * 12, y1 = a.y - 5 + dy / len * 12;
    var x2 = b.x + 27 - dx / len * 14, y2 = b.y - 5 - dy / len * 14;
    return svg('line', { x1: x1, y1: y1, x2: x2, y2: y2, class: cls, 'marker-end': 'url(#tw-arrow)' });
  }
  function legalTargets() {
    var out = {};
    if (!ui.selected || ui.state.season === 'W') return out;
    var u = T.unitAt(ui.state, ui.selected);
    if (!u) return out;
    (u[1] === 'A' ? PROV[u[2]].army : PROV[u[2]].fleet).forEach(function (p) { out[p] = true; });
    return out;
  }
  function clickProvince(id) {
    if (!ui.power || ui.state.season === 'W') return;
    var u = T.unitAt(ui.state, id);
    if (u && u[0] === ui.power && ui.selected !== id) { ui.selected = id; render(); return; }
    if (ui.selected && legalTargets()[id]) {
      setDraft(ui.selected, ui.selected + '-' + id);
      ui.selected = null; render(); return;
    }
    if (ui.selected === id) { setDraft(id, id + ' H'); ui.selected = null; render(); return; }
    ui.selected = null; render();
  }

  // ------------------------------------------------------------------ orders
  function currentDraft() {
    if (!ui.power) return {};
    ui.drafts[ui.power] = ui.drafts[ui.power] || {};
    return ui.drafts[ui.power];
  }
  function setDraft(unit, text) {
    currentDraft()[unit] = text; saveDrafts();
  }

  function ordersView() {
    var s = ui.state;
    var box = el('section', { class: 'tw-card' });
    box.appendChild(el('h3', { text: '1. Enter your orders' }));
    var powers = orderPowers();
    if (!powers.length) {
      box.appendChild(el('p', { text: 'No player has anything to order this phase. Resolve it below to continue.' }));
      return box;
    }
    var sel = el('select', { 'aria-label': 'Your power', onchange: function (e) {
      ui.power = e.target.value || null; ui.selected = null; store('tw:me', ui.power); render();
    } }, [option('', 'Choose your power…', !ui.power)].concat(powers.map(function (p) { return option(p, powerName(p), p === ui.power); })));
    box.appendChild(el('p', {}, ['Playing as ', sel]));
    if (!ui.power) return box;
    box.appendChild(s.season === 'W' ? winterForm() : movementForm());

    var codeOut = el('div', { class: 'tw-code-out' });
    box.appendChild(el('button', { type: 'button', class: 'tw-primary', text: 'Create my order code', onclick: function () {
      var orders = finalOrders();
      var code = T.encodeOrders(s, ui.power, orders);
      codeOut.textContent = '';
      var input = el('input', { type: 'text', readonly: 'readonly', value: code, class: 'tw-link', 'aria-label': 'Your order code' });
      codeOut.appendChild(el('p', { text: 'Send this code to the group (for example in your group chat). It hides your orders from casual reading, so post it and don\'t describe your moves.' }));
      codeOut.appendChild(el('div', { class: 'tw-share' }, [input,
        el('button', { type: 'button', text: 'Copy code', onclick: function (e) { copyText(code, e.target); } })]));
      codeOut.appendChild(el('p', { class: 'tw-small', text: orders.length ? 'Your orders: ' + orders.map(T.orderText).join(', ') : 'No orders: all your units hold.' }));
    } }));
    box.appendChild(codeOut);
    return box;
  }

  function finalOrders() {
    var s = ui.state, draft = currentDraft();
    return Object.keys(draft).map(function (k) { return T.parseOrder(draft[k]); })
      .filter(function (o) { return o && !T.checkOrder(s, ui.power, o); });
  }

  function movementForm() {
    var s = ui.state, draft = currentDraft();
    var list = el('div', { class: 'tw-orders' });
    T.unitsOf(s, ui.power).forEach(function (u) {
      var here = u[2];
      var o = T.parseOrder(draft[here]) || { t: 'H', u: here };
      if (T.checkOrder(s, ui.power, o)) o = { t: 'H', u: here };
      var moves = (u[1] === 'A' ? PROV[here].army : PROV[here].fleet);
      var row = el('div', { class: 'tw-order-row' + (ui.selected === here ? ' tw-selected-row' : ''), id: 'tw-row-' + here });
      row.appendChild(el('span', { class: 'tw-unit-name', text: (u[1] === 'A' ? 'Army ' : 'Fleet ') + provName(here) }));
      var type = el('select', { 'aria-label': 'Order type for ' + here, onchange: function (e) {
        var t = e.target.value;
        setDraft(here, t === 'H' ? here + ' H' : t === 'M' ? here + '-' + moves[0] : here + ' S ' + (supportable(here)[0] || here));
        render();
      } }, [option('H', 'Hold', o.t === 'H'), option('M', 'Move to', o.t === 'M'), option('S', 'Support', o.t === 'S')]);
      row.appendChild(type);
      if (o.t === 'M') {
        row.appendChild(el('select', { 'aria-label': 'Destination for ' + here, onchange: function (e) { setDraft(here, here + '-' + e.target.value); render(); } },
          moves.map(function (m) { return option(m, provName(m), m === o.to); })));
      }
      if (o.t === 'S') {
        var sups = supportable(here);
        if (!sups.length) row.appendChild(el('span', { class: 'tw-small', text: 'No unit in range to support' }));
        else {
          var supUnit = sups.indexOf(o.sup) !== -1 ? o.sup : sups[0];
          row.appendChild(el('select', { 'aria-label': 'Unit to support', onchange: function (e) { setDraft(here, here + ' S ' + e.target.value); render(); } },
            sups.map(function (p) {
              var v = T.unitAt(s, p);
              return option(p, POWER[v[0]].name + ' ' + (v[1] === 'A' ? 'army' : 'fleet') + ' in ' + provName(p), p === supUnit);
            })));
          var aims = supportAims(here, supUnit);
          row.appendChild(el('select', { 'aria-label': 'What to support', onchange: function (e) {
            setDraft(here, here + ' S ' + supUnit + (e.target.value === supUnit ? '' : '-' + e.target.value)); render();
          } }, aims.map(function (a) { return option(a, a === supUnit ? 'to hold' : 'moving to ' + provName(a), a === (o.supTo || supUnit)); })));
        }
      }
      row.appendChild(el('span', { class: 'tw-small tw-desc', text: T.describe(s, o) }));
      list.appendChild(row);
    });
    return list;
  }
  function supportable(here) {
    // Units this unit could support: to hold (it can reach their province) or to move (it can reach their destination).
    var s = ui.state, u = T.unitAt(s, here);
    var reach = (u[1] === 'A' ? PROV[here].army : PROV[here].fleet);
    return s.units.filter(function (v) { return v[2] !== here; }).map(function (v) { return v[2]; })
      .filter(function (p) { return supportAims(here, p).length > 0; })
      .sort(function (a, b) { return (T.unitAt(s, a)[0] === ui.power ? 0 : 1) - (T.unitAt(s, b)[0] === ui.power ? 0 : 1) || (a < b ? -1 : 1); })
      .filter(function () { return reach.length; });
  }
  function supportAims(here, sup) {
    var s = ui.state, u = T.unitAt(s, here), v = T.unitAt(s, sup);
    if (!v) return [];
    var reach = (u[1] === 'A' ? PROV[here].army : PROV[here].fleet);
    var aims = [];
    if (reach.indexOf(sup) !== -1) aims.push(sup);
    (v[1] === 'A' ? PROV[sup].army : PROV[sup].fleet).forEach(function (d) {
      if (d !== here && reach.indexOf(d) !== -1) aims.push(d);
    });
    return aims;
  }

  function winterForm() {
    var s = ui.state, draft = currentDraft();
    var adj = T.adjustment(s, ui.power);
    var box = el('div', { class: 'tw-orders' });
    if (adj > 0) {
      var sites = T.buildSites(s, ui.power);
      var n = Math.min(adj, sites.length);
      box.appendChild(el('p', { text: 'You may build ' + n + ' unit' + (n === 1 ? '' : 's') + ' in your open home supply centers.' }));
      sites.forEach(function (p) {
        var cur = T.parseOrder(draft[p]);
        var choice = cur && cur.t === 'B' ? cur.type : '';
        var opts = [option('', 'No build', !choice), option('A', 'Build army', choice === 'A')];
        if (T.canOccupy('F', p)) opts.push(option('F', 'Build fleet', choice === 'F'));
        box.appendChild(el('div', { class: 'tw-order-row' }, [el('span', { class: 'tw-unit-name', text: provName(p) }),
          el('select', { 'aria-label': 'Build in ' + p, onchange: function (e) {
            if (e.target.value) {
              var chosen = Object.keys(draft).filter(function (k) { return draft[k] && k !== p; }).length;
              if (chosen >= n) { e.target.value = ''; alert('You only have ' + n + ' build' + (n === 1 ? '' : 's') + '.'); return; }
              setDraft(p, 'B ' + p + ' ' + e.target.value);
            } else { delete draft[p]; saveDrafts(); }
            render();
          } }, opts)]));
      });
    } else if (adj < 0) {
      box.appendChild(el('p', { text: 'You must disband ' + (-adj) + ' unit' + (adj === -1 ? '' : 's') + '. Unchosen disbands are picked automatically (units farthest from your centers go first).' }));
      T.unitsOf(s, ui.power).forEach(function (u) {
        var cb = el('input', { type: 'checkbox', id: 'tw-d-' + u[2], checked: draft[u[2]] ? 'checked' : null, onchange: function (e) {
          if (e.target.checked) setDraft(u[2], 'D ' + u[2]); else { delete draft[u[2]]; saveDrafts(); }
        } });
        box.appendChild(el('div', { class: 'tw-order-row' }, [cb,
          el('label', { for: 'tw-d-' + u[2], text: 'Disband ' + (u[1] === 'A' ? 'army' : 'fleet') + ' in ' + provName(u[2]) })]));
      });
    }
    return box;
  }

  // ------------------------------------------------------------------ resolving
  function resolveView() {
    var s = ui.state;
    var need = orderPowers();
    var box = el('section', { class: 'tw-card' });
    box.appendChild(el('h3', { text: '2. Resolve the turn' }));
    box.appendChild(el('p', { text: 'When everyone has posted a code, one person pastes them all here (any order, any surrounding text) and resolves the turn. Everyone gets the same result.' }));
    var ta = el('textarea', { rows: '4', placeholder: 'Paste all order codes here…', 'aria-label': 'Order codes' });
    ta.value = ui.codes;
    var status = el('ul', { class: 'tw-code-status' });
    var btn = el('button', { type: 'button', class: 'tw-primary', text: 'Resolve turn' });
    var errors = el('p', { class: 'tw-error' });
    function parse() {
      ui.codes = ta.value;
      var got = {}, errs = [];
      T.findCodes(ta.value).forEach(function (c) {
        try { var d = T.decodeOrders(s, c); got[d.power] = d.orders; } catch (e) { errs.push(e.message); }
      });
      status.textContent = '';
      need.forEach(function (p) {
        status.appendChild(el('li', { class: got[p] ? 'tw-ok' : 'tw-wait' }, [
          el('span', { class: 'tw-swatch', style: 'background:' + POWER[p].color }),
          powerName(p) + (got[p] ? ': code received' : ': waiting')]));
      });
      errors.textContent = errs.join(' · ');
      var missing = need.filter(function (p) { return !got[p]; });
      btn.textContent = missing.length ? 'Resolve anyway (' + missing.length + ' missing: their units hold)' : 'Resolve turn';
      btn.className = missing.length ? 'tw-secondary' : 'tw-primary';
      return got;
    }
    ta.addEventListener('input', parse);
    btn.addEventListener('click', function () {
      var got = parse();
      var missing = need.filter(function (p) { return !got[p]; });
      if (missing.length && !confirm('Resolve without orders from ' + missing.map(function (p) { return POWER[p].name; }).join(', ') + '? Their units will hold (or builds are skipped).')) return;
      var label = T.seasonLabel(s);
      var out = T.resolveTurn(s, got);
      ui.codes = '';
      ui.results = { label: label, orders: out.state.last ? out.state.last.orders : [], gid: T.gameId(out.state) };
      location.hash = 'g=' + T.encodeState(out.state);
    });
    box.appendChild(ta);
    box.appendChild(status);
    box.appendChild(errors);
    box.appendChild(btn);
    setTimeout(parse, 0);
    return box;
  }

  function resultsView(label, orders, fresh) {
    var box = el('section', { class: 'tw-card' + (fresh ? ' tw-fresh' : '') });
    box.appendChild(el('h3', { text: 'Results: ' + label }));
    if (fresh) box.appendChild(el('p', { class: 'tw-ok-text', text: 'Turn resolved. Copy the new game link above and send it to everyone.' }));
    if (!orders.length) { box.appendChild(el('p', { text: 'Nothing happened this phase.' })); return box; }
    var groups = {};
    orders.forEach(function (o) { (groups[o[0]] = groups[o[0]] || []).push(o); });
    var grid = el('div', { class: 'tw-results' });
    MAP.powers.forEach(function (p) {
      if (!groups[p.id]) return;
      var ul = el('ul', {});
      groups[p.id].forEach(function (o) {
        var parsed = T.parseOrder(o[1]);
        var txt = parsed ? T.orderText(parsed) : o[1];
        ul.appendChild(el('li', { class: o[2] ? 'tw-ok' : 'tw-fail' }, [
          el('code', { text: txt }), o[2] ? '' : ' (failed)', o[3] ? ' (dislodged, destroyed)' : '']));
      });
      grid.appendChild(el('div', {}, [el('h4', {}, [el('span', { class: 'tw-swatch', style: 'background:' + p.color }), p.name]), ul]));
    });
    box.appendChild(grid);
    return box;
  }

  load();
})();
