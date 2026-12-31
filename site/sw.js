/* YÖKDİL Fen Kelime: çevrimdışı çalışma.
 * Yalnız kendi önbelleklerine (yfk- ile başlayan) dokunur; aynı alan adındaki başka sitelere ait önbellekleri silmez.
 * Kelime verisi ve sayfa: önce ağ, olmazsa önbellek (liste güncellenince hemen gelsin).
 * Diğer dosyalar: önce önbellek. Yalnız GET, aynı köken ve başarılı yanıtlar önbelleğe girer. */
'use strict';
var SURUM = 'yfk-v1-2026-12-31u';
var RESIMLER = ['expand', 'shrink', 'accumulate', 'fluctuate', 'decline', 'absorb', 'emit', 'penetrate', 'dissolve', 'evaporate',
  'erosion', 'photosynthesis', 'catalyst', 'wavelength', 'velocity', 'insulate', 'orbit', 'however', 'therefore', 'whereas']
  .map(function (w) { return 'resimler/' + w + '.svg'; })
  .concat(['zitlik', 'sebep', 'amac', 'kosul', 'zaman', 'ekleme', 'benzer'].map(function (w) { return 'resimler/baglac/' + w + '.svg'; }))
  .concat(['sira', 'adimlar'].map(function (w) { return 'resimler/ceviri/' + w + '.svg'; }))
  .concat(['turler', 'adimlar'].map(function (w) { return 'resimler/cloze/' + w + '.svg'; }))
  .concat(['zincir', 'sapma'].map(function (w) { return 'resimler/paragraf/' + w + '.svg'; }))
  .concat(['produce', 'store', 'reduce', 'atmosphere', 'resist', 'protect', 'cell', 'convert', 'gradual', 'harmful', 'detect',
    'expose', 'survive', 'virus', 'measure', 'increase', 'replace', 'molecule', 'gene', 'scarce', 'source', 'sample', 'particle',
    'pressure', 'remove', 'steady', 'react', 'limit', 'prevent', 'spread', 'consume', 'glacier', 'abrupt', 'compound', 'habitat',
    'eliminate', 'separate', 'bacterium', 'vaccine', 'combine', 'fragment', 'extinct', 'exceed',
    'rate', 'severe', 'species', 'cause', 'amount', 'organism', 'effect', 'process', 'dependent', 'structure', 'rare', 'require', 'solution', 'observe', 'generate', 'respond', 'efficient', 'infection', 'current', 'climate', 'accurate', 'pollution', 'predict', 'frequency', 'dense', 'mainly', 'partly', 'solely', 'acid', 'capacity',
    'consist', 'component', 'vulnerable', 'considerably', 'slightly', 'transmit', 'rigid', 'porous', 'extend', 'evolve', 'enzyme', 'distinguish', 'widespread', 'alloy', 'renewable', 'permanent', 'resemble', 'presence', 'absence', 'rapid', 'protein', 'immune', 'fertile', 'microscopic', 'magnitude', 'range', 'pattern', 'variety', 'reveal', 'excessive',
    'resistant', 'effective', 'rarely', 'method', 'allow', 'infer', 'originate', 'alter', 'affect', 'determine', 'conventional', 'consequence', 'capable', 'reliable', 'roughly', 'impact', 'evidence', 'device', 'contribute', 'concentrate', 'withstand', 'deplete', 'pathogen', 'improve', 'factor', 'alternative', 'tissue', 'synthetic', 'drawback', 'conserve',
    'finding', 'increasingly', 'eventually', 'entirely', 'suitable', 'evident', 'estimate', 'deliberately', 'refute', 'nearly', 'lack', 'identify', 'exhaust', 'element', 'risk', 'remarkable', 'previous', 'postpone', 'phenomenon', 'favourable', 'essential', 'degrade', 'constant', 'comparable', 'barely', 'attribute', 'trigger', 'transparent', 'toxic', 'recycle',
    'accordingly', 'significant', 'relatively', 'role', 'analyse', 'adopt', 'verify', 'vary', 'threat', 'substantial', 'solvent', 'soluble', 'scale', 'recover', 'readily', 'purpose', 'proportion', 'predator', 'persist', 'nutrient', 'merely', 'mechanism', 'investigate', 'hypothesis', 'humid', 'extensive', 'enable', 'abundant', 'assess', 'exploit',
    'apply', 'tolerate', 'tendency', 'temporary', 'symptom', 'stable', 'restore', 'regulate', 'property', 'prone', 'primary', 'preserve', 'variable', 'support', 'obstacle', 'hinder', 'negligible', 'fragile', 'durable', 'identical', 'distribute', 'isolate', 'indicate', 'mitigate', 'metabolism', 'ecosystem', 'hazardous', 'exception', 'potential', 'precaution',
    'as', 'because', 'unless', 'although', 'so-that', 'since', 'such-as', 'despite', 'until', 'once', 'while', 'emission', 'yet', 'considerable', 'obtain', 'whether', 'rather-than', 'rapidly', 'as-a-result', 'otherwise', 'moreover', 'provided-that', 'even-though', 'minute', 'in-order-to', 'instead', 'because-of', 'according-to', 'largely', 'gradually',
    'for-example', 'as-long-as', 'steadily', 'origin', 'confirm', 'similarly', 'in-addition', 'for-instance', 'previously', 'examine', 'even-if', 'delay', 'abruptly', 'throughout', 'likewise', 'consequently', 'break-down', 'transform', 'as-soon-as', 'approach', 'accuracy', 'scarcely', 'prolong', 'monitor', 'in-spite-of', 'virtually', 'precise', 'on-the-other-hand', 'on-behalf-of', 'due-to',
    'dramatically', 'by-the-time', 'prediction', 'neither-x-nor', 'limitation', 'in-contrast', 'flexible', 'equipment', 'significantly', 'prior', 'owing-to', 'involve', 'interact', 'hardly', 'explore', 'efficiency', 'dimension', 'depend-on', 'complex', 'collapse', 'artificial', 'susceptible', 'stem', 'scarcity', 'originally', 'opaque', 'in-terms-of', 'in-favour-of', 'greenhouse-gas', 'fossil-fuel',
    'drought', 'contribute-to', 'contaminate', 'by-means-of', 'at-the-expense-of', 'arid', 'adverse', 'account-for', 'yield', 'via', 'suppress', 'rely-on', 'regardless-of', 'instrument', 'immune-system', 'ideal', 'function', 'emerge', 'either-x-or', 'dispose', 'discard', 'characterise', 'apart-from', 'advantage', 'synthesise', 'refer-to', 'prior-to', 'partially', 'obvious', 'not-only-x-but-also',
    'mutation', 'mild', 'membrane', 'intense', 'inevitable', 'induce', 'in-the-absence-of', 'in-response-to', 'in-other-words', 'in-case', 'hazard', 'give-off', 'diversity', 'diverse', 'circuit', 'carry-out', 'arise', 'appropriate', 'adapt', 'acquire', 'achieve', 'with-regard-to', 'volatile', 'transient', 'sufficient', 'stimulate', 'so-x-that', 'shortage', 'reluctant', 'purify',
    'principal', 'preliminary', 'occasionally', 'namely', 'minuscule', 'markedly', 'initially', 'initial', 'inhibit', 'inherit', 'influence', 'inadvertently', 'illustrate', 'give-rise-to', 'furthermore', 'flourish', 'extent', 'erode', 'distinct', 'deficiency', 'continuously', 'build-up', 'besides', 'beneficial', 'assume', 'as-well-as', 'ambiguous', 'alleviate', 'aggravate', 'viable',
    'vast', 'valid', 'trait', 'thorough', 'technique', 'sustain', 'suspension', 'substantially', 'specimen', 'so-as-to', 'simultaneously', 'simultaneous', 'rule-out', 'rudimentary', 'result-from', 'restrict', 'respiration', 'quantity', 'precisely', 'phase-out', 'modify', 'look-into', 'intensive', 'integrate', 'in-the-form-of', 'in-contrast-to', 'in-addition-to', 'imply', 'frequently', 'find-out',
    'feature', 'establish', 'encounter', 'deviation', 'derive', 'cope-with', 'consistent', 'challenge', 'biodiversity', 'associate', 'assemble', 'approximately', 'apparent', 'along-with', 'adequate', 'with-the-exception-of', 'voltage', 'trend', 'take-up', 'take-place', 'run-out-of', 'robust', 'result-in', 'resilient', 'profound', 'point-out', 'numerous', 'moderate', 'maintain', 'lethal',
    'in-the-vicinity-of', 'immense', 'hence', 'govern', 'forecast', 'dominant', 'crucial', 'consecutive', 'compose', 'comparatively', 'be-exposed-to', 'adjust', 'wipe-out', 'whereby', 'vital', 'validate', 'vague', 'utilise', 'unprecedented', 'unique', 'uniform', 'undergo', 'ultimately', 'ultimate', 'turn-into', 'tremendous', 'thrive', 'take-into-account', 'sustainable', 'surpass',
    'substitute', 'subsequently', 'subsequent', 'stand-for', 'sophisticated', 'set-up', 'seldom', 'scope', 'relevant', 'recession', 'ratio', 'quantify', 'put-forward', 'provoke', 'procedure', 'primitive', 'primarily', 'prevalent', 'presume', 'presumably', 'predominantly', 'predominant', 'potentially', 'plausible', 'permit', 'parameter', 'outcome', 'optimal', 'on-the-contrary', 'objective',
    'novel', 'nonetheless', 'necessitate', 'marginal', 'malignant', 'make-up', 'lead-to', 'lay-out', 'keep-up-with', 'intrinsic', 'insufficient', 'innovative', 'initiate', 'inherent', 'inevitably', 'indispensable', 'indeed', 'incorporate', 'in-fact', 'in-accordance-with', 'implicit', 'implementation', 'implement', 'impede', 'homogeneous', 'heterogeneous', 'hasten', 'harness', 'hamper', 'go-through',
    'given-that', 'fundamental', 'figure-out', 'feasible', 'fatal', 'facilitate', 'explicit', 'exclusively', 'exacerbate', 'evaluate', 'eradicate', 'equivalent', 'entail', 'ensure', 'enhance', 'endure', 'employ', 'dynamic', 'distinctive', 'differentiate', 'differ-from', 'die-out', 'diagnose', 'devise', 'detrimental', 'demonstrate', 'define', 'deduce', 'deal-with', 'cut-down-on',
    'crude', 'criterion', 'correlate', 'controversial', 'contrary', 'contradict', 'contamination', 'constrain', 'constitute', 'constituent', 'constantly', 'consist-of', 'conducive', 'comprise', 'comprehensive', 'compatible', 'compared-to', 'come-up-with', 'classify', 'chronic', 'cease', 'bring-down', 'bring-about', 'benign', 'be-susceptible-to', 'be-subject-to', 'be-similar-to', 'be-responsible-for', 'be-related-to', 'be-prone-to',
    'be-composed-of', 'be-capable-of', 'be-associated-with', 'attain', 'assumption', 'aspect', 'ascribe', 'ascertain', 'apparently', 'apparatus', 'anticipate', 'analogous', 'acute', 'activate', 'accomplish', 'abundance', 'cause-n', 'measure-n', 'estimate-n', 'range-v'].map(function (w) { return 'resimler/kelime/' + w + '.svg'; }));
