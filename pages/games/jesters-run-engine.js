/* The Jester's Run: rules engine (no DOM). A solo poker game for the AI Arcana deck,
 * played over Yve Lepkowski's Clown Town Tarot (CC BY-SA 4.0). Our own house rules,
 * Dec 16 2026, untested numbers: change any that feel wrong.
 *
 * Score ("applause") = (hand laughs + card pips) x crowd.
 * The crowd starts at 1 each act and rises by 1 for every hand TYPE you haven't
 * played yet this act (variety pleases a circus crowd); repeating a type keeps it.
 * Works in the browser (window.JestersRun) and in node (module.exports).
 */
(function (root) {
  'use strict';

  var SUITS = ['Cups', 'Coins', 'Batons', 'Swords'];
  var SUIT_SIGN = { Cups: '♥', Coins: '♦', Batons: '♣', Swords: '♠' };
  // rank number: Ace 1 (also high), 2..10, Page 11, Queen 12, King 13
  var RANK_NUM = { Ace: 1, Two: 2, Three: 3, Four: 4, Five: 5, Six: 6, Seven: 7, Eight: 8, Nine: 9, Ten: 10, Page: 11, Queen: 12, King: 13 };
  var RANK_LABEL = { 1: 'A', 11: 'P', 12: 'Q', 13: 'K' };

  var HANDS = [
    // [id, label, laughs]
    ['high', 'High card', 5],
    ['pair', 'Pair', 15],
    ['twopair', 'Two pair', 25],
    ['three', 'Three of a kind', 35],
    ['straight', 'Straight', 50],
    ['flush', 'Flush', 50],
    ['full', 'Full house', 70],
    ['four', 'Four of a kind', 100],
    ['sflush', 'Straight flush', 150]
  ];
  var HAND_INFO = {};
  HANDS.forEach(function (h, i) { HAND_INFO[h[0]] = { label: h[1], laughs: h[2], order: i }; });

  var TARGETS = [120, 200, 300, 450, 650, 900];
  var HAND_SIZE = 7, PLAYS = 3, DISCARDS = 2, CROWD_MAX = 6;

  function pips(card) {
    if (card.wild) return 0;
    if (card.rank === 1) return 11;
    return card.rank >= 11 ? 10 : card.rank;
  }
  function label(card) {
    if (card.wild) return 'Chatbot (wild)';
    return (RANK_LABEL[card.rank] || String(card.rank)) + SUIT_SIGN[card.suit];
  }

  function counts(cards) {
    var m = {};
    cards.forEach(function (c) { m[c.rank] = (m[c.rank] || 0) + 1; });
    return m;
  }

  function isStraight(ranks, gaps) {
    if (ranks.length !== 5) return false;
    var tryRanks = function (rs) {
      rs = rs.slice().sort(function (a, b) { return a - b; });
      for (var i = 1; i < rs.length; i++) if (rs[i] === rs[i - 1]) return false;
      return rs[4] - rs[0] <= 4 + (gaps || 0);
    };
    if (tryRanks(ranks)) return true;
    if (ranks.indexOf(1) >= 0) return tryRanks(ranks.map(function (r) { return r === 1 ? 14 : r; }));
    return false;
  }

  // Evaluate 1-5 concrete (non-wild) cards. opts: { gap: 1 (Robotaxi), anySuit: true (Hallucination) }
  function evalConcrete(cards, opts) {
    opts = opts || {};
    var n = cards.length, ranks = cards.map(function (c) { return c.rank; });
    var suits = cards.map(function (c) { return c.suit; });
    var flush = false;
    if (n === 5) {
      var sc = {}; suits.forEach(function (s) { sc[s] = (sc[s] || 0) + 1; });
      var most = Math.max.apply(null, Object.keys(sc).map(function (k) { return sc[k]; }));
      flush = most === 5 || (opts.anySuit && most >= 4);
    }
    var straight = isStraight(ranks, opts.gap);
    var cs = counts(cards), groups = Object.keys(cs).map(function (k) { return cs[k]; }).sort(function (a, b) { return b - a; });
    var id = 'high';
    if (straight && flush) id = 'sflush';
    else if (groups[0] === 4) id = 'four';
    else if (groups[0] === 3 && groups[1] === 2) id = 'full';
    else if (flush) id = 'flush';
    else if (straight) id = 'straight';
    else if (groups[0] === 3) id = 'three';
    else if (groups[0] === 2 && groups[1] === 2) id = 'twopair';
    else if (groups[0] === 2) id = 'pair';
    // which cards count: all for 5-card hands; the matched groups otherwise; the top card for High card
    var scored;
    if (['sflush', 'flush', 'straight', 'full'].indexOf(id) >= 0) scored = cards.slice();
    else if (id === 'high') scored = [cards.slice().sort(function (a, b) { return pips(b) - pips(a); })[0]];
    else scored = cards.filter(function (c) { return cs[c.rank] >= 2; });
    return { id: id, scored: scored };
  }

  // The Chatbot is wild: try it as every rank and suit, keep the best.
  function evaluate(cards, opts) {
    if (!cards.length) return null;
    var wild = cards.filter(function (c) { return c.wild; });
    var rest = cards.filter(function (c) { return !c.wild; });
    if (!wild.length) return evalConcrete(cards, opts);
    var best = null;
    for (var r = 1; r <= 13; r++) {
      for (var s = 0; s < 4; s++) {
        var stand = { rank: r, suit: SUITS[s], standIn: true };
        var res = evalConcrete(rest.concat([stand]), opts);
        if (!best || HAND_INFO[res.id].order > HAND_INFO[best.id].order) {
          best = { id: res.id, scored: res.scored.map(function (c) { return c.standIn ? wild[0] : c; }) };
        }
      }
    }
    return best;
  }

  // Score one play. state: { crowd, typesThisAct:Set-like obj, knights:[suit...], next:{...}, valueFn:{handId:bonus} }
  function scorePlay(cards, state) {
    var next = state.next || {};
    var ev = evaluate(cards, { gap: next.robotaxi ? 1 : 0, anySuit: !!next.hallucination });
    var id = ev.id;
    if (next.agi && cards.length === 5) id = 'sflush';
    if (next.localModel && id === 'high') id = 'three';
    var scored = (next.agi && cards.length === 5) ? cards.slice() : ev.scored;
    var lines = [];
    var laughs = HAND_INFO[id].laughs;
    var cardPips = scored.reduce(function (t, c) { return t + pips(c); }, 0);
    var bonus = 0;
    var knights = state.knights || [];
    if (knights.indexOf('Coins') >= 0) {
      var nc = scored.filter(function (c) { return c.suit === 'Coins'; }).length;
      if (nc) { bonus += 20 * nc; lines.push('Knight of Coins +' + (20 * nc)); }
    }
    if (knights.indexOf('Batons') >= 0) {
      var nb = scored.filter(function (c) { return c.suit === 'Batons'; }).length;
      if (nb) { bonus += 8 * nb; lines.push('Knight of Batons +' + (8 * nb)); }
    }
    if (next.datacenter) { bonus += 50; lines.push('The Datacenter +50'); }

    var crowd = state.crowd;
    var fresh = !state.typesThisAct[id];
    if (fresh) crowd = Math.min(CROWD_MAX, crowd + 1);
    var mult = crowd;
    if (knights.indexOf('Cups') >= 0 && scored.some(function (c) { return c.suit === 'Cups'; })) { mult += 1; lines.push('Knight of Cups +1 crowd'); }
    if (state.valueFn && state.valueFn[id]) { mult += state.valueFn[id]; lines.push('The Value Function +' + state.valueFn[id] + ' crowd'); }
    if (next.singularity) { mult += next.singularity; lines.push('The Singularity +' + next.singularity + ' crowd'); }
    if (next.temperature) { mult = Math.max(mult, CROWD_MAX); lines.push('Temperature: the crowd goes wild'); }
    if (next.rsi) { mult *= 2; lines.push('RSI x2'); }
    if (next.companion && id === 'pair') { mult *= 3; lines.push('The Companion x3'); }
    if (next.misaligned) { mult *= 3; lines.push('Misaligned AI x3'); }
    if (next.bubble) { mult *= 4; lines.push('The Bubble x4'); }
    if (knights.indexOf('Swords') >= 0 && scored.some(function (c) { return c.suit === 'Swords' && c.rank >= 11; })) { mult *= 2; lines.push('Knight of Swords x2'); }

    var total = (laughs + cardPips + bonus) * mult;
    return { id: id, label: HAND_INFO[id].label, laughs: laughs, pips: cardPips, bonus: bonus, crowd: crowd, mult: mult, total: total, fresh: fresh, scored: scored, lines: lines };
  }

  // Deck from a grammar: 52 suit cards without the Knights, plus 0 The Fool as the wild Chatbot.
  function deckFrom(nodes) {
    var deck = [];
    nodes.forEach(function (n) {
      var m = n.metadata || {};
      if (m.arcana === 'trump' && Number(m.number) === 0) deck.push({ id: n.id, wild: true, img: n.image_url, name: n.name });
      if (m.arcana !== 'minor' || !m.suit || m.rank === 'Knight') return;
      var r = RANK_NUM[m.rank];
      if (!r || SUITS.indexOf(m.suit) < 0) return;
      deck.push({ id: n.id, rank: r, suit: m.suit, img: n.image_url, name: n.name });
    });
    return deck;
  }

  function shuffle(a, rnd) {
    rnd = rnd || Math.random;
    for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(rnd() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; }
    return a;
  }

  var api = { SUITS: SUITS, SUIT_SIGN: SUIT_SIGN, HANDS: HANDS, HAND_INFO: HAND_INFO, TARGETS: TARGETS, HAND_SIZE: HAND_SIZE,
    PLAYS: PLAYS, DISCARDS: DISCARDS, CROWD_MAX: CROWD_MAX, pips: pips, label: label, evaluate: evaluate,
    scorePlay: scorePlay, deckFrom: deckFrom, shuffle: shuffle };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.JestersRun = api;
})(this);
