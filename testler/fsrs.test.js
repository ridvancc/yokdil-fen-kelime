// fsrs.js'i ts-fsrs 5.4.2'nin kendi FSRSAlgorithm sınıfıyla karşılaştırır.
// Çalıştırma: node testler/fsrs.test.js /yol/ts-fsrs/dist/index.cjs
const assert = require('assert');
const path = require('path');
const mine = require(path.join(__dirname, '..', 'site', 'fsrs.js'));
const ref = require(process.argv[2]);
let n = 0;
for (const ret of [0.9, 0.85, 0.95]) {
  const a = new ref.FSRSAlgorithm(ref.generatorParameters({ request_retention: ret, enable_fuzz: false }));
  const b = mine.create({ retention: ret });
  // rastgele ama tekrarlanabilir dizi
  let seed = 12345;
  const rnd = () => (seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648;
  for (let k = 0; k < 4000; k++) {
    let mA = null, mB = null;
    for (let step = 0; step < 12; step++) {
      const g = 1 + Math.floor(rnd() * 4);
      const t = step === 0 ? 0 : (rnd() < 0.25 ? 0 : Math.floor(rnd() * 120));
      const ra = a.next_state(mA ? { difficulty: mA.d, stability: mA.s } : null, t, g);
      const rb = b.nextState(mB, t, g);
      assert.ok(Math.abs(ra.difficulty - rb.d) < 1e-9, `D farkı ${ra.difficulty} ${rb.d}`);
      assert.ok(Math.abs(ra.stability - rb.s) < 1e-9, `S farkı ${ra.stability} ${rb.s}`);
      assert.strictEqual(a.next_interval(ra.stability, t), b.nextInterval(rb.s), 'aralık farkı');
      assert.ok(Math.abs(a.forgetting_curve(t, ra.stability) - b.retrievability(t, rb.s)) < 1e-9);
      mA = { d: ra.difficulty, s: ra.stability }; mB = rb; n++;
    }
  }
}
console.log('FSRS karşılaştırması geçti:', n, 'adım');
