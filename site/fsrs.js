/* FSRS-6 aralıklı tekrar hesabı.
 * ts-fsrs 5.4.2 (MIT, open-spaced-repetition) içindeki FSRSAlgorithm'in
 * gün tabanlı, karıştırmasız (fuzz kapalı) ve kısa vadeli adımlı sürümünün sadeleştirilmiş kopyasıdır.
 * Varsayılan parametreler ts-fsrs'in default_w değerleridir. Lisans notu: LISANS-FSRS.txt
 */
(function (root) {
  'use strict';
  var W = [0.212, 1.2931, 2.3065, 8.2956, 6.4133, 0.8334, 3.0194, 0.001, 1.8722, 0.1666, 0.796,
           1.4835, 0.0614, 0.2629, 1.6483, 0.6014, 1.8729, 0.5425, 0.0912, 0.0658, 0.1542];
  var S_MIN = 0.001, S_MAX = 36500, MAX_IVL = 36500;
  var AGAIN = 1, HARD = 2, GOOD = 3, EASY = 4;

  function roundTo(n, d) { var f = Math.pow(10, d); return Math.round(n * f) / f; }
  function clamp(v, lo, hi) { return Math.min(Math.max(v, lo), hi); }

  function create(opts) {
    opts = opts || {};
    var w = (opts.w || W).slice();
    var retention = typeof opts.retention === 'number' ? opts.retention : 0.9;
    if (!(retention > 0 && retention <= 1)) throw new Error('Hedef hatırlama oranı 0 ile 1 arasında olmalı');
    var decay = -w[20];
    var factor = roundTo(Math.exp(Math.log(0.9) / decay) - 1, 8);
    var ivlMod = roundTo((Math.pow(retention, 1 / decay) - 1) / factor, 8);

    function retrievability(t, s) {
      return roundTo(Math.pow(1 + factor * t / s, decay), 8);
    }
    function initDifficulty(g) { return roundTo(w[4] - Math.exp((g - 1) * w[5]) + 1, 8); }
    function initStability(g) { return Math.max(w[g - 1], 0.1); }
    function nextInterval(s) {
      return Math.min(Math.max(1, Math.round(s * ivlMod)), MAX_IVL);
    }
    function nextDifficulty(d, g) {
      var delta = -w[6] * (g - 3);
      var nd = d + roundTo(delta * (10 - d) / 9, 8);
      var rev = roundTo(w[7] * initDifficulty(EASY) + (1 - w[7]) * nd, 8);
      return clamp(rev, 1, 10);
    }
    function recallStability(d, s, r, g) {
      var hard = g === HARD ? w[15] : 1, easy = g === EASY ? w[16] : 1;
      return roundTo(clamp(s * (1 + Math.exp(w[8]) * (11 - d) * Math.pow(s, -w[9]) *
        (Math.exp((1 - r) * w[10]) - 1) * hard * easy), S_MIN, S_MAX), 8);
    }
    function forgetStability(d, s, r) {
      return roundTo(clamp(w[11] * Math.pow(d, -w[12]) * (Math.pow(s + 1, w[13]) - 1) *
        Math.exp((1 - r) * w[14]), S_MIN, S_MAX), 8);
    }
    function shortTermStability(s, g) {
      var sinc = Math.pow(s, -w[19]) * Math.exp(w[17] * (g - 3 + w[18]));
      if (g >= HARD) sinc = Math.max(sinc, 1);
      return roundTo(clamp(s * sinc, S_MIN, S_MAX), 8);
    }
    /* mem: {d, s} ya da null (yeni kart); t: son tekrardan bu yana geçen gün; g: 1-4 */
    function nextState(mem, t, g) {
      if (!(g >= 1 && g <= 4) || Math.floor(g) !== g) throw new Error('Geçersiz not: ' + g);
      if (!(t >= 0)) throw new Error('Geçersiz süre: ' + t);
      if (!mem) return { d: clamp(initDifficulty(g), 1, 10), s: initStability(g) };
      var d = mem.d, s = mem.s;
      if (!(d >= 1 && d <= 10 && s >= S_MIN)) throw new Error('Geçersiz hafıza durumu');
      var r = retrievability(t, s), ns;
      if (t === 0) ns = shortTermStability(s, g);
      else if (g === AGAIN) {
        var fail = forgetStability(d, s, r);
        ns = clamp(roundTo(s / Math.exp(w[17] * w[18]), 8), S_MIN, fail);
      } else ns = recallStability(d, s, r, g);
      return { d: nextDifficulty(d, g), s: ns };
    }
    return { nextState: nextState, nextInterval: nextInterval, retrievability: retrievability,
             initDifficulty: initDifficulty, initStability: initStability, w: w, retention: retention };
  }

  var api = { create: create, AGAIN: AGAIN, HARD: HARD, GOOD: GOOD, EASY: EASY, DEFAULT_W: W.slice() };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.FSRS = api;
})(typeof self !== 'undefined' ? self : this);
