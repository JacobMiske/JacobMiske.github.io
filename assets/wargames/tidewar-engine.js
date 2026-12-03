/*
 * Tidewar rules engine: game state, order parsing, adjudication, order codes.
 *
 * Rules are a simplified simultaneous-orders wargame:
 *  - Units: Armies (A) move between land provinces; Fleets (F) move through seas and along coasts.
 *  - Orders: Hold, Move, Support (to hold or to move). No convoys.
 *  - Strength = 1 + valid, uncut supports. Ties bounce. Support is cut by any attack on the
 *    supporting unit from another power, except an attack coming from the province the support
 *    is aimed at, which only cuts by dislodging. You cannot dislodge your own units.
 *  - Dislodged units are destroyed (no retreat phase).
 *  - After each Fall turn, units standing on supply centers capture them. In Winter each power
 *    builds or disbands to match its supply-center count; builds go in unoccupied, owned home centers.
 *  - A power holding a majority of supply centers after Fall wins.
 *
 * Works in the browser (window.Tidewar) and in Node (module.exports) for testing.
 */
(function (root, factory) {
  var api = factory(typeof require === 'function' && typeof module !== 'undefined'
    ? require('./tidewar-map.js') : root.TIDEWAR_MAP);
  api.create = factory;   // build an engine for another map (used by the tests)
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.Tidewar = api;
})(typeof self !== 'undefined' ? self : this, function (MAP) {
  'use strict';

  var PROV = {};
  MAP.provinces.forEach(function (p) { PROV[p.id] = p; });
  var POWER = {};
  MAP.powers.forEach(function (p) { POWER[p.id] = p; });
  var SEASON_NAME = { S: 'Spring', F: 'Fall', W: 'Winter' };
  var START_YEAR = 1;

  // ------------------------------------------------------------------ geometry helpers
  function canMove(type, from, to) {
    var p = PROV[from];
    if (!p || !PROV[to]) return false;
    return (type === 'A' ? p.army : p.fleet).indexOf(to) !== -1;
  }
  function canOccupy(type, prov) {
    var p = PROV[prov];
    if (!p) return false;
    return type === 'A' ? p.type === 'land' : (p.type === 'sea' || p.coastal);
  }

  // ------------------------------------------------------------------ state
  function newGame(players, names) {
    var played = MAP.powers.map(function (p) { return p.id; })
      .filter(function (id) { return players.indexOf(id) !== -1; });
    var owners = {};
    MAP.provinces.forEach(function (p) { if (p.sc && p.home) owners[p.id] = p.home; });
    return {
      v: 1,
      year: START_YEAR,
      season: 'S',
      players: played,
      names: names || {},
      units: MAP.units.map(function (u) { return [u.power, u.type, u.prov]; }),
      owners: owners,
      last: null,
      winner: null
    };
  }

  function unitAt(state, prov) {
    for (var i = 0; i < state.units.length; i++) if (state.units[i][2] === prov) return state.units[i];
    return null;
  }
  function unitsOf(state, power) {
    return state.units.filter(function (u) { return u[0] === power; });
  }
  function scCount(state, power) {
    var n = 0;
    for (var k in state.owners) if (state.owners[k] === power) n++;
    return n;
  }
  function seasonLabel(state) {
    return SEASON_NAME[state.season] + ' of Year ' + state.year;
  }

  /** Canonical key for the turn; order codes must match it. */
  function gameId(state) {
    var core = JSON.stringify([state.year, state.season, state.players, state.units.slice().sort(),
      Object.keys(state.owners).sort().map(function (k) { return k + state.owners[k]; })]);
    var h = 0x811c9dc5;
    for (var i = 0; i < core.length; i++) {
      h ^= core.charCodeAt(i);
      h = Math.imul(h, 0x01000193) >>> 0;
    }
    return ('0000000' + h.toString(16)).slice(-8);
  }

  /** Builds/disbands needed in Winter: positive = builds, negative = disbands. */
  function adjustment(state, power) {
    return scCount(state, power) - unitsOf(state, power).length;
  }
  function buildSites(state, power) {
    return MAP.provinces.filter(function (p) {
      return p.home === power && state.owners[p.id] === power && !unitAt(state, p.id);
    }).map(function (p) { return p.id; });
  }

  // ------------------------------------------------------------------ order text
  // Movement orders:  "WOU H"  "WOU-ZUG"  "WOU S ZUG"  "WOU S ZUG-LEI"
  // Winter orders:    "B WOU A"  "B WOU F"  "D ZUG"
  function parseOrder(text) {
    var t = String(text || '').trim().toUpperCase().replace(/\s+/g, ' ');
    var m;
    if ((m = /^([A-Z]{3}) H$/.exec(t))) return { t: 'H', u: m[1] };
    if ((m = /^([A-Z]{3}) ?- ?([A-Z]{3})$/.exec(t))) return { t: 'M', u: m[1], to: m[2] };
    if ((m = /^([A-Z]{3}) S ([A-Z]{3})$/.exec(t))) return { t: 'S', u: m[1], sup: m[2], supTo: m[2] };
    if ((m = /^([A-Z]{3}) S ([A-Z]{3}) ?- ?([A-Z]{3})$/.exec(t))) return { t: 'S', u: m[1], sup: m[2], supTo: m[3] };
    if ((m = /^B ([A-Z]{3}) ([AF])$/.exec(t))) return { t: 'B', u: m[1], type: m[2] };
    if ((m = /^D ([A-Z]{3})$/.exec(t))) return { t: 'D', u: m[1] };
    return null;
  }
  function orderText(o) {
    switch (o.t) {
      case 'H': return o.u + ' H';
      case 'M': return o.u + '-' + o.to;
      case 'S': return o.u + ' S ' + o.sup + (o.supTo !== o.sup ? '-' + o.supTo : '');
      case 'B': return 'B ' + o.u + ' ' + o.type;
      case 'D': return 'D ' + o.u;
    }
    return '';
  }
  function describe(state, o) {
    var u = unitAt(state, o.u);
    var who = u ? (u[1] === 'A' ? 'Army ' : 'Fleet ') : '';
    var name = function (id) { return PROV[id] ? PROV[id].name : id; };
    switch (o.t) {
      case 'H': return who + name(o.u) + ' holds';
      case 'M': return who + name(o.u) + ' → ' + name(o.to);
      case 'S':
        var s = unitAt(state, o.sup);
        var sw = s ? (s[1] === 'A' ? 'army in ' : 'fleet in ') : '';
        return who + name(o.u) + ' supports ' + sw + name(o.sup) +
          (o.supTo !== o.sup ? ' → ' + name(o.supTo) : ' to hold');
      case 'B': return 'Build ' + (o.type === 'A' ? 'army' : 'fleet') + ' in ' + name(o.u);
      case 'D': return 'Disband unit in ' + name(o.u);
    }
    return '';
  }

  /** Returns an error string, or null if the order is legal for this power in this state. */
  function checkOrder(state, power, o) {
    if (!o) return 'Unreadable order';
    if (state.season === 'W') {
      var adj = adjustment(state, power);
      if (o.t === 'B') {
        if (adj <= 0) return 'No builds available';
        if (buildSites(state, power).indexOf(o.u) === -1) return 'Not an open home supply center you own';
        if (!canOccupy(o.type, o.u)) return (o.type === 'F' ? 'Fleets need a coastal province' : 'Armies need land');
        return null;
      }
      if (o.t === 'D') {
        var du = unitAt(state, o.u);
        if (adj >= 0) return 'No disbands required';
        if (!du || du[0] !== power) return 'You have no unit there';
        return null;
      }
      return 'Only build and disband orders in Winter';
    }
    var u = unitAt(state, o.u);
    if (!u) return 'No unit in ' + o.u;
    if (u[0] !== power) return 'That unit belongs to ' + POWER[u[0]].name;
    if (o.t === 'H') return null;
    if (o.t === 'M') return canMove(u[1], o.u, o.to) ? null : (u[1] === 'A' ? 'Army' : 'Fleet') + ' cannot reach ' + o.to;
    if (o.t === 'S') {
      var s = unitAt(state, o.sup);
      if (!s) return 'No unit to support in ' + o.sup;
      if (o.sup === o.u) return 'A unit cannot support itself';
      if (o.supTo === o.sup) {
        return canMove(u[1], o.u, o.sup) ? null : 'Supporter must be able to move to ' + o.sup;
      }
      if (o.supTo === o.u) return 'Cannot support a move into your own province';
      if (!canMove(s[1], o.sup, o.supTo)) return 'Supported unit cannot reach ' + o.supTo;
      if (!canMove(u[1], o.u, o.supTo)) return 'Supporter must be able to move to ' + o.supTo;
      return null;
    }
    return 'Unknown order';
  }

  // ------------------------------------------------------------------ adjudication
  var UNRESOLVED = 0, GUESSING = 1, RESOLVED = 2;

  /**
   * Resolve one movement turn.
   * orders: { POWER: [orderObject, ...] } (illegal or missing orders become holds)
   * Returns { orders: [...], success: {prov: bool}, dislodged: [prov...] }
   */
  function resolveMovement(state, ordersByPower) {
    var byUnit = {};
    state.units.forEach(function (u) { byUnit[u[2]] = { t: 'H', u: u[2], power: u[0], type: u[1] }; });
    Object.keys(ordersByPower || {}).forEach(function (pw) {
      (ordersByPower[pw] || []).forEach(function (o) {
        if (o && byUnit[o.u] && byUnit[o.u].power === pw && !checkOrder(state, pw, o)) {
          var c = { t: o.t, u: o.u, power: pw, type: byUnit[o.u].type };
          if (o.t === 'M') c.to = o.to;
          if (o.t === 'S') { c.sup = o.sup; c.supTo = o.supTo; }
          byUnit[o.u] = c;
        }
      });
    });
    var orders = Object.keys(byUnit).sort().map(function (k) { return byUnit[k]; });
    var idx = {};
    orders.forEach(function (o, i) { idx[o.u] = i; });

    // Supports that do not match what the supported unit actually does are void.
    orders.forEach(function (o) {
      if (o.t !== 'S') return;
      var target = orders[idx[o.sup]];
      var holdSup = o.supTo === o.sup;
      if (holdSup ? target.t === 'M' : !(target.t === 'M' && target.to === o.supTo)) o.void = true;
    });

    var state_ = orders.map(function () { return UNRESOLVED; });
    var result = orders.map(function () { return false; });
    var deps = [];

    function movesTo(prov) {
      return orders.filter(function (o) { return o.t === 'M' && o.to === prov; });
    }
    function supportsFor(m) {
      return orders.filter(function (o) {
        return o.t === 'S' && !o.void && o.sup === m.u && o.supTo === m.to && resolve(idx[o.u]);
      });
    }
    function holdSupports(prov) {
      return orders.filter(function (o) {
        return o.t === 'S' && !o.void && o.sup === prov && o.supTo === prov && resolve(idx[o.u]);
      });
    }
    function opposing(m) {
      var occ = orders[idx[m.to]];
      return occ && occ.t === 'M' && occ.to === m.u ? occ : null;
    }
    function attackStrength(m) {
      var occ = idx[m.to] !== undefined ? orders[idx[m.to]] : null;
      var sups = supportsFor(m);
      if (!occ) return 1 + sups.length;
      if (occ.t === 'M' && !opposing(m) && resolve(idx[occ.u])) return 1 + sups.length;
      if (occ.power === m.power) return 0;
      return 1 + sups.filter(function (s) { return s.power !== occ.power; }).length;
    }
    function holdStrength(prov) {
      if (idx[prov] === undefined) return 0;
      var o = orders[idx[prov]];
      if (o.t === 'M') return resolve(idx[prov]) ? 0 : 1;
      return 1 + holdSupports(prov).length;
    }
    function defendStrength(m) { return 1 + supportsFor(m).length; }
    function preventStrength(m) {
      var opp = opposing(m);
      if (opp && resolve(idx[opp.u])) return 0;
      return 1 + supportsFor(m).length;
    }

    function adjudicate(i) {
      var o = orders[i];
      if (o.t === 'M') {
        var att = attackStrength(o);
        var opp = opposing(o);
        if (opp ? att <= defendStrength(opp) : att <= holdStrength(o.to)) return false;
        var rivals = movesTo(o.to);
        for (var r = 0; r < rivals.length; r++) {
          if (rivals[r] !== o && att <= preventStrength(rivals[r])) return false;
        }
        return true;
      }
      if (o.t === 'S') {
        // true = support is given (not cut)
        var attackers = movesTo(o.u);
        for (var a = 0; a < attackers.length; a++) {
          var m = attackers[a];
          if (m.power === o.power) continue;
          if (o.supTo === o.sup || m.u !== o.supTo) return false;   // cut by attack from elsewhere
          if (resolve(idx[m.u])) return false;                       // cut by being dislodged
        }
        return true;
      }
      return true;
    }

    function backupRule(from) {
      // Without convoys the only cycle with two consistent outcomes is circular movement:
      // every move in the cycle succeeds.
      var cyc = deps.splice(from);
      cyc.forEach(function (n) {
        if (orders[n].t === 'M') { result[n] = true; state_[n] = RESOLVED; }
        else state_[n] = UNRESOLVED;
      });
    }

    function resolve(n) {
      if (state_[n] === RESOLVED) return result[n];
      if (state_[n] === GUESSING) {
        if (deps.indexOf(n) === -1) deps.push(n);
        return result[n];
      }
      var old = deps.length;
      result[n] = false; state_[n] = GUESSING;
      var first = adjudicate(n);
      if (deps.length === old) {
        if (state_[n] !== RESOLVED) { result[n] = first; state_[n] = RESOLVED; }
        return first;
      }
      if (deps[old] !== n) {
        deps.push(n); result[n] = first; return first;
      }
      while (deps.length > old) state_[deps.pop()] = UNRESOLVED;
      result[n] = true; state_[n] = GUESSING;
      var second = adjudicate(n);
      if (first === second) {
        while (deps.length > old) state_[deps.pop()] = UNRESOLVED;
        result[n] = first; state_[n] = RESOLVED;
        return first;
      }
      backupRule(old);
      return resolve(n);
    }

    var success = {};
    orders.forEach(function (o, i) { if (o.t === 'M' || o.t === 'S') success[o.u] = resolve(i); });
    var dislodged = [];
    orders.forEach(function (o) {
      var stays = !(o.t === 'M' && success[o.u]);
      if (stays && movesTo(o.u).some(function (m) { return success[m.u]; })) dislodged.push(o.u);
    });
    return { orders: orders, success: success, dislodged: dislodged };
  }

  function applyMovement(state, res) {
    var next = clone(state);
    var units = [];
    res.orders.forEach(function (o) {
      if (res.dislodged.indexOf(o.u) !== -1) return;
      var to = (o.t === 'M' && res.success[o.u]) ? o.to : o.u;
      units.push([o.power, o.type, to]);
    });
    next.units = units;
    next.last = {
      label: seasonLabel(state),
      orders: res.orders.map(function (o) {
        var ok = o.t === 'M' || o.t === 'S' ? (o.void ? 0 : (res.success[o.u] ? 1 : 0)) : 1;
        return [o.power, orderText(o), ok, res.dislodged.indexOf(o.u) !== -1 ? 1 : 0];
      })
    };
    if (state.season === 'S') {
      next.season = 'F';
    } else {
      units.forEach(function (u) { if (PROV[u[2]].sc) next.owners[u[2]] = u[0]; });
      var leader = MAP.powers.map(function (p) { return [p.id, scCount(next, p.id)]; })
        .sort(function (a, b) { return b[1] - a[1]; })[0];
      if (leader[1] >= MAP.victory) next.winner = leader[0];
      var needWinter = MAP.powers.some(function (p) { return adjustment(next, p.id) !== 0; });
      if (needWinter) next.season = 'W';
      else { next.season = 'S'; next.year += 1; }
    }
    return next;
  }

  function distanceToOwned(state, power, prov) {
    // Breadth-first search over any adjacency to the nearest owned supply center.
    var seen = {}; seen[prov] = true;
    var frontier = [prov], d = 0;
    while (frontier.length) {
      if (frontier.some(function (p) { return state.owners[p] === power; })) return d;
      var nxt = [];
      frontier.forEach(function (p) {
        PROV[p].army.concat(PROV[p].fleet).forEach(function (q) {
          if (!seen[q]) { seen[q] = true; nxt.push(q); }
        });
      });
      frontier = nxt; d++;
    }
    return 99;
  }

  function resolveWinter(state, ordersByPower) {
    var next = clone(state);
    var log = [];
    MAP.powers.forEach(function (p) {
      var adj = adjustment(state, p.id);
      if (adj === 0) return;
      var given = (ordersByPower[p.id] || []).filter(function (o) { return !checkOrder(state, p.id, o); });
      if (adj > 0) {
        var used = {};
        given.filter(function (o) { return o.t === 'B'; }).forEach(function (o) {
          if (adj > 0 && !used[o.u]) {
            used[o.u] = true; adj--;
            next.units.push([p.id, o.type, o.u]);
            log.push([p.id, orderText(o), 1, 0]);
          }
        });
        if (adj > 0) log.push([p.id, adj + ' build' + (adj > 1 ? 's' : '') + ' waived', 1, 0]);
      } else {
        var need = -adj, gone = {};
        given.filter(function (o) { return o.t === 'D'; }).forEach(function (o) {
          if (need > 0 && !gone[o.u]) { gone[o.u] = true; need--; log.push([p.id, orderText(o), 1, 0]); }
        });
        if (need > 0) {
          // Civil disorder: disband the units farthest from home, then alphabetically.
          unitsOf(state, p.id).filter(function (u) { return !gone[u[2]]; })
            .sort(function (a, b) {
              return distanceToOwned(state, p.id, b[2]) - distanceToOwned(state, p.id, a[2]) || (a[2] < b[2] ? -1 : 1);
            }).slice(0, need).forEach(function (u) {
              gone[u[2]] = true; log.push([p.id, 'D ' + u[2] + ' (automatic)', 1, 0]);
            });
        }
        next.units = next.units.filter(function (u) { return !(u[0] === p.id && gone[u[2]]); });
      }
    });
    next.last = { label: seasonLabel(state), orders: log };
    next.season = 'S';
    next.year += 1;
    return next;
  }

  /** Resolve the current phase. ordersByPower: { POWER: [order objects] } */
  function resolveTurn(state, ordersByPower) {
    if (state.winner) throw new Error('The game is over');
    if (state.season === 'W') return { state: resolveWinter(state, ordersByPower), movement: null };
    var res = resolveMovement(state, ordersByPower);
    return { state: applyMovement(state, res), movement: res };
  }

  /** Powers that must submit orders this phase (played powers with something to order). */
  function powersToOrder(state) {
    return state.players.filter(function (p) {
      if (state.season === 'W') return adjustment(state, p) !== 0 &&
        (adjustment(state, p) < 0 || buildSites(state, p).length > 0);
      return unitsOf(state, p).length > 0;
    });
  }

  // ------------------------------------------------------------------ encoding
  function clone(x) { return JSON.parse(JSON.stringify(x)); }
  function utf8(str) { return typeof TextEncoder !== 'undefined' ? new TextEncoder().encode(str) : Buffer.from(str, 'utf8'); }
  function fromUtf8(bytes) { return typeof TextDecoder !== 'undefined' ? new TextDecoder().decode(bytes) : Buffer.from(bytes).toString('utf8'); }
  function b64url(bytes) {
    var bin = '';
    for (var i = 0; i < bytes.length; i++) bin += String.fromCharCode(bytes[i]);
    var s = typeof btoa !== 'undefined' ? btoa(bin) : Buffer.from(bin, 'binary').toString('base64');
    return s.replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
  }
  function unb64url(s) {
    s = s.replace(/-/g, '+').replace(/_/g, '/');
    while (s.length % 4) s += '=';
    var bin = typeof atob !== 'undefined' ? atob(s) : Buffer.from(s, 'base64').toString('binary');
    var out = new Uint8Array(bin.length);
    for (var i = 0; i < bin.length; i++) out[i] = bin.charCodeAt(i);
    return out;
  }
  function keystream(seed, n) {
    // Simple xorshift keystream. This only hides orders from casual reading; it is not encryption.
    var x = 2166136261;
    for (var i = 0; i < seed.length; i++) { x ^= seed.charCodeAt(i); x = Math.imul(x, 16777619) >>> 0; }
    var out = new Uint8Array(n);
    for (var j = 0; j < n; j++) {
      x ^= x << 13; x >>>= 0; x ^= x >>> 17; x ^= x << 5; x >>>= 0;
      out[j] = x & 255;
    }
    return out;
  }

  function encodeState(state) { return b64url(utf8(JSON.stringify(state))); }
  function decodeState(s) {
    var st;
    try { st = JSON.parse(fromUtf8(unb64url(s))); } catch (e) { throw new Error('This game link is damaged'); }
    var bad = new Error('This is not a valid Tidewar game link');
    if (!st || st.v !== 1 || !Array.isArray(st.units) || !Array.isArray(st.players)) throw bad;
    if (['S', 'F', 'W'].indexOf(st.season) === -1 || !(st.year >= 1 && st.year < 1000 && st.year % 1 === 0)) throw bad;
    var seen = {};
    st.units.forEach(function (u) {
      if (!Array.isArray(u) || !POWER[u[0]] || (u[1] !== 'A' && u[1] !== 'F') || !PROV[u[2]] || seen[u[2]]) throw bad;
      seen[u[2]] = true;
    });
    st.players.forEach(function (p) { if (!POWER[p]) throw bad; });
    var owners = st.owners || {};
    Object.keys(owners).forEach(function (k) { if (!PROV[k] || !PROV[k].sc || !POWER[owners[k]]) throw bad; });
    var names = {};
    Object.keys(st.names || {}).forEach(function (k) {
      if (POWER[k] && typeof st.names[k] === 'string') names[k] = st.names[k].slice(0, 24);
    });
    var last = null;
    if (st.last && Array.isArray(st.last.orders)) {
      last = { label: String(st.last.label || '').slice(0, 40), orders: st.last.orders.filter(function (o) {
        return Array.isArray(o) && POWER[o[0]] && typeof o[1] === 'string';
      }).map(function (o) { return [o[0], o[1].slice(0, 40), o[2] ? 1 : 0, o[3] ? 1 : 0]; }) };
    }
    return { v: 1, year: st.year, season: st.season, players: st.players, names: names, units: st.units,
      owners: owners, last: last, winner: POWER[st.winner] ? st.winner : null };
  }

  /** Order code: TW1.<POWER>.<gameId>.<payload> */
  function encodeOrders(state, power, orders) {
    var gid = gameId(state);
    var body = utf8(JSON.stringify(orders.map(orderText)));
    var ks = keystream(gid + power, body.length);
    for (var i = 0; i < body.length; i++) body[i] ^= ks[i];
    return 'TW1.' + power + '.' + gid + '.' + b64url(body);
  }
  function decodeOrders(state, code) {
    var m = /TW1\.([A-Z]{3})\.([0-9a-f]{8})\.([A-Za-z0-9_-]+)/.exec(code);
    if (!m) throw new Error('Not an order code');
    var power = m[1], gid = m[2];
    if (!POWER[power]) throw new Error('Unknown power ' + power);
    if (gid !== gameId(state)) throw new Error(POWER[power].name + "'s code is for a different turn");
    var body = unb64url(m[3]);
    var ks = keystream(gid + power, body.length);
    for (var i = 0; i < body.length; i++) body[i] ^= ks[i];
    var list;
    try { list = JSON.parse(fromUtf8(body)); } catch (e) { throw new Error(POWER[power].name + "'s code is damaged"); }
    return { power: power, orders: list.map(parseOrder).filter(Boolean) };
  }
  function findCodes(text) {
    return String(text || '').match(/TW1\.[A-Z]{3}\.[0-9a-f]{8}\.[A-Za-z0-9_-]+/g) || [];
  }

  return {
    MAP: MAP, PROV: PROV, POWER: POWER,
    newGame: newGame, gameId: gameId, seasonLabel: seasonLabel,
    unitAt: unitAt, unitsOf: unitsOf, scCount: scCount, adjustment: adjustment, buildSites: buildSites,
    canMove: canMove, canOccupy: canOccupy,
    parseOrder: parseOrder, orderText: orderText, describe: describe, checkOrder: checkOrder,
    resolveMovement: resolveMovement, resolveTurn: resolveTurn, powersToOrder: powersToOrder,
    encodeState: encodeState, decodeState: decodeState,
    encodeOrders: encodeOrders, decodeOrders: decodeOrders, findCodes: findCodes
  };
});