var ONCEDEN = ['./', 'index.html', 'style.css', 'app.js', 'fsrs.js', 'manifest.webmanifest', 'icon.svg', 'icon-192.png', 'icon-512.png',
  'data/kelimeler.json', 'data/kokler.json', 'data/okuma.json', 'data/dersler.json', 'data/denemeler.json', 'data/denemeler/a1.json', 'data/denemeler/d1.json',
  'data/denemeler/d2.json', 'data/denemeler/g1.json'].concat(RESIMLER, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10].map(function (n) { return 'resimler/hikaye/h' + (n < 10 ? '0' : '') + n + '.svg'; }));

self.addEventListener('install', function (e) {
  e.waitUntil(caches.open(SURUM).then(function (c) { return c.addAll(ONCEDEN); }).then(function () { return self.skipWaiting(); }));
});
self.addEventListener('activate', function (e) {
  e.waitUntil(caches.keys().then(function (adlar) {
    return Promise.all(adlar.filter(function (a) { return a.indexOf('yfk-') === 0 && a !== SURUM; }).map(function (a) { return caches.delete(a); }));
  }).then(function () { return self.clients.claim(); }));
});
function sakla(istek, yanit) {
  if (yanit && yanit.ok && yanit.type === 'basic') {
    var kopya = yanit.clone();
    caches.open(SURUM).then(function (c) { c.put(istek, kopya); });
  }
  return yanit;
}
self.addEventListener('fetch', function (e) {
  var istek = e.request;
  if (istek.method !== 'GET') return;
  var url = new URL(istek.url);
  if (url.origin !== self.location.origin) return;
  var agOnce = istek.mode === 'navigate' || url.pathname.indexOf('/data/') >= 0;
  if (agOnce) {
    e.respondWith(fetch(istek).then(function (y) { return sakla(istek, y); }).catch(function () {
      return caches.match(istek, { ignoreSearch: true }).then(function (y) { return y || caches.match('index.html'); });
    }));
  } else {
    e.respondWith(caches.match(istek).then(function (y) {
      return y || fetch(istek).then(function (yy) { return sakla(istek, yy); });
    }));
  }
});
