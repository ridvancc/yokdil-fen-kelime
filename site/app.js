/* YÖKDİL Fen Kelime: uygulama kodu.
 * Kurallar: veriden gelen hiçbir metin innerHTML ile basılmaz (yalnız textContent / createTextNode).
 * Kayıt bozuksa site çökmez: bozuk kayıtlar atlanır, ham kopyası ayrı anahtarda saklanır.
 */
(function () {
  'use strict';

  // ---------- Küçük yardımcılar ----------
  var $ = function (s, r) { return (r || document).querySelector(s); };
  function h(tag, props) {
    var el = document.createElement(tag);
    if (props) {
      Object.keys(props).forEach(function (k) {
        var v = props[k];
        if (v === null || v === undefined || v === false) return;
        if (k === 'class') el.className = v;
        else if (k === 'text') el.textContent = String(v);
        else if (k.slice(0, 2) === 'on' && typeof v === 'function') el.addEventListener(k.slice(2), v);
        else if (k === 'value') el.value = v;
        else if (k === 'checked') el.checked = !!v;
        else if (v === true) el.setAttribute(k, '');
        else el.setAttribute(k, String(v));
      });
    }
    for (var i = 2; i < arguments.length; i++) ekle(el, arguments[i]);
    return el;
  }
  function ekle(el, c) {
    if (c === null || c === undefined || c === false) return;
    if (Array.isArray(c)) { c.forEach(function (x) { ekle(el, x); }); return; }
    if (typeof c === 'string' || typeof c === 'number') el.appendChild(document.createTextNode(String(c)));
    else el.appendChild(c);
  }
  function bosalt(el) { while (el.firstChild) el.removeChild(el.firstChild); return el; }
  function karistir(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function sec(a, n) { return karistir(a).slice(0, n); }
  function kucuk(s) { return String(s).toLocaleLowerCase('en'); }

  // ---------- Tarih (yerel gün numarası) ----------
  var GUN_MS = 86400000;
  function gunNo(y, m, d) { return Math.round(Date.UTC(y, m - 1, d) / GUN_MS); }
  function bugun() { var t = new Date(); return gunNo(t.getFullYear(), t.getMonth() + 1, t.getDate()); }
  var AYLAR = ['Ocak', 'Şubat', 'Mart', 'Nisan', 'Mayıs', 'Haziran', 'Temmuz', 'Ağustos', 'Eylül', 'Ekim', 'Kasım', 'Aralık'];
  function tarihYaz(g, yilli) {
    var d = new Date(g * GUN_MS);
    return d.getUTCDate() + ' ' + AYLAR[d.getUTCMonth()] + (yilli ? ' ' + d.getUTCFullYear() : '');
  }
  function sureYaz(gun) {
    if (gun <= 0) return 'bugün';
    if (gun === 1) return '1 gün';
    if (gun < 30) return gun + ' gün';
    if (gun < 365) return Math.round(gun / 30) + ' ay';
    return (gun / 365).toFixed(1).replace('.', ',') + ' yıl';
  }

  // ---------- Sınav takvimi (ÖSYM 2027 takvimi; tarihleri ÖSYM'den kontrol edin) ----------
  var SINAV = gunNo(2027, 2, 28), BASVURU1 = gunNo(2027, 1, 12), BASVURU2 = gunNo(2027, 1, 20),
      GEC_BASVURU = gunNo(2027, 1, 28), SONUC = gunNo(2027, 3, 26), YALNIZ_TEKRAR = SINAV - 14;

  // ---------- Resim denemesi: 20 resimli kelime ve onlara denk 20 resimsiz kelime ----------
  var PILOT = ['expand_v', 'shrink_v', 'accumulate_v', 'fluctuate_v', 'decline_v', 'absorb_v', 'emit_v', 'penetrate_v',
    'dissolve_v', 'evaporate_v', 'erosion_term', 'photosynthesis_term', 'catalyst_term', 'wavelength_term',
    'velocity_term', 'insulate_term', 'orbit_term', 'however_conj', 'therefore_conj', 'whereas_conj'];
  var KONTROL = ['contract_v', 'diminish_v', 'accelerate_v', 'disperse_v', 'condense_v', 'decompose_v', 'release_v',
    'extract_v', 'retain_v', 'deteriorate_v', 'sediment_term', 'friction_term', 'density_term', 'radiation_term',
    'corrosion_term', 'gravity_term', 'conductor_term', 'nevertheless_conj', 'thus_conj', 'conversely_conj'];
  var PILOT_SET = {}; PILOT.forEach(function (id) { PILOT_SET[id] = 1; });
  var KONTROL_SET = {}; KONTROL.forEach(function (id) { KONTROL_SET[id] = 1; });
  // Soru bankalarında en sık geçen, resme uygun kelimeler (araclar/kelime_resim_ciz.py çizer, resimler/kelime/).
  // Denemenin karşılaştırma grubu (KONTROL) bilerek dışarıda: o 20 kelime resimsiz kalmalı.
  var RESIMLI = ['produce_v', 'store_v', 'reduce_v', 'atmosphere_term', 'resist_v', 'protect_v', 'cell_term', 'convert_v',
    'gradual_adj', 'harmful_adj', 'detect_v', 'expose_v', 'survive_v', 'virus_term', 'measure_v', 'increase_v',
    'replace_v', 'molecule_term', 'gene_term', 'scarce_adj', 'source_n', 'sample_n', 'particle_term', 'pressure_term',
    'remove_v', 'steady_adj', 'react_v', 'limit_v', 'prevent_v', 'spread_v', 'consume_v', 'glacier_term',
    'abrupt_adj', 'compound_term', 'habitat_term', 'eliminate_v', 'separate_v', 'bacterium_term', 'vaccine_term', 'combine_v',
    'fragment_term', 'extinct_term', 'exceed_v',
    // 30 Ara: soru bankalarında en sık geçen 30 kelime daha (süreç, ilişki, derece)
    'rate_n', 'severe_adj', 'species_term', 'cause_v', 'amount_n', 'organism_term', 'effect_n', 'process_n', 'dependent_adj',
    'structure_n', 'rare_adj', 'require_v', 'solution_n', 'observe_v', 'generate_v', 'respond_v', 'efficient_adj',
    'infection_term', 'current_term', 'climate_term', 'accurate_adj', 'pollution_n', 'predict_v', 'frequency_n',
    'dense_adj', 'mainly_adv', 'partly_adv', 'solely_adv', 'acid_term', 'capacity_n',
    // 30 Ara 10:00: 30 kelime daha (yapı, derece, süreç, var/yok)
    'consist_v', 'component_n', 'vulnerable_adj', 'considerably_adv', 'slightly_adv', 'transmit_v', 'rigid_adj', 'porous_adj',
    'extend_v', 'evolve_v', 'enzyme_term', 'distinguish_v', 'widespread_adj', 'alloy_term', 'renewable_adj', 'permanent_adj',
    'resemble_v', 'presence_n', 'absence_n', 'rapid_adj', 'protein_term', 'immune_adj', 'fertile_adj', 'microscopic_adj',
    'magnitude_n', 'range_n', 'pattern_n', 'variety_n', 'reveal_v', 'excessive_adj',
    // 30 Ara 11:00: 30 kelime daha (etki, yöntem, kanıt, kaynak)
    'resistant_adj', 'effective_adj', 'rarely_adv', 'method_n', 'allow_v', 'infer_v', 'originate_v', 'alter_v',
    'affect_v', 'determine_v', 'conventional_adj', 'consequence_n', 'capable_adj', 'reliable_adj', 'roughly_adv', 'impact_n',
    'evidence_n', 'device_n', 'contribute_v', 'concentrate_v', 'withstand_v', 'deplete_v', 'pathogen_term', 'improve_v',
    'factor_n', 'alternative_n', 'tissue_term', 'synthetic_adj', 'drawback_n', 'conserve_v',
    // 30 Ara 12:00: 30 kelime daha (bulgu, zaman, derece, tehlike)
    'finding_n', 'increasingly_adv', 'eventually_adv', 'entirely_adv', 'suitable_adj', 'evident_adj', 'estimate_v', 'deliberately_adv',
    'refute_v', 'nearly_adv', 'lack_n', 'identify_v', 'exhaust_v', 'element_term', 'risk_n', 'remarkable_adj',
    'previous_adj', 'postpone_v', 'phenomenon_n', 'favourable_adj', 'essential_adj', 'degrade_v', 'constant_adj', 'comparable_adj',
    'barely_adv', 'attribute_v', 'trigger_v', 'transparent_adj', 'toxic_adj', 'recycle_v',
    // 30 Ara 13:00: 30 kelime daha (ilişki, yöntem, madde, miktar)
    'accordingly_adv', 'significant_adj', 'relatively_adv', 'role_n', 'analyse_v', 'adopt_v', 'verify_v', 'vary_v',
    'threat_n', 'substantial_adj', 'solvent_term', 'soluble_adj', 'scale_n', 'recover_v', 'readily_adv', 'purpose_n',
    'proportion_n', 'predator_term', 'persist_v', 'nutrient_term', 'merely_adv', 'mechanism_n', 'investigate_v', 'hypothesis_n',
    'humid_adj', 'extensive_adj', 'enable_v', 'abundant_adj', 'assess_v', 'exploit_v',
    // 30 Ara 14:00: 30 kelime daha (durum, değişim, güvenlik, canlılar)
    'apply_v', 'tolerate_v', 'tendency_n', 'temporary_adj', 'symptom_term', 'stable_adj', 'restore_v', 'regulate_v',
    'property_n', 'prone_adj', 'primary_adj', 'preserve_v', 'variable_n', 'support_v', 'obstacle_n', 'hinder_v',
    'negligible_adj', 'fragile_adj', 'durable_adj', 'identical_adj', 'distribute_v', 'isolate_v', 'indicate_v', 'mitigate_v',
    'metabolism_term', 'ecosystem_term', 'hazardous_adj', 'exception_n', 'potential_adj', 'precaution_n',
    // 31 Ara 00:08: bağlaçlar ve sık kelimeler (dosya adı kimlikten: so-that.svg)
    'as_conj', 'because_conj', 'unless_conj', 'although_conj', 'so-that_conj', 'since_conj', 'such-as_conj', 'despite_conj',
    'until_conj', 'once_conj', 'while_conj', 'emission_n', 'yet_conj', 'considerable_adj', 'obtain_v', 'whether_conj',
    'rather-than_conj', 'rapidly_adv', 'as-a-result_conj', 'otherwise_conj', 'moreover_conj', 'provided-that_conj', 'even-though_conj', 'minute_adj',
    'in-order-to_conj', 'instead_conj', 'because-of_conj', 'according-to_prep', 'largely_adv', 'gradually_adv',
    // 31 Ara 02:08: sık kelimeler (sıklık sırasıyla)
    'for-example_conj', 'as-long-as_conj', 'steadily_adv', 'origin_n', 'confirm_v', 'similarly_conj', 'in-addition_conj', 'for-instance_conj',
    'previously_adv', 'examine_v', 'even-if_conj', 'delay_v', 'abruptly_adv', 'throughout_prep', 'likewise_conj', 'consequently_conj',
    'break-down_phr', 'transform_v', 'as-soon-as_conj', 'approach_n', 'accuracy_n', 'scarcely_adv', 'prolong_v', 'monitor_v',
    'in-spite-of_conj', 'virtually_adv', 'precise_adj', 'on-the-other-hand_conj', 'on-behalf-of_prep', 'due-to_conj',
    // 31 Ara 03:08: sık kelimeler (sıklık sırasıyla)
    'dramatically_adv', 'by-the-time_conj', 'prediction_n', 'neither-x-nor_conj', 'limitation_n', 'in-contrast_conj', 'flexible_adj', 'equipment_n',
    'significantly_adv', 'prior_adj', 'owing-to_conj', 'involve_v', 'interact_v', 'hardly_adv', 'explore_v', 'efficiency_n',
    'dimension_n', 'depend-on_prep', 'complex_adj', 'collapse_v', 'artificial_adj', 'susceptible_adj', 'stem_v', 'scarcity_n',
    'originally_adv', 'opaque_adj', 'in-terms-of_prep', 'in-favour-of_prep', 'greenhouse-gas_term', 'fossil-fuel_term',
    // 31 Ara 04:08: sık kelimeler (sıklık sırasıyla)
    'drought_term', 'contribute-to_prep', 'contaminate_v', 'by-means-of_prep', 'at-the-expense-of_prep', 'arid_adj', 'adverse_adj', 'account-for_prep',
    'yield_v', 'via_prep', 'suppress_v', 'rely-on_prep', 'regardless-of_conj', 'instrument_n', 'immune-system_term', 'ideal_adj',
    'function_n', 'emerge_v', 'either-x-or_conj', 'dispose_v', 'discard_v', 'characterise_v', 'apart-from_prep', 'advantage_n',
    'synthesise_v', 'refer-to_phr', 'prior-to_prep', 'partially_adv', 'obvious_adj', 'not-only-x-but-also_conj',
    // 31 Ara 05:08: sık kelimeler (sıklık sırasıyla)
    'mutation_term', 'mild_adj', 'membrane_term', 'intense_adj', 'inevitable_adj', 'induce_v', 'in-the-absence-of_prep', 'in-response-to_prep',
    'in-other-words_conj', 'in-case_conj', 'hazard_n', 'give-off_phr', 'diversity_n', 'diverse_adj', 'circuit_term', 'carry-out_phr',
    'arise_v', 'appropriate_adj', 'adapt_v', 'acquire_v', 'achieve_v', 'with-regard-to_prep', 'volatile_adj', 'transient_adj',
    'sufficient_adj', 'stimulate_v', 'so-x-that_conj', 'shortage_n', 'reluctant_adj', 'purify_v',
    // 31 Ara 06:08: sık kelimeler (sıklık sırasıyla)
    'principal_adj', 'preliminary_adj', 'occasionally_adv', 'namely_conj', 'minuscule_adj', 'markedly_adv', 'initially_adv', 'initial_adj',
    'inhibit_v', 'inherit_term', 'influence_v', 'inadvertently_adv', 'illustrate_v', 'give-rise-to_phr', 'furthermore_conj', 'flourish_v',
    'extent_n', 'erode_v', 'distinct_adj', 'deficiency_n', 'continuously_adv', 'build-up_phr', 'besides_conj', 'beneficial_adj',
    'assume_v', 'as-well-as_conj', 'ambiguous_adj', 'alleviate_v', 'aggravate_v', 'viable_adj',
    // 31 Ara 07:08: sık kelimeler (sıklık sırasıyla)
    'vast_adj', 'valid_adj', 'trait_n', 'thorough_adj', 'technique_n', 'sustain_v', 'suspension_n', 'substantially_adv',
    'specimen_n', 'so-as-to_conj', 'simultaneously_adv', 'simultaneous_adj', 'rule-out_phr', 'rudimentary_adj', 'result-from_prep', 'restrict_v',
    'respiration_term', 'quantity_n', 'precisely_adv', 'phase-out_phr', 'modify_v', 'look-into_phr', 'intensive_adj', 'integrate_v',
    'in-the-form-of_prep', 'in-contrast-to_prep', 'in-addition-to_prep', 'imply_v', 'frequently_adv', 'find-out_phr',
    // 31 Ara 08:08: sık kelimeler (sıklık sırasıyla)
    'feature_n', 'establish_v', 'encounter_v', 'deviation_n', 'derive_v', 'cope-with_phr', 'consistent_adj', 'challenge_n',
    'biodiversity_term', 'associate_v', 'assemble_v', 'approximately_adv', 'apparent_adj', 'along-with_prep', 'adequate_adj', 'with-the-exception-of_prep',
    'voltage_term', 'trend_n', 'take-up_phr', 'take-place_phr', 'run-out-of_phr', 'robust_adj', 'result-in_prep', 'resilient_adj',
    'profound_adj', 'point-out_phr', 'numerous_adj', 'moderate_adj', 'maintain_v', 'lethal_adj',
    // 31 Ara 09:08: sık kelimeler (sıklık sırasıyla)
    'in-the-vicinity-of_prep', 'immense_adj', 'hence_conj', 'govern_v', 'forecast_v', 'dominant_adj', 'crucial_adj', 'consecutive_adj',
    'compose_v', 'comparatively_adv', 'be-exposed-to_prep', 'adjust_v', 'wipe-out_phr', 'whereby_conj', 'vital_adj', 'validate_v',
    'vague_adj', 'utilise_v', 'unprecedented_adj', 'unique_adj', 'uniform_adj', 'undergo_v', 'ultimately_adv', 'ultimate_adj',
    'turn-into_phr', 'tremendous_adj', 'thrive_v', 'take-into-account_phr', 'sustainable_adj', 'surpass_v',
    // 31 Ara 10:08: sık kelimeler (sıra: kalan resimsizler)
    'substitute_v', 'subsequently_adv', 'subsequent_adj', 'stand-for_phr', 'sophisticated_adj', 'set-up_phr', 'seldom_adv', 'scope_n',
    'relevant_adj', 'recession_n', 'ratio_n', 'quantify_v', 'put-forward_phr', 'provoke_v', 'procedure_n', 'primitive_adj',
    'primarily_adv', 'prevalent_adj', 'presume_v', 'presumably_adv', 'predominantly_adv', 'predominant_adj', 'potentially_adv', 'plausible_adj',
    'permit_v', 'parameter_n', 'outcome_n', 'optimal_adj', 'on-the-contrary_conj', 'objective_n',
    // 31 Ara 11:08: kalan resimsizler (soru bankasında sıklık 0)
    'novel_adj', 'nonetheless_conj', 'necessitate_v', 'marginal_adj', 'malignant_adj', 'make-up_phr', 'lead-to_prep', 'lay-out_phr',
    'keep-up-with_phr', 'intrinsic_adj', 'insufficient_adj', 'innovative_adj', 'initiate_v', 'inherent_adj', 'inevitably_adv', 'indispensable_adj',
    'indeed_conj', 'incorporate_v', 'in-fact_conj', 'in-accordance-with_prep', 'implicit_adj', 'implementation_n', 'implement_v', 'impede_v',
    'homogeneous_adj', 'heterogeneous_adj', 'hasten_v', 'harness_v', 'hamper_v', 'go-through_phr',
    // 31 Ara 12:08: kalan resimsizler (soru bankasında sıklık 0)
    'given-that_conj', 'fundamental_adj', 'figure-out_phr', 'feasible_adj', 'fatal_adj', 'facilitate_v', 'explicit_adj', 'exclusively_adv',
    'exacerbate_v', 'evaluate_v', 'eradicate_v', 'equivalent_adj', 'entail_v', 'ensure_v', 'enhance_v', 'endure_v',
    'employ_v', 'dynamic_adj', 'distinctive_adj', 'differentiate_v', 'differ-from_prep', 'die-out_phr', 'diagnose_term', 'devise_v',
    'detrimental_adj', 'demonstrate_v', 'define_v', 'deduce_v', 'deal-with_phr', 'cut-down-on_phr',
    // 31 Ara 13:08: kalan resimsizler (soru bankasında sıklık 0)
    'crude_adj', 'criterion_n', 'correlate_v', 'controversial_adj', 'contrary_adj', 'contradict_v', 'contamination_n', 'constrain_v',
    'constitute_v', 'constituent_n', 'constantly_adv', 'consist-of_prep', 'conducive_adj', 'comprise_v', 'comprehensive_adj', 'compatible_adj',
    'compared-to_prep', 'come-up-with_phr', 'classify_v', 'chronic_adj', 'cease_v', 'bring-down_phr', 'bring-about_phr', 'benign_adj',
    'be-susceptible-to_prep', 'be-subject-to_prep', 'be-similar-to_prep', 'be-responsible-for_prep', 'be-related-to_prep', 'be-prone-to_prep',
    // 31 Ara 14:08: son 16 resimsiz kelime (cause_n, measure_n, estimate_n, range_v ayrı iş: dosya adı çakışması)
    'be-composed-of_prep', 'be-capable-of_prep', 'be-associated-with_prep', 'attain_v', 'assumption_n', 'aspect_n', 'ascribe_v', 'ascertain_v',
    'apparently_adv', 'apparatus_n', 'anticipate_v', 'analogous_adj', 'acute_adj', 'activate_v', 'accomplish_v', 'abundance_n',
    // 31 Ara 16:08: aynı yazılışın ikinci anlamları (dosya adı cause-n.svg gibi)
    'cause_n', 'measure_n', 'estimate_n', 'range_v'];
  var RESIMLI_SET = {}; RESIMLI.forEach(function (id) { if (!KONTROL_SET[id] && !PILOT_SET[id]) RESIMLI_SET[id] = 1; });
  // Kelime resminin dosya adı kimlikten gelir (so-that_conj → so-that.svg): boşluklu kelimelerde de geçerli bir ad olur.
  // Aynı yazılışın ikinci anlamı ayrı dosya alır (cause_n → cause-n.svg), yoksa fiil hâlinin resminin üstüne yazılırdı.
  var IKINCI_ANLAM = { cause_n: 1, measure_n: 1, estimate_n: 1, range_v: 1 };
  /* Eş yazımlı kelimeler (31 Ara): listedeki anlamı, aynı yazılan daha bilinen kelimeyle karışır. Kartta, Resimle öğren tanışmasında
     ve testlerin açıklamasında "Dikkat" notu çıkar. farkliSes: söylenişi de farklı; tarayıcının sesi kelimeyi tek başına öbür
     anlamın söylenişiyle okuyabildiği için Dinle-yaz, Sesli telaffuz ve Resimle öğren'in dinleme adımına girmez. */
  var ESYAZIM = {
    minute_adj: { not: 'Burada “dakika” değil, “çok küçük” anlamında. Söylenişi de farklı: sıfat may-NYUT (/maɪˈnjuːt/), dakika MİN-it (/ˈmɪnɪt/). Tarayıcının sesi tek kelimeyi dakika gibi okuyabilir.', farkliSes: true },
    novel_adj: { not: 'Burada “roman” değil, sıfat olarak “yeni, özgün” anlamında (a novel method: yeni bir yöntem). Söylenişi aynı.' }
  };
  function esyazimNot(w) {
    var e = w && ESYAZIM[w.id]; if (!e) return null;
    return h('div', { class: 'esyazim', role: 'note' }, h('b', null, 'Dikkat: '), e.not);
  }
  function sesUygun(w) { return !(ESYAZIM[w.id] && ESYAZIM[w.id].farkliSes); }
  function resimAd(w) { var b = w.id.replace(/_[a-z]+$/, ''); return IKINCI_ANLAM[w.id] ? b + '-' + w.id.slice(w.id.lastIndexOf('_') + 1) : b; }
  // RESIM_ETIKET başı (araclar/resim_etiket.py yazar, elle değiştirme)
  var RESIM_ETIKET = {
    "abrupt": "ani, birdenbire (≠ gradual)",
    "abruptly": "aniden, birdenbire",
    "absence": "yokluk, bulunmama (orada olmaması)",
    "abundance": "bolluk",
    "abundant": "bol, çok miktarda",
    "accomplish": "başarmak, tamamlamak",
    "according-to": "-e göre",
    "accordingly": "buna göre, buna uygun olarak",
    "account-for": "açıklamak; (oranı) oluşturmak",
    "accuracy": "doğruluk, isabet (gerçeğe yakınlık)",
    "accurate": "doğru, isabetli (tam hedefte)",
    "achieve": "başarmak, ulaşmak",
    "acid": "asit (pH değeri 7'den küçük)",
    "acquire": "edinmek, kazanmak",
    "activate": "etkinleştirmek, harekete geçirmek",
    "acute": "akut, ani ve şiddetli",
    "adapt": "uyum sağlamak",
    "adequate": "yeterli, uygun",
    "adjust": "ayarlamak, uyarlamak",
    "adopt": "benimsemek, uygulamaya koymak",
    "advantage": "avantaj, üstünlük",
    "adverse": "olumsuz, ters, zararlı",
    "affect": "etkilemek (bir şeyde değişiklik yapmak)",
    "aggravate": "ağırlaştırmak, kötüleştirmek",
    "alleviate": "hafifletmek, dindirmek",
    "allow": "izin vermek, olanak tanımak",
    "alloy": "alaşım (metallerin karışımı)",
    "along-with": "ile birlikte",
    "alter": "değiştirmek (biçimini başka yapmak)",
    "alternative": "seçenek, başka bir yol",
    "although": "-e rağmen, -dığı hâlde",
    "ambiguous": "belirsiz, iki anlamlı",
    "amount": "miktar (ne kadar olduğu)",
    "analogous": "benzer, karşılık gelen, analog",
    "analyse": "çözümlemek, analiz etmek",
    "anticipate": "öngörmek, beklemek",
    "apart-from": "-in dışında; -in yanı sıra",
    "apparatus": "düzenek, aparat, aygıt",
    "apparent": "belirgin, açık; görünürdeki",
    "apparently": "görünüşe göre, anlaşılan",
    "apply": "uygulamak; başvurmak",
    "approach": "yaklaşım (bir işe bakış ve yöntem)",
    "appropriate": "uygun, yerinde",
    "approximately": "yaklaşık olarak",
    "arid": "kurak, çorak",
    "arise": "ortaya çıkmak, doğmak (sorun)",
    "artificial": "yapay",
    "as-a-result": "sonuç olarak, bunun sonucunda",
    "as-long-as": "-dığı sürece",
    "as-soon-as": "-ir -mez",
    "as-well-as": "-in yanı sıra, ve de",
    "as": "-dıkça; -iken; -dığı için",
    "ascertain": "kesin olarak belirlemek, tespit etmek",
    "ascribe": "atfetmek, -e bağlamak",
    "aspect": "yön, boyut, görünüş",
    "assemble": "monte etmek, birleştirmek; toplanmak",
    "assess": "değerlendirmek, ölçmek",
    "associate": "ilişkilendirmek, bağdaştırmak",
    "assume": "varsaymak; üstlenmek",
    "assumption": "varsayım",
    "at-the-expense-of": "-in pahasına",
    "atmosphere": "atmosfer (gezegeni saran gaz örtüsü)",
    "attain": "ulaşmak, erişmek, elde etmek",
    "attribute": "(bir nedene) bağlamak, atfetmek",
    "bacterium": "bakteri (tek hücreli küçük canlı)",
    "barely": "ancak, zar zor, güçbela",
    "be-associated-with": "ile ilişkili olmak",
    "be-capable-of": "-ebilmek, -ebilecek güçte olmak",
    "be-composed-of": "-den oluşmak",
    "be-exposed-to": "-e maruz kalmak",
    "be-prone-to": "-e yatkın olmak",
    "be-related-to": "ile ilgili/ilişkili olmak",
    "be-responsible-for": "-den sorumlu olmak, -e neden olmak",
    "be-similar-to": "-e benzer olmak",
    "be-subject-to": "-e tabi olmak, -e maruz kalmak",
    "be-susceptible-to": "-e yatkın/duyarlı olmak",
    "because-of": "-den dolayı, yüzünden (+ isim)",
    "because": "çünkü, -dığı için",
    "beneficial": "yararlı, faydalı",
    "benign": "iyi huylu, zararsız (≠ malignant)",
    "besides": "ayrıca; -in yanı sıra",
    "biodiversity": "biyolojik çeşitlilik",
    "break-down": "ayrışmak, parçalanmak; bozulmak",
    "bring-about": "neden olmak, yol açmak",
    "bring-down": "düşürmek, azaltmak",
    "build-up": "birikmek; artırmak",
    "by-means-of": "aracılığıyla, yoluyla",
    "by-the-time": "-dığında (zaten), -e kadar",
    "capable": "-ebilecek güçte, yapabilen",
    "capacity": "kapasite (alabileceği en çok miktar)",
    "carry-out": "yürütmek, gerçekleştirmek",
    "cause-n": "neden, sebep (bir sonucun kaynağı)",
    "cause": "neden olmak (bir şeyi başlatmak)",
    "cease": "sona ermek, durmak",
    "cell": "hücre (canlı) · pil (elektrik)",
    "challenge": "zorluk, güçlük; meydan okuma",
    "characterise": "nitelendirmek, belirgin özelliği olmak",
    "chronic": "kronik, süreğen",
    "circuit": "devre (akımın döndüğü kapalı yol)",
    "classify": "sınıflandırmak",
    "climate": "iklim (uzun yıllar ortalama hava)",
    "collapse": "çökmek, yıkılmak",
    "combine": "birleştirmek (ikisini bir yapmak)",
    "come-up-with": "(fikir, çözüm) bulmak, ortaya atmak",
    "comparable": "karşılaştırılabilir, benzer (aşağı yukarı eş)",
    "comparatively": "nispeten, görece (-e göre)",
    "compared-to": "-e kıyasla, -e oranla",
    "compatible": "uyumlu, bağdaşır",
    "complex": "karmaşık",
    "component": "bileşen (bütünün bir parçası)",
    "compose": "oluşturmak; bestelemek",
    "compound": "bileşik (elementler bağlanır ≠ mixture)",
    "comprehensive": "kapsamlı, ayrıntılı",
    "comprise": "içermek, -den oluşmak",
    "concentrate": "yoğunlaşmak, bir yerde toplanmak",
    "conducive": "elverişli, yol açan",
    "confirm": "doğrulamak, teyit etmek",
    "consecutive": "art arda, ardışık",
    "consequence": "sonuç (çoğu kez olumsuz netice)",
    "consequently": "sonuç olarak",
    "conserve": "korumak, tasarruf etmek (boşa harcamamak)",
    "considerable": "hatırı sayılır, epey büyük",
    "considerably": "önemli ölçüde, epeyce (büyük fark)",
    "consist-of": "-den oluşmak",
    "consist": "oluşmak (-den): bütün, parçalardan oluşur",
    "consistent": "tutarlı, uyumlu; istikrarlı",
    "constant": "sabit, değişmeyen",
    "constantly": "sürekli, devamlı",
    "constituent": "bileşen, öğe",
    "constitute": "oluşturmak, teşkil etmek",
    "constrain": "kısıtlamak, sınırlamak",
    "consume": "tüketmek (kullanıp bitirmek)",
    "contaminate": "kirletmek, bulaştırmak",
    "contamination": "kirlenme, bulaşma",
    "continuously": "kesintisiz, sürekli",
    "contradict": "çelişmek, yalanlamak",
    "contrary": "aksi, zıt",
    "contribute-to": "-e katkıda bulunmak",
    "contribute": "katkıda bulunmak (bir paya katılmak)",
    "controversial": "tartışmalı",
    "conventional": "geleneksel, alışılagelmiş",
    "convert": "dönüştürmek (başka bir şeye çevirmek)",
    "cope-with": "başa çıkmak",
    "correlate": "ilişkili olmak, bağıntılı olmak",
    "criterion": "ölçüt (çoğ. criteria)",
    "crucial": "çok önemli, kritik, belirleyici",
    "crude": "ham, işlenmemiş; kaba",
    "current": "akım (elektrik yükünün akışı)",
    "cut-down-on": "azaltmak (tüketim)",
    "deal-with": "ele almak, uğraşmak, başa çıkmak",
    "deduce": "sonucuna varmak, çıkarsamak",
    "deficiency": "eksiklik, yetersizlik",
    "define": "tanımlamak",
    "degrade": "bozunmak, bozulmak (parçalanmak)",
    "delay": "geciktirmek, ertelemek",
    "deliberately": "kasıtlı olarak, bilerek",
    "demonstrate": "kanıtlamak, göstermek",
    "dense": "yoğun, sık (aynı yerde çok)",
    "depend-on": "-e bağlı olmak",
    "dependent": "bağımlı (başka bir şeye bağlı)",
    "deplete": "tüketmek (kaynağı azaltıp bitirmek)",
    "derive": "elde etmek, türetmek; kaynaklanmak",
    "despite": "-e rağmen (+ isim)",
    "detect": "tespit etmek (arayıp bulmak)",
    "determine": "belirlemek, saptamak (kesin olarak bulmak)",
    "detrimental": "zararlı, olumsuz etkili",
    "deviation": "sapma",
    "device": "cihaz, aygıt",
    "devise": "tasarlamak, geliştirmek, bulmak",
    "diagnose": "teşhis etmek, tanı koymak",
    "die-out": "soyu tükenmek, yok olmak",
    "differ-from": "-den farklı olmak",
    "differentiate": "ayırt etmek; farklılaşmak",
    "dimension": "boyut",
    "discard": "atmak, ıskartaya çıkarmak",
    "dispose": "elden çıkarmak, atmak",
    "distinct": "belirgin, ayrı, farklı",
    "distinctive": "ayırt edici, kendine özgü",
    "distinguish": "ayırt etmek (iki şeyin farkını görmek)",
    "distribute": "dağıtmak, yaymak",
    "diverse": "çeşitli, farklı farklı",
    "diversity": "çeşitlilik",
    "dominant": "baskın, egemen",
    "dramatically": "çarpıcı biçimde, büyük ölçüde",
    "drawback": "dezavantaj, sakınca (olumsuz yan)",
    "drought": "kuraklık",
    "due-to": "-den dolayı, nedeniyle (+ isim)",
    "durable": "dayanıklı, uzun ömürlü",
    "dynamic": "dinamik, sürekli değişen",
    "ecosystem": "ekosistem (canlılar ve çevreleri)",
    "effect": "etki, sonuç (bir şeyin yol açtığı değişiklik)",
    "effective": "etkili (işe yarayan)",
    "efficiency": "verim, verimlilik",
    "efficient": "verimli (az kayıpla çok iş)",
    "either-x-or": "ya ... ya da ...",
    "element": "element (tek tür atom)",
    "eliminate": "ortadan kaldırmak (tamamen yok etmek)",
    "emerge": "ortaya çıkmak, belirmek",
    "emission": "salım, emisyon (havaya verilen)",
    "employ": "kullanmak, yararlanmak; istihdam etmek",
    "enable": "olanak sağlamak, mümkün kılmak",
    "encounter": "karşılaşmak",
    "endure": "dayanmak, katlanmak; sürmek",
    "enhance": "artırmak, geliştirmek, iyileştirmek",
    "ensure": "sağlamak, garanti etmek",
    "entail": "gerektirmek, beraberinde getirmek",
    "entirely": "tamamen, bütünüyle",
    "enzyme": "enzim (tepkimeyi hızlandıran protein)",
    "equipment": "ekipman, donanım (sayılamaz)",
    "equivalent": "eşdeğer, denk",
    "eradicate": "kökünü kazımak, tamamen yok etmek",
    "erode": "aşınmak; aşındırmak",
    "essential": "temel, zorunlu (olmazsa olmaz)",
    "establish": "kurmak; saptamak, kanıtlamak",
    "estimate-n": "tahmin (yaklaşık sayı)",
    "estimate": "tahmin etmek, kestirmek",
    "evaluate": "değerlendirmek",
    "even-if": "-se bile",
    "even-though": "-dığı hâlde (vurgulu)",
    "eventually": "sonunda, eninde sonunda",
    "evidence": "kanıt (doğruluğu gösteren şey)",
    "evident": "açık, belli, apaçık",
    "evolve": "evrimleşmek (nesiller boyu yavaşça değişmek)",
    "exacerbate": "kötüleştirmek, şiddetlendirmek",
    "examine": "incelemek",
    "exceed": "aşmak (sınırın ötesine geçmek)",
    "exception": "istisna",
    "excessive": "aşırı, fazla (gerekenden çok)",
    "exclusively": "yalnızca, sadece",
    "exhaust": "tüketmek, bitirmek (hepsini)",
    "explicit": "açık, net, açıkça ifade edilmiş",
    "exploit": "yararlanmak, işletmek; sömürmek",
    "explore": "keşfetmek, araştırmak",
    "expose": "maruz bırakmak (bir etkiye açık bırakmak)",
    "extend": "uzatmak, genişletmek (daha uzun yapmak)",
    "extensive": "kapsamlı, geniş",
    "extent": "ölçü, kapsam, derece",
    "extinct": "soyu tükenmiş (hiç kalmamış)",
    "facilitate": "kolaylaştırmak",
    "factor": "etken (sonucu belirleyen şeylerden biri)",
    "fatal": "ölümcül; çok vahim",
    "favourable": "uygun, elverişli, olumlu (koşullar)",
    "feasible": "uygulanabilir, yapılabilir",
    "feature": "özellik, nitelik",
    "fertile": "verimli (bol ürün veren toprak)",
    "figure-out": "anlamak, çözmek, bulmak",
    "find-out": "öğrenmek, ortaya çıkarmak",
    "finding": "bulgu (araştırmanın ortaya çıkardığı)",
    "flexible": "esnek",
    "flourish": "gelişmek, serpilmek",
    "for-example": "örneğin (bir örnek verir)",
    "for-instance": "örneğin, mesela",
    "forecast": "tahmin etmek (hava, eğilim)",
    "fossil-fuel": "fosil yakıt",
    "fragile": "kırılgan, narin",
    "fragment": "parça, kırıntı (kırılan bir bütünden)",
    "frequency": "sıklık; frekans (saniyede kaç kez)",
    "frequently": "sık sık",
    "function": "işlev, görev",
    "fundamental": "temel, esaslı",
    "furthermore": "ayrıca, bunun yanı sıra",
    "gene": "gen (DNA'nın kalıtım bilgisi taşıyan parçası)",
    "generate": "üretmek (enerji, ısı vb. oluşturmak)",
    "give-off": "yaymak, çıkarmak (ısı, koku, gaz)",
    "give-rise-to": "-e yol açmak, -e neden olmak",
    "given-that": "-dığı düşünülürse, -dığına göre",
    "glacier": "buzul (yavaşça akan dev buz kütlesi)",
    "go-through": "incelemek, gözden geçirmek; geçirmek",
    "govern": "yönetmek, belirlemek",
    "gradual": "kademeli, yavaş yavaş (≠ abrupt)",
    "gradually": "giderek, yavaş yavaş",
    "greenhouse-gas": "sera gazı",
    "habitat": "yaşam alanı (canlının doğal evi)",
    "hamper": "engellemek, zorlaştırmak",
    "hardly": "neredeyse hiç, güçlükle",
    "harmful": "zararlı (zarar veren)",
    "harness": "(doğal güçten) yararlanmak",
    "hasten": "hızlandırmak, çabuklaştırmak",
    "hazard": "tehlike, risk",
    "hazardous": "tehlikeli, riskli",
    "hence": "bu nedenle, bundan dolayı",
    "heterogeneous": "heterojen, ayrışık, karışık",
    "hinder": "engellemek, sekteye uğratmak",
    "homogeneous": "türdeş, homojen",
    "humid": "nemli (havada çok su olan)",
    "hypothesis": "hipotez, varsayım (sınanacak tahmin)",
    "ideal": "ideal, mükemmel",
    "identical": "aynı, özdeş",
    "identify": "belirlemek, teşhis etmek (hangisi olduğunu)",
    "illustrate": "örneklemek, göstermek, açıklamak",
    "immense": "engin, muazzam (çok büyük)",
    "immune-system": "bağışıklık sistemi",
    "immune": "bağışık (hastalıktan etkilenmeyen)",
    "impact": "çarpma; güçlü etki",
    "impede": "engellemek, yavaşlatmak",
    "implement": "uygulamak, hayata geçirmek",
    "implementation": "uygulama, hayata geçirme",
    "implicit": "örtük, üstü kapalı, dolaylı",
    "imply": "ima etmek, anlamına gelmek",
    "improve": "geliştirmek, iyileştirmek",
    "in-accordance-with": "-e uygun olarak, uyarınca",
    "in-addition-to": "-e ek olarak",
    "in-addition": "buna ek olarak, ayrıca",
    "in-case": "ihtimaline karşı, belki diye",
    "in-contrast-to": "-in aksine, -e karşın",
    "in-contrast": "buna karşın, aksine",
    "in-fact": "aslında, gerçekte",
    "in-favour-of": "-in lehine, -den yana",
    "in-order-to": "-mek için (amaç)",
    "in-other-words": "başka bir deyişle",
    "in-response-to": "-e tepki olarak, -e yanıt olarak",
    "in-spite-of": "-e rağmen (+ isim)",
    "in-terms-of": "bakımından, açısından",
    "in-the-absence-of": "-in yokluğunda",
    "in-the-form-of": "biçiminde, şeklinde",
    "in-the-vicinity-of": "-in yakınında, civarında",
    "inadvertently": "istemeden, farkında olmadan",
    "incorporate": "katmak, içermek, bünyesine almak",
    "increase": "artmak, artırmak (daha çok ≠ decrease)",
    "increasingly": "giderek artan biçimde",
    "indeed": "gerçekten, hatta",
    "indicate": "göstermek, işaret etmek",
    "indispensable": "vazgeçilmez",
    "induce": "neden olmak, tetiklemek",
    "inevitable": "kaçınılmaz",
    "inevitably": "kaçınılmaz olarak",
    "infection": "enfeksiyon (mikrop bulaşıp çoğalır)",
    "infer": "sonuç çıkarmak (ipucundan anlamak)",
    "influence": "etkilemek",
    "inherent": "doğasında olan, yapısal, içkin",
    "inherit": "kalıtımla almak, miras almak",
    "inhibit": "engellemek, baskılamak, ketlemek",
    "initial": "ilk, başlangıçtaki",
    "initially": "başlangıçta",
    "initiate": "başlatmak",
    "innovative": "yenilikçi",
    "instead": "onun yerine, bunun yerine",
    "instrument": "alet, araç; enstrüman",
    "insufficient": "yetersiz",
    "integrate": "bütünleştirmek",
    "intense": "yoğun, şiddetli",
    "intensive": "yoğun, kapsamlı",
    "interact": "etkileşmek",
    "intrinsic": "içsel, özünde olan",
    "investigate": "araştırmak, soruşturmak",
    "involve": "içermek, gerektirmek; dahil etmek",
    "isolate": "ayırmak, yalıtmak, izole etmek",
    "keep-up-with": "ayak uydurmak, yetişmek",
    "lack": "eksiklik, yokluk",
    "largely": "büyük ölçüde, çoğunlukla",
    "lay-out": "düzenlemek, yerleştirmek",
    "lead-to": "-e yol açmak",
    "lethal": "öldürücü",
    "likewise": "aynı şekilde, benzer biçimde",
    "limit": "sınırlamak (belli bir miktarda tutmak)",
    "limitation": "sınırlama, kısıt; eksiklik",
    "look-into": "araştırmak, incelemek",
    "magnitude": "büyüklük, şiddet (ne kadar büyük)",
    "mainly": "başlıca, çoğunlukla (büyük kısmı)",
    "maintain": "korumak, sürdürmek; ileri sürmek",
    "make-up": "oluşturmak, meydana getirmek",
    "malignant": "kötü huylu (tümör)",
    "marginal": "çok küçük, marjinal, sınırda",
    "markedly": "belirgin biçimde",
    "measure-n": "önlem, tedbir (çoğu kez: measures)",
    "measure": "ölçmek (ne kadar olduğunu bulmak)",
    "mechanism": "mekanizma, işleyiş (nasıl çalıştığı)",
    "membrane": "zar (hücreyi saran ince katman)",
    "merely": "sadece, yalnızca (o kadar)",
    "metabolism": "metabolizma",
    "method": "yöntem (bir işi yapma yolu)",
    "microscopic": "mikroskobik (gözle görülmeyecek kadar küçük)",
    "mild": "hafif, ılımlı, ılık",
    "minuscule": "minicik, son derece küçük",
    "minute": "çok küçük, ufacık (dakika değil)",
    "mitigate": "hafifletmek, etkisini azaltmak",
    "moderate": "ılımlı, orta (düzey)",
    "modify": "değiştirmek, uyarlamak",
    "molecule": "molekül (birbirine bağlı atomlar)",
    "monitor": "izlemek, takip etmek",
    "moreover": "üstelik, ayrıca",
    "mutation": "mutasyon, değişinim (DNA değişir)",
    "namely": "yani, şöyle ki",
    "nearly": "neredeyse (tam değil, çok yakın)",
    "necessitate": "zorunlu kılmak, gerektirmek",
    "negligible": "göz ardı edilebilir, önemsiz",
    "neither-x-nor": "ne ... ne ...",
    "nonetheless": "yine de, buna karşın",
    "not-only-x-but-also": "yalnızca ... değil, aynı zamanda ...",
    "novel": "yeni, özgün, alışılmamış",
    "numerous": "çok sayıda",
    "nutrient": "besin maddesi (canlıyı besleyen)",
    "objective": "amaç, hedef",
    "observe": "gözlemlemek (dikkatle izlemek)",
    "obstacle": "engel",
    "obtain": "elde etmek, edinmek",
    "obvious": "apaçık, belli",
    "occasionally": "ara sıra, zaman zaman",
    "on-behalf-of": "adına",
    "on-the-contrary": "tam tersine, aksine",
    "on-the-other-hand": "öte yandan, diğer taraftan",
    "once": "-ince, -ir -mez",
    "opaque": "ışık geçirmez, opak",
    "optimal": "en uygun, en iyi",
    "organism": "organizma (canlı varlık)",
    "origin": "köken, kaynak (başladığı yer)",
    "originally": "aslen, başlangıçta",
    "originate": "kaynaklanmak, ilk olarak buradan başlamak",
    "otherwise": "aksi takdirde, yoksa",
    "outcome": "sonuç, netice",
    "owing-to": "nedeniyle, yüzünden (+ isim)",
    "parameter": "parametre, değişken, sınır",
    "partially": "kısmen, bir ölçüde",
    "particle": "parçacık, tanecik (çok küçük parça)",
    "partly": "kısmen (bir kısmı, hepsi değil)",
    "pathogen": "patojen (hastalık yapan mikrop)",
    "pattern": "örüntü (tekrar eden düzen)",
    "permanent": "kalıcı, sürekli (geçmeyen)",
    "permit": "izin vermek",
    "persist": "sürmek, devam etmek",
    "phase-out": "aşamalı olarak kaldırmak",
    "phenomenon": "olgu, doğa olayı (fenomen)",
    "plausible": "akla yatkın, makul",
    "point-out": "belirtmek, dikkat çekmek",
    "pollution": "kirlilik (havaya, suya zararlı madde)",
    "porous": "gözenekli (küçük deliklerle dolu)",
    "postpone": "ertelemek (daha sonraya bırakmak)",
    "potential": "olası, potansiyel",
    "potentially": "potansiyel olarak, olası biçimde",
    "precaution": "önlem, tedbir",
    "precise": "kesin, tam, hassas",
    "precisely": "tam olarak, kesin olarak",
    "predator": "yırtıcı, avcı hayvan",
    "predict": "öngörmek (önceden tahmin etmek)",
    "prediction": "öngörü, tahmin",
    "predominant": "baskın, ağır basan",
    "predominantly": "ağırlıklı olarak, çoğunlukla",
    "preliminary": "ön, hazırlık niteliğinde",
    "presence": "varlık, bulunma (orada olması)",
    "preserve": "korumak, muhafaza etmek",
    "pressure": "basınç (bir yüzeye bastıran kuvvet)",
    "presumably": "muhtemelen, tahminen",
    "presume": "varsaymak, tahmin etmek",
    "prevalent": "yaygın (çoğunda görülen)",
    "prevent": "önlemek (olmadan önce durdurmak)",
    "previous": "önceki (bundan önce gelen)",
    "previously": "daha önce, önceden",
    "primarily": "başlıca, öncelikle",
    "primary": "birincil, temel, asıl",
    "primitive": "ilkel",
    "principal": "başlıca, temel, asıl",
    "prior-to": "-den önce",
    "prior": "önceki",
    "procedure": "prosedür, işlem, yöntem",
    "process": "süreç (adım adım ilerleyen olaylar)",
    "produce": "üretmek (yeni bir şey ortaya çıkarmak)",
    "profound": "derin, köklü, büyük (etki)",
    "prolong": "uzatmak (süre)",
    "prone": "eğilimli, yatkın (kötü bir şeye)",
    "property": "özellik (madde); mülk",
    "proportion": "oran, pay (bütüne göre)",
    "protect": "korumak (zarardan uzak tutmak)",
    "protein": "protein (katlanmış amino asit zinciri)",
    "provided-that": "-mek şartıyla, -dığı takdirde",
    "provoke": "kışkırtmak, yol açmak",
    "purify": "arıtmak, saflaştırmak",
    "purpose": "amaç (ulaşılmak istenen şey)",
    "put-forward": "ileri sürmek, önermek",
    "quantify": "nicelleştirmek, sayıyla ifade etmek",
    "quantity": "miktar, nicelik",
    "range-v": "değişmek, arasında olmak",
    "range": "aralık (en azdan en çoğa)",
    "rapid": "hızlı, çabuk (kısa sürede)",
    "rapidly": "hızla, çabucak",
    "rare": "nadir (çok az görülen, seyrek)",
    "rarely": "nadiren (çok seyrek)",
    "rate": "oran, hız (birim zamanda ne kadar)",
    "rather-than": "-mektense, yerine",
    "ratio": "oran",
    "react": "tepkimeye girmek (yeni madde oluşur)",
    "readily": "kolayca, hemen",
    "recession": "durgunluk; geri çekilme (buzul)",
    "recover": "iyileşmek, toparlanmak; geri kazanmak",
    "recycle": "geri dönüştürmek",
    "reduce": "azaltmak (daha az yapmak ≠ increase)",
    "refer-to": "-e atıfta bulunmak, -i ifade etmek",
    "refute": "çürütmek (yanlış olduğunu kanıtlamak)",
    "regardless-of": "-e bakılmaksızın",
    "regulate": "düzenlemek, denetlemek",
    "relatively": "görece, nispeten (başkasına göre)",
    "relevant": "ilgili, konuyla bağlantılı",
    "reliable": "güvenilir (hep doğru çalışan)",
    "reluctant": "isteksiz, gönülsüz",
    "rely-on": "-e güvenmek, -e dayanmak",
    "remarkable": "dikkate değer, olağanüstü",
    "remove": "çıkarmak, kaldırmak (yerinden almak)",
    "renewable": "yenilenebilir (bitmeyen, kendini yenileyen)",
    "replace": "yerini almak, değiştirmek",
    "require": "gerektirmek (olmadan olmaz)",
    "resemble": "benzemek (birbirine benzer olmak)",
    "resilient": "esnek ve dayanıklı, çabuk toparlanan",
    "resist": "direnmek, dayanmak (karşı koymak)",
    "resistant": "dirençli, dayanıklı (kolay etkilenmez)",
    "respiration": "solunum",
    "respond": "tepki vermek, yanıt vermek",
    "restore": "onarmak, eski hâline getirmek",
    "restrict": "kısıtlamak, sınırlamak",
    "result-from": "-den kaynaklanmak",
    "result-in": "-e yol açmak, ile sonuçlanmak",
    "reveal": "ortaya çıkarmak (gizliyi göstermek)",
    "rigid": "katı, sert, esnemez",
    "risk": "risk, tehlike (kötü olma olasılığı)",
    "robust": "sağlam, güçlü, dayanıklı",
    "role": "rol, görev (bütün içindeki işi)",
    "roughly": "kabaca, aşağı yukarı",
    "rudimentary": "temel, ilkel, gelişmemiş",
    "rule-out": "olasılık dışı bırakmak",
    "run-out-of": "tükenmek, -i bitmek",
    "sample": "örnek, numune (bütünden alınan parça)",
    "scale": "ölçek, boyut; terazi",
    "scarce": "kıt, az bulunan (ihtiyaca yetmez)",
    "scarcely": "neredeyse hiç, ancak",
    "scarcity": "kıtlık",
    "scope": "kapsam, alan",
    "seldom": "nadiren, seyrek olarak",
    "separate": "ayırmak (karışık olanı bölmek)",
    "set-up": "kurmak",
    "severe": "şiddetli, ciddi, ağır",
    "shortage": "eksiklik, kıtlık",
    "significant": "önemli, kayda değer; anlamlı (fark)",
    "significantly": "önemli ölçüde, kayda değer biçimde",
    "similarly": "benzer şekilde",
    "simultaneous": "eşzamanlı",
    "simultaneously": "aynı anda, eşzamanlı olarak",
    "since": "-den beri; -dığı için",
    "slightly": "biraz, hafifçe (küçük fark)",
    "so-as-to": "-mek amacıyla, -mek için",
    "so-that": "-sın diye, -mesi için (amaç)",
    "so-x-that": "o kadar ... ki",
    "solely": "yalnızca, sadece (başka hiçbiri değil)",
    "soluble": "çözünür (sıvıda eriyebilen)",
    "solution": "çözüm; çözelti (sıvıda erimiş karışım)",
    "solvent": "çözücü (içinde başka maddeyi eriten)",
    "sophisticated": "gelişmiş, karmaşık, ileri düzey",
    "source": "kaynak (bir şeyin çıktığı yer)",
    "species": "tür (aynı özellikteki canlılar)",
    "specimen": "numune, örnek (canlı/doku)",
    "spread": "yayılmak (bir yerden çevreye geçmek)",
    "stable": "kararlı, dengeli, istikrarlı",
    "stand-for": "-in kısaltması olmak, temsil etmek",
    "steadily": "istikrarlı biçimde, düzenli olarak",
    "steady": "sabit, düzenli (değişmeden sürer)",
    "stem": "kaynaklanmak, ileri gelmek",
    "stimulate": "uyarmak, teşvik etmek",
    "store": "depolamak, saklamak",
    "structure": "yapı (parçaların düzenlenişi)",
    "subsequent": "sonraki, ardından gelen",
    "subsequently": "daha sonra, ardından",
    "substantial": "önemli, büyük, kayda değer",
    "substantially": "büyük ölçüde",
    "substitute": "yerine koymak, ikame etmek",
    "such-as": "gibi (örnek sayarken)",
    "sufficient": "yeterli",
    "suitable": "uygun, elverişli (işe uyan)",
    "support": "desteklemek",
    "suppress": "bastırmak, baskılamak",
    "surpass": "geçmek, aşmak, üstün gelmek",
    "survive": "hayatta kalmak (zor durumu atlatmak)",
    "susceptible": "yatkın, duyarlı, kolay etkilenen",
    "suspension": "süspansiyon; askıya alma",
    "sustain": "sürdürmek, devam ettirmek",
    "sustainable": "sürdürülebilir",
    "symptom": "belirti",
    "synthesise": "sentezlemek, birleştirerek oluşturmak",
    "synthetic": "sentetik, yapay (insan yapımı)",
    "take-into-account": "hesaba katmak, göz önüne almak",
    "take-place": "gerçekleşmek, meydana gelmek",
    "take-up": "(yer) kaplamak; (su) almak; başlamak",
    "technique": "teknik, yöntem",
    "temporary": "geçici",
    "tendency": "eğilim",
    "thorough": "titiz, ayrıntılı, eksiksiz",
    "threat": "tehdit (gelebilecek tehlike)",
    "thrive": "gelişmek, serpilmek, iyi yetişmek",
    "throughout": "boyunca, her yerinde",
    "tissue": "doku (birlikte çalışan hücreler)",
    "tolerate": "katlanmak, dayanmak",
    "toxic": "zehirli, toksik",
    "trait": "özellik (kalıtsal), nitelik",
    "transform": "dönüştürmek, biçimini değiştirmek",
    "transient": "geçici, kısa süreli",
    "transmit": "iletmek, aktarmak (birinden ötekine)",
    "transparent": "saydam (ışığı geçiren); şeffaf",
    "tremendous": "muazzam, çok büyük",
    "trend": "eğilim, gidiş",
    "trigger": "tetiklemek, başlatmak",
    "turn-into": "-e dönüşmek",
    "ultimate": "nihai, en son; temel",
    "ultimately": "nihayetinde, sonuçta",
    "undergo": "geçirmek (değişim, işlem)",
    "uniform": "tekdüze, her yerde aynı",
    "unique": "benzersiz, eşsiz; -e özgü",
    "unless": "-medikçe, -mezse (olmazsa)",
    "unprecedented": "benzeri görülmemiş, emsalsiz",
    "until": "-e kadar, -ene dek",
    "utilise": "kullanmak, yararlanmak",
    "vaccine": "aşı (hastalığa karşı korur)",
    "vague": "belirsiz, bulanık, muğlak",
    "valid": "geçerli",
    "validate": "geçerliliğini doğrulamak",
    "variable": "değişken",
    "variety": "çeşitlilik (birçok farklı tür)",
    "vary": "değişmek, farklılık göstermek",
    "vast": "çok geniş, uçsuz bucaksız",
    "verify": "doğrulamak, sağlamasını yapmak",
    "via": "yoluyla, üzerinden",
    "viable": "uygulanabilir; yaşayabilir",
    "virtually": "neredeyse, hemen hemen",
    "virus": "virüs (hücreye girip orada çoğalır)",
    "vital": "hayati, çok önemli",
    "volatile": "uçucu; değişken, istikrarsız",
    "voltage": "gerilim, voltaj",
    "vulnerable": "savunmasız, zarara açık",
    "whereby": "ki onunla, -dığı (yöntem, süreç)",
    "whether": "-ip -mediği (olup olmadığı)",
    "while": "-iken; oysa",
    "widespread": "yaygın (geniş alana yayılmış)",
    "wipe-out": "yok etmek, silip süpürmek",
    "with-regard-to": "ile ilgili olarak, bakımından",
    "with-the-exception-of": "dışında, hariç",
    "withstand": "dayanmak (zarar görmeden katlanmak)",
    "yet": "ama, yine de; henüz",
    "yield": "vermek, sağlamak, üretmek"
  };
  // RESIM_ETIKET sonu
  // Resmin altında görünen Türkçe etiket, img alt metni olur (ekran okuyucu resmin ne gösterdiğini duyar).
  function resimEtiket(w) { return RESIM_ETIKET[resimAd(w)] || w.tr; }
  function resimAlt(w) { return 'Çizim: ' + resimEtiket(w); }
  // Kelimesi sorulan resimde alt metin İngilizce kelimeyi ele vermesin: etiket kelimeyi içeriyorsa genel metin.
  function soruResimAlt(w) {
    var e = resimEtiket(w).toLowerCase(), b = basKelime(w.w).toLowerCase();
    return e.indexOf(b) >= 0 ? 'Kelimesi sorulan çizim' : 'Kelimesi sorulan çizim: ' + resimEtiket(w);
  }

  var TUR_AD = { v: 'fiil', adj: 'sıfat', adv: 'zarf', n: 'isim', conj: 'bağlaç', prep: 'edat kalıbı', phr: 'deyimsel fiil', term: 'bilim terimi' };
  var KAT_AD = { fiil: 'Fiiller', sifat: 'Sıfatlar', isim: 'İsimler', zarf: 'Zarflar', baglac: 'Bağlaçlar', edat: 'Edat kalıpları', phrasal: 'Deyimsel fiiller', terim: 'Bilim terimleri' };

  // ---------- Veri ----------
  var WORDS = [], BY_ID = {}, ROOTS = [], BY_W = {};
  var ID_RE = /^[a-z0-9-]{1,60}_[a-z]{1,5}$/;
  function strDizi(a, max) { return Array.isArray(a) ? a.filter(function (x) { return typeof x === 'string' && x.length <= 200; }).slice(0, max || 20) : []; }
  function aralik(a) { return Array.isArray(a) && a.length === 2 && a.every(function (x) { return Number.isInteger(x) && x >= 0; }) && a[0] < a[1] ? a : null; }
  function kelimeTemizle(x) {
    if (!x || typeof x !== 'object') return null;
    if (typeof x.id !== 'string' || !ID_RE.test(x.id)) return null;
    var str = ['w', 'pos', 'tr', 'ex', 'extr', 'root', 'col', 'cat'];
    for (var i = 0; i < str.length; i++) if (typeof x[str[i]] !== 'string' || x[str[i]].length > 600) return null;
    if (!x.w || !x.tr || !TUR_AD[x.pos] || !KAT_AD[x.cat]) return null;
    var w = { id: x.id, w: x.w, pos: x.pos, tr: x.tr, ex: x.ex, extr: x.extr, root: x.root, col: x.col, cat: x.cat,
      syn: strDizi(x.syn), fam: strDizi(x.fam), conf: strDizi(x.conf), p: Number.isInteger(x.p) ? x.p : 2 };
    if (typeof x.tk === 'string' && x.tk.length < 300) w.tk = x.tk;
    if (x.ff === 1) w.ff = 1;
    var g = aralik(x.gap); if (g && g[1] <= w.ex.length) w.gap = g;
    var pg = aralik(x.pg); if (pg && pg[1] <= w.ex.length) w.pg = pg;
    if (x.pa) w.pa = strDizi(x.pa, 5);
    if (x.fn) w.fn = strDizi(x.fn, 5);
    if (x.yanlis) w.yanlis = strDizi(x.yanlis, 20);
    return w;
  }
  function veriKur(kelimeler, kokler) {
    WORDS = []; BY_ID = {}; BY_W = {};
    (Array.isArray(kelimeler) ? kelimeler : []).forEach(function (x, i) {
      var w = kelimeTemizle(x);
      if (!w || BY_ID[w.id]) return;
      w.sira = i;
      WORDS.push(w); BY_ID[w.id] = w;
      (BY_W[kucuk(w.w)] = BY_W[kucuk(w.w)] || []).push(w);
    });
    ROOTS = (Array.isArray(kokler) ? kokler : []).filter(function (r) {
      return r && typeof r.a === 'string' && typeof r.m === 'string' && typeof r.t === 'string';
    }).map(function (r) { return { a: r.a, t: r.t, m: r.m, ex: strDizi(r.ex, 10) }; });
    ILISKI = {};
  }

  // İki kelime birbirine çok yakın mı? (aynı yeni gruba konmaz, testte çeldirici olmaz)
  var ILISKI = {};
  function basKelime(s) { return kucuk(String(s).split(' (')[0].trim()); }
  function belirtecler(w) {
    if (ILISKI[w.id]) return ILISKI[w.id];
    var s = {};
    s[kucuk(w.w)] = 1;
    w.syn.forEach(function (x) { s[basKelime(x)] = 1; });
    w.conf.forEach(function (x) { s[basKelime(x)] = 1; });
    w.fam.forEach(function (x) { s[basKelime(x)] = 1; });
    var ilkAnlam = kucuk(w.tr.split(/[,;(]/)[0].trim());
    ILISKI[w.id] = { s: s, a: ilkAnlam };
    return ILISKI[w.id];
  }
  function yakin(a, b) {
    if (a.id === b.id) return true;
    var A = belirtecler(a), B = belirtecler(b);
    if (A.a && A.a === B.a) return true;
    for (var k in A.s) if (B.s[k]) return true;
    return false;
  }

  // ---------- Kayıt durumu ----------
  var ANAHTAR = 'yfk-v1';
  var VARSAYILAN = { newPerDay: 15, retention: 0.9, firstNextDay: true, eveningHint: true, pilot: true, kelimeResim: true,
    reviewOnly: true, sentencePrompt: true, yazarak: true, voice: 'en-GB', tema: 'sistem' };
  /* Görünüm (31 Ara): 'sistem' cihazın açık/koyu ayarını izler. Seçim yalnız bu tarayıcıda (ayarlar yedeğe girmez). */
  var TEMALAR = ['sistem', 'acik', 'koyu'];
  function koyuMu() {
    var t = state && state.settings && state.settings.tema;
    if (t === 'koyu') return true;
    if (t === 'acik') return false;
    try { return !!(window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches); } catch (e) { return false; }
  }
  function temaUygula() {
    var t = (state && state.settings && TEMALAR.indexOf(state.settings.tema) >= 0) ? state.settings.tema : 'sistem';
    document.documentElement.setAttribute('data-tema', t);
    var m = document.querySelector('meta[name="theme-color"]');
    if (m) m.setAttribute('content', koyuMu() ? '#2563eb' : '#1D4ED8');
  }
  var GMIN = 15000, GMAX = 80000; // makul gün numarası aralığı (2011–2189)
  var state, F, depoYok = false, yuklemeRaporu = { atlanan: 0, bozuk: false };

  function yeniDurum() {
    return { v: 1, cards: {}, settings: Object.assign({}, VARSAYILAN), log: [], tests: [], daily: {}, exams: [], qw: [], done: {}, bavul: {} };
  }
  function tamsayi(x, lo, hi) { return Number.isInteger(x) && x >= lo && x <= hi; }
  function sayi(x, lo, hi) { return typeof x === 'number' && isFinite(x) && x >= lo && x <= hi; }

  function kartTemizle(r) {
    if (!r || typeof r !== 'object' || Array.isArray(r)) return null;
    if (!tamsayi(r.st, 1, 3) || !sayi(r.d, 1, 10) || !sayi(r.s, 0.001, 36500)) return null;
    if (!tamsayi(r.last, GMIN, GMAX) || !tamsayi(r.due, GMIN, GMAX) || !tamsayi(r.first, GMIN, GMAX)) return null;
    if (!tamsayi(r.reps, 1, 1e6) || !tamsayi(r.lapses, 0, 1e6)) return null;
    var k = { st: r.st, d: r.d, s: r.s, last: r.last, due: r.due, first: r.first, reps: r.reps, lapses: r.lapses };
    if (r.lz === 1) k.lz = 1;
    if (r.n !== undefined) { if (typeof r.n !== 'string' || r.n.length > 1000) return null; if (r.n) k.n = r.n; }
    if (r.ss !== undefined) {
      if (!Array.isArray(r.ss) || r.ss.length > 5 || !r.ss.every(function (x) { return typeof x === 'string' && x.length <= 300; })) return null;
      if (r.ss.length) k.ss = r.ss.slice();
    }
    return k;
  }
  function logTemizle(e) {
    return Array.isArray(e) && e.length === 5 && tamsayi(e[0], GMIN, GMAX) && typeof e[1] === 'string' && ID_RE.test(e[1]) &&
      tamsayi(e[2], 1, 4) && tamsayi(e[3], 0, 40000) && (e[4] === 'n' || e[4] === 'r' || e[4] === 'l') ? e.slice() : null;
  }
  function testTemizle(t) {
    return t && typeof t === 'object' && tamsayi(t.d, GMIN, GMAX) && typeof t.ty === 'string' && /^[a-z]{2,12}$/.test(t.ty) &&
      tamsayi(t.n, 1, 500) && tamsayi(t.ok, 0, t.n) ? { d: t.d, ty: t.ty, n: t.n, ok: t.ok } : null;
  }
  // Bitmiş deneme: { id, d: gün, sn: kullanılan saniye, cv: 80 harf (A-E ya da - boş) }
  function sinavTemizle(e) {
    return e && typeof e === 'object' && typeof e.id === 'string' && /^[a-z0-9]{1,8}$/.test(e.id) && tamsayi(e.d, GMIN, GMAX) &&
      tamsayi(e.sn, 0, 86400) && typeof e.cv === 'string' && /^[A-E-]{80}$/.test(e.cv) ? { id: e.id, d: e.d, sn: e.sn, cv: e.cv } : null;
  }
  // Yanlış yapılan deneme/alıştırma sorusu: "d1:23"
  function yanlisTemizle(x) { return typeof x === 'string' && /^[a-z0-9]{1,8}:[1-9][0-9]{0,2}$/.test(x) && parseInt(x.split(':')[1], 10) <= 999 ? x : null; }
  function ayarTemizle(s) {
    var o = Object.assign({}, VARSAYILAN);
    if (!s || typeof s !== 'object') return o;
    if (tamsayi(s.newPerDay, 0, 60)) o.newPerDay = s.newPerDay;
    if ([0.85, 0.9, 0.95].indexOf(s.retention) >= 0) o.retention = s.retention;
    ['firstNextDay', 'eveningHint', 'pilot', 'kelimeResim', 'reviewOnly', 'sentencePrompt', 'yazarak'].forEach(function (k) { if (typeof s[k] === 'boolean') o[k] = s[k]; });
    if (s.voice === 'en-GB' || s.voice === 'en-US') o.voice = s.voice;
    if (TEMALAR.indexOf(s.tema) >= 0) o.tema = s.tema;
    return o;
  }
  /* katı = true: tek bir bozuk parça bile varsa null döner (yedek yükleme).
     katı = false: bozuk parçaları atlar ve sayar (açılışta kayıt okuma). */
  function durumTemizle(obj, kati, rapor) {
    if (!obj || typeof obj !== 'object' || Array.isArray(obj)) return null;
    var d = yeniDurum(), hata = 0;
    var cards = obj.cards;
    if (cards !== undefined && (typeof cards !== 'object' || cards === null || Array.isArray(cards))) { if (kati) return null; cards = {}; hata++; }
    Object.keys(cards || {}).forEach(function (id) {
      var k = ID_RE.test(id) ? kartTemizle(cards[id]) : null;
      if (k) d.cards[id] = k; else hata++;
    });
    var arrs = [['log', logTemizle, 40000], ['tests', testTemizle, 2000], ['exams', sinavTemizle, 200], ['qw', yanlisTemizle, 1000]];
    arrs.forEach(function (a) {
      var v = obj[a[0]];
      if (v === undefined) return;
      if (!Array.isArray(v)) { hata++; return; }
      v.forEach(function (e) { var t = a[1](e); if (t) d[a[0]].push(t); else hata++; });
      d[a[0]] = d[a[0]].slice(-a[2]);
    });
    if (obj.daily !== undefined) {
      if (!obj.daily || typeof obj.daily !== 'object' || Array.isArray(obj.daily)) hata++;
      else Object.keys(obj.daily).forEach(function (k) {
        var g = Number(k), v = obj.daily[k];
        if (tamsayi(g, GMIN, GMAX) && v && typeof v === 'object' && tamsayi(v.n, 0, 10000) && tamsayi(v.r, 0, 100000)) { d.daily[g] = { n: v.n, r: v.r }; ['i', 'o', 'd', 'b'].forEach(function (f) { if (v[f] === 1) d.daily[g][f] = 1; }); }
        else hata++;
      });
    }
    if (obj.bavul && typeof obj.bavul === 'object' && !Array.isArray(obj.bavul)) Object.keys(obj.bavul).slice(0, 2000).forEach(function (k) {
      var x = obj.bavul[k];
      if (/^[a-z][a-z'’ .-]{0,40}$/.test(k) && x && typeof x.tr === 'string' && typeof x.c === 'string' && typeof x.ctr === 'string' && tamsayi(x.d, GMIN, GMAX) && tamsayi(x.s, GMIN, GMAX) && tamsayi(x.k, 0, 6))
        d.bavul[k] = { tr: x.tr.slice(0, 120), c: x.c.slice(0, 300), ctr: x.ctr.slice(0, 300), d: x.d, s: x.s, k: x.k };
      else hata++;
    });
    if (obj.done !== undefined) {
      if (!obj.done || typeof obj.done !== 'object' || Array.isArray(obj.done)) hata++;
      else Object.keys(obj.done).forEach(function (k) {
        if (/^([a-z]{1,2}[0-9]{1,2}|h[0-9]{2}-[0-9])$/.test(k) && tamsayi(obj.done[k], GMIN, GMAX)) d.done[k] = obj.done[k]; else hata++;
      });
    }
    d.settings = ayarTemizle(obj.settings);
    if (kati && hata) return null;
    if (rapor) rapor.atlanan = hata;
    return d;
  }
  function kayitOku() {
    var ham;
    try { ham = localStorage.getItem(ANAHTAR); } catch (e) { depoYok = true; return yeniDurum(); }
    if (!ham) return yeniDurum();
    var obj;
    try { obj = JSON.parse(ham); } catch (e) { obj = null; }
    var d = obj ? durumTemizle(obj, false, yuklemeRaporu) : null;
    if (!d) {
      yuklemeRaporu.bozuk = true;
      try { localStorage.setItem(ANAHTAR + '-bozuk-' + Date.now(), ham.slice(0, 2000000)); } catch (e) { /* yer yoksa geç */ }
      return yeniDurum();
    }
    return d;
  }
  var kayitHatasiGosterildi = false;
  function kaydet() {
    if (depoYok) return false;
    try { localStorage.setItem(ANAHTAR, JSON.stringify(state)); return true; }
    catch (e) {
      if (!kayitHatasiGosterildi) { uyariGoster('İlerleme kaydedilemedi (tarayıcı depolaması dolu veya kapalı). Yedek kodunu alıp saklayın.', true); kayitHatasiGosterildi = true; }
      return false;
    }
  }
  // Son yedek zamanı (ms) ayrı anahtarda; yedeğin kendisine girmez.
  var YEDEK_ANAHTAR = ANAHTAR + '-yedek', kaliciDepo = null;
  function sonYedek() { try { var x = Number(localStorage.getItem(YEDEK_ANAHTAR)); return isFinite(x) && x > 0 ? x : 0; } catch (e) { return 0; } }
  function yedekAlindi() { try { localStorage.setItem(YEDEK_ANAHTAR, String(Date.now())); } catch (e) { /* geç */ } }
  function iosTarayici() {
    var ua = navigator.userAgent || '';
    var ios = /iPhone|iPad|iPod/.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1);
    var yuklu = navigator.standalone === true || (window.matchMedia && window.matchMedia('(display-mode: standalone)').matches);
    return ios && !yuklu;
  }
  function kaliciDepoIste() {
    var st = navigator.storage;
    if (!st || typeof st.persisted !== 'function' || typeof st.persist !== 'function') return;
    st.persisted().then(function (p) { return p || st.persist(); }).then(function (p) { kaliciDepo = !!p; }, function () { kaliciDepo = false; });
  }
  var IOS_NOTU = 'iPhone ve iPad’de Safari, bir süre açılmayan sitelerin kaydını silebilir. Siteyi Paylaş > Ana Ekrana Ekle ile eklersen kaydın korunma olasılığı artar.';
  /* 20+ kart varken 7 günden eski (ya da hiç alınmamış) yedek için hatırlatma. */
  function yedekHatirlatma() {
    var kartSay = Object.keys(state.cards).length;
    if (kartSay < 20 || depoYok) return null;
    var son = sonYedek(), gun = son ? Math.floor((Date.now() - son) / 86400000) : null;
    if (gun !== null && gun < 7) return null;
    var metin = gun === null ? kartSay + ' kartlık ilerlemenin hiç yedeği yok.' : 'Son yedeğin ' + gun + ' gün önce alındı.';
    return h('div', { class: 'kutu yedek-hatirlat', role: 'note' },
      h('p', null, h('b', null, metin), ' İlerleme yalnız bu tarayıcıda duruyor; tarayıcı verisi silinirse geri gelmez.'),
      iosTarayici() ? h('p', { class: 'kucuk' }, IOS_NOTU) : null,
      h('button', { type: 'button', class: 'btn', id: 'yedek-hatirlat-ac', onclick: yedekModal }, 'Şimdi yedekle'));
  }
  function gunluk(g) { if (!state.daily[g]) state.daily[g] = { n: 0, r: 0 }; return state.daily[g]; }
  function fsrsKur() { F = window.FSRS.create({ retention: state.settings.retention }); }

  // ---------- Yedek kodu ----------
  function fnv(s) { var x = 0x811c9dc5; for (var i = 0; i < s.length; i++) { x ^= s.charCodeAt(i); x = Math.imul(x, 0x01000193) >>> 0; } return ('0000000' + x.toString(16)).slice(-8); }
  function b64Kodla(s) {
    var bytes = new TextEncoder().encode(s), bin = '';
    for (var i = 0; i < bytes.length; i += 0x8000) bin += String.fromCharCode.apply(null, bytes.subarray(i, i + 0x8000));
    return btoa(bin);
  }
  function b64Coz(b) {
    var bin = atob(b), bytes = new Uint8Array(bin.length);
    for (var i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
    return new TextDecoder('utf-8', { fatal: true }).decode(bytes);
  }
  function yedekKodu() {
    var veri = JSON.stringify({ app: 'yfk', v: 1, at: Date.now(), cards: state.cards, log: state.log, tests: state.tests, daily: state.daily, exams: state.exams, qw: state.qw, done: state.done, bavul: state.bavul });
    return 'YFK1-' + fnv(veri) + '-' + b64Kodla(veri);
  }
  /* Kodu çözer ve tamamen doğrular. Herhangi bir sorun varsa null döner; hiçbir şey yazmaz. */
  function yedekCoz(kod) {
    if (typeof kod !== 'string' || kod.length > 8000000) return null;
    var m = /^YFK1-([0-9a-f]{8})-([A-Za-z0-9+/]+={0,2})$/.exec(kod.replace(/\s+/g, ''));
    if (!m) return null;
    var metin, obj;
    try { metin = b64Coz(m[2]); } catch (e) { return null; }
    if (fnv(metin) !== m[1]) return null;
    try { obj = JSON.parse(metin); } catch (e) { return null; }
    if (!obj || obj.app !== 'yfk' || obj.v !== 1) return null;
    return durumTemizle(obj, true, null);
  }
  /* Birleştirme: her kart için daha yeni çalışılmış olan kayıt kalır; notlar ve cümleler kaybolmaz. */
  function birlestir(gelen) {
    Object.keys(gelen.bavul || {}).forEach(function (k) { if (!state.bavul[k] || gelen.bavul[k].s > state.bavul[k].s) state.bavul[k] = gelen.bavul[k]; });
    var eklenen = 0, guncellenen = 0;
    Object.keys(gelen.cards).forEach(function (id) {
      var a = state.cards[id], b = gelen.cards[id];
      if (!a) { state.cards[id] = b; eklenen++; return; }
      var yeniMi = b.last > a.last || (b.last === a.last && b.reps > a.reps);
      var kazanan = Object.assign({}, yeniMi ? b : a), diger = yeniMi ? a : b;
      if (!kazanan.n && diger.n) kazanan.n = diger.n;
      var ss = (kazanan.ss || []).concat((diger.ss || []).filter(function (x) { return (kazanan.ss || []).indexOf(x) < 0; }));
      if (ss.length) kazanan.ss = ss.slice(-5);
      if (diger.lz) kazanan.lz = 1;
      if (yeniMi) guncellenen++;
      state.cards[id] = kazanan;
    });
    var anahtar = function (e) { return e.join('|'); }, var_ = {};
    state.log.forEach(function (e) { var_[anahtar(e)] = 1; });
    gelen.log.forEach(function (e) { if (!var_[anahtar(e)]) { state.log.push(e); var_[anahtar(e)] = 1; } });
    state.log.sort(function (x, y) { return x[0] - y[0]; });
    state.log = state.log.slice(-40000);
    var tv = {};
    state.tests.forEach(function (t) { tv[[t.d, t.ty, t.n, t.ok].join('|')] = 1; });
    gelen.tests.forEach(function (t) { if (!tv[[t.d, t.ty, t.n, t.ok].join('|')]) state.tests.push(t); });
    state.tests.sort(function (x, y) { return x.d - y.d; });
    var sv = {};
    state.exams.forEach(function (e) { sv[[e.id, e.d, e.cv].join('|')] = 1; });
    gelen.exams.forEach(function (e) { if (!sv[[e.id, e.d, e.cv].join('|')]) state.exams.push(e); });
    state.exams.sort(function (x, y) { return x.d - y.d; });
    gelen.qw.forEach(function (x) { if (state.qw.indexOf(x) < 0) state.qw.push(x); });
    state.qw = state.qw.slice(-1000);
    Object.keys(gelen.daily).forEach(function (g) {
      var a = state.daily[g], b = gelen.daily[g];
      state.daily[g] = a ? { n: Math.max(a.n, b.n), r: Math.max(a.r, b.r) } : b;
      if (a) ['i', 'o', 'd', 'b'].forEach(function (f) { if (a[f] || b[f]) state.daily[g][f] = 1; });
    });
    Object.keys(gelen.done).forEach(function (id) { state.done[id] = Math.max(state.done[id] || 0, gelen.done[id]); });
    return { eklenen: eklenen, guncellenen: guncellenen };
  }

  // ---------- Zamanlama ----------
  function vadesiGelenler(g) {
    return Object.keys(state.cards).filter(function (id) { return BY_ID[id] && state.cards[id].due <= g; })
      .sort(function (a, b) {
        var x = state.cards[a], y = state.cards[b];
        if (x.st !== y.st) return x.st === 3 ? -1 : (y.st === 3 ? 1 : 0); // yeniden öğrenilenler önce
        return x.due - y.due || F.retrievability(g - x.last, x.s) - F.retrievability(g - y.last, y.s);
      });
  }
  function yeniHakki(g) {
    if (state.settings.reviewOnly && g >= YALNIZ_TEKRAR) return 0;
    return Math.max(0, state.settings.newPerDay - gunluk(g).n);
  }
  function gorulmemisler() {
    var once = [];
    if (state.settings.pilot) {
      // resimli ve resimsiz deneme kelimeleri sırayla gelir, böylece iki grup aynı günlerde öğrenilir
      for (var i = 0; i < PILOT.length; i++) { once.push(PILOT[i]); once.push(KONTROL[i]); }
    }
    var onceSet = {};
    var liste = once.filter(function (id) { return BY_ID[id] && !state.cards[id]; }).map(function (id) { onceSet[id] = 1; return BY_ID[id]; });
    var kalan = WORDS.filter(function (w) { return !state.cards[w.id] && !onceSet[w.id]; })
      .sort(function (a, b) { return a.p - b.p || a.sira - b.sira; });
    return liste.concat(kalan);
  }
  /* Yeni kelime grubu: birbirine yakın (eş anlamlı, karıştırılan, aynı ilk anlam, aynı aile) kelimeler aynı gün verilmez. */
  function yeniGrupSec(n, g) {
    if (n <= 0) return [];
    var bugunkuler = Object.keys(state.cards).filter(function (id) { return state.cards[id].first === g && BY_ID[id]; }).map(function (id) { return BY_ID[id]; });
    var secilen = [];
    var adaylar = gorulmemisler();
    for (var i = 0; i < adaylar.length && secilen.length < n; i++) {
      var w = adaylar[i];
      var cakisan = bugunkuler.concat(secilen).some(function (x) { return yakin(w, x); });
      if (!cakisan) secilen.push(w);
    }
    return secilen;
  }
  function ipucuVar(w) {
    // "Önce tahmin et" yalnız kök veya Türkçe benzeri ipucu olan kelimelerde (yanlış dostlar hariç)
    return (w.tk && !w.ff) || /-/.test(w.root) || /\+/.test(w.root);
  }
  function olgun(k) { return k && k.st === 2 && k.s >= 21; }

  /* ---------- Yazarak hatırlama (Türkçe anlam → İngilizce kelimeyi yaz) ----------
     Üretime dönük hatırlama, kendi puanından daha güçlü bir ölçüm. İlk karşılaşmada yazdırılmaz (Barcroft 2006):
     yalnız en az iki kez görülmüş, düzenli tekrardaki kartlarda, ikide bir gelir. Doğru/yanlış kararını site verir. */
  function yazimNormal(s) { return kucuk(String(s)).replace(/[’‘`´]/g, "'").replace(/[^a-z' -]/g, '').replace(/-/g, ' ').replace(/\s+/g, ' ').trim(); }
  function yazimBicimleri(w) {
    var b = yazimNormal(basKelime(w.w)), set = {};
    set[b] = 1;
    [[/ise(s|d|r)?$/, 'ize$1'], [/ize(s|d|r)?$/, 'ise$1'], [/yse$/, 'yze'], [/yze$/, 'yse'], [/our/, 'or'], [/isation$/, 'ization'], [/ization$/, 'isation']].forEach(function (r) {
      var x = b.replace(r[0], r[1]); if (x !== b) set[x] = 1;
    });
    if (b === 'favourable') set.favorable = 1;
    return Object.keys(set);
  }
  // Damerau–Levenshtein (bitişik harf yer değiştirmesi 1 hata)
  function harfFarki(a, b) {
    var m = a.length, n = b.length, d = [], i, j;
    for (i = 0; i <= m; i++) { d[i] = [i]; }
    for (j = 0; j <= n; j++) d[0][j] = j;
    for (i = 1; i <= m; i++) for (j = 1; j <= n; j++) {
      var c = a[i - 1] === b[j - 1] ? 0 : 1;
      d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + c);
      if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) d[i][j] = Math.min(d[i][j], d[i - 2][j - 2] + 1);
    }
    return d[m][n];
  }
  /* Yazılan cevabı değerlendir. tip: dogru | yazim (küçük yazım hatası) | es (başka bir doğru kelime) | yanlis | bos.
     ust: bu cevapla verilebilecek en yüksek not (FSRS 1–4). */
  function yazimDegerlendir(w, girdi) {
    var g = yazimNormal(girdi);
    if (!g) return { tip: 'bos', ust: 1 };
    var bicim = yazimBicimleri(w);
    if (bicim.indexOf(g) >= 0) return { tip: 'dogru', ust: 4 };
    var enAz = Math.min.apply(null, bicim.map(function (b) { return harfFarki(g, b); }));
    var hosgoru = bicim[0].length >= 10 ? 2 : (bicim[0].length >= 5 ? 1 : 0);
    if (enAz <= hosgoru) return { tip: 'yazim', ust: 2, fark: enAz };
    var es = w.syn.map(function (x) { return yazimNormal(synTaban(x)); }).indexOf(g) >= 0 ||
      (BY_W[g] || []).some(function (x) { return x.id !== w.id && yakin(x, w); });
    if (es) return { tip: 'es', ust: 2 };
    return { tip: 'yanlis', ust: 1 };
  }
  function yazarakMi(w, k) {
    if (!state.settings.yazarak || !w || !k) return false;
    if (k.st !== 2 || k.reps < 2 || k.reps % 2 !== 0) return false;
    return yazilabilir(w);
  }
  // Yazdırılabilecek kelime: bağlaç, edat kalıbı ve "..." / "/" kalıpları değil.
  function yazilabilir(w) {
    if (!w || w.cat === 'baglac' || w.cat === 'edat' || /\.\.\.|\//.test(w.w)) return false;
    return yazimNormal(basKelime(w.w)).length >= 2;
  }
  function sesVar() { return 'speechSynthesis' in window && typeof window.SpeechSynthesisUtterance === 'function'; }
  // Konuşma tanıma (Chrome, Edge, Safari): yoksa sesli telaffuz türü hiç görünmez.
  function tanimaSinifi() { return window.SpeechRecognition || window.webkitSpeechRecognition || null; }
  function tanimaVar() { return typeof tanimaSinifi() === 'function'; }
  function gizliCumle(w) {
    var p = h('p', { class: 'ornek', lang: 'en' });
    if (w.gap) ekle(p, [w.ex.slice(0, w.gap[0]), h('span', { class: 'bosluk-yer', 'aria-label': 'boşluk' }, '_____'), w.ex.slice(w.gap[1])]);
    else return null;
    return p;
  }
  // Günün yazarak hatırlama sayısı, testler listesinde "yazma" kaydı olarak tutulur (eski yedek biçimi aynı kalır).
  function yazmaKaydet(gun, dogru) {
    var son = state.tests[state.tests.length - 1];
    if (!son || son.d !== gun || son.ty !== 'yazma' || son.n >= 500) { son = { d: gun, ty: 'yazma', n: 0, ok: 0 }; state.tests.push(son); }
    son.n++; if (dogru) son.ok++;
    if (state.tests.length > 500) state.tests = state.tests.slice(-500);
  }

  /* Bir kartı notla. g: 1 Tekrar, 2 Zor, 3 İyi, 4 Kolay. Kartın bugünkü oturumda kalıp kalmayacağını döndürür. */
  function notla(id, g, gun) {
    var k = state.cards[id], once = k ? Object.assign({}, k) : null;
    var t = k ? Math.max(0, gun - k.last) : 0;
    var ns = F.nextState(k ? { d: k.d, s: k.s } : null, t, g);
    var tur = !k ? 'n' : (t === 0 ? 'l' : 'r');
    if (!k) { k = { st: 1, first: gun, reps: 0, lapses: 0 }; state.cards[id] = k; gunluk(gun).n++; }
    else if (tur === 'r') gunluk(gun).r++;
    if (once && once.st === 2 && g === 1) { k.lapses++; k.st = 3; if (k.lapses >= 4) k.lz = 1; }
    k.d = ns.d; k.s = ns.s; k.reps++; k.last = gun;
    var kalir = g === 1;
    if (kalir) k.due = gun;
    else {
      var ara = F.nextInterval(k.s);
      if (k.st === 1 && state.settings.firstNextDay) ara = 1; // ilk tekrar ertesi gün: arada uyku olsun
      k.st = 2; k.due = gun + ara;
    }
    state.log.push([gun, id, g, t, tur]);
    if (state.log.length > 40000) state.log = state.log.slice(-40000);
    return { kalir: kalir, once: once };
  }
  function onizleme(id, g, gun) {
    var k = state.cards[id];
    var t = k ? Math.max(0, gun - k.last) : 0;
    if (g === 1) return 'bugün';
    var ns = F.nextState(k ? { d: k.d, s: k.s } : null, t, g);
    var ara = F.nextInterval(ns.s);
    if ((!k || k.st === 1) && state.settings.firstNextDay) ara = 1;
    return sureYaz(ara);
  }

  // ---------- Arayüz temel parçaları ----------
  function uyariGoster(metin, hata) {
    var u = $('#uyari'); u.hidden = false; u.className = 'uyari' + (hata ? ' hata' : '');
    bosalt(u); ekle(u, metin);
  }
  var bildirimZaman = null;
  function bildir(metin) {
    var b = $('#bildirim'); b.textContent = metin; b.classList.add('acik');
    clearTimeout(bildirimZaman); bildirimZaman = setTimeout(function () { b.classList.remove('acik'); }, 3200);
  }
  var modalOnceki = null;
  function modalAc(baslik, icerik) {
    modalOnceki = document.activeElement;
    $('#modal-baslik').textContent = baslik;
    var m = bosalt($('#modal-icerik')); ekle(m, icerik);
    $('#modal').hidden = false;
    $('#modal-kapat').focus();
  }
  function modalKapat() {
    $('#modal').hidden = true; bosalt($('#modal-icerik'));
    if (modalOnceki && modalOnceki.focus) modalOnceki.focus();
  }
  function konus(metin, hiz) {
    if (!('speechSynthesis' in window) || typeof window.SpeechSynthesisUtterance !== 'function') return;
    try {
      var u = new window.SpeechSynthesisUtterance(metin.replace(/\.\.\./g, ''));
      u.lang = state.settings.voice; u.rate = hiz || 0.9;
      window.speechSynthesis.cancel(); window.speechSynthesis.speak(u);
    } catch (e) { /* ses yoksa sessiz geç */ }
  }
  function sesDugmesi(w) {
    if (!('speechSynthesis' in window)) return null;
    return h('button', { type: 'button', class: 'ses', 'aria-label': w.w + ' kelimesini seslendir', onclick: function (e) { e.stopPropagation(); konus(w.w); } }, '🔊');
  }
  /* Örnek cümle: hedef kelime işaretli. Metin parçaları text node olarak eklenir. */
  function ornekCumle(w, sinif) {
    var p = h('p', { class: sinif || 'ornek', lang: 'en' });
    if (w.gap) ekle(p, [w.ex.slice(0, w.gap[0]), h('mark', null, w.ex.slice(w.gap[0], w.gap[1])), w.ex.slice(w.gap[1])]);
    else ekle(p, w.ex);
    return p;
  }
  function alan(ad, icerik) { return h('div', { class: 'alan' }, h('span', { class: 'ad' }, ad), icerik); }
  function kartArka(w, secenek) {
    secenek = secenek || {};
    var k = state.cards[w.id];
    var parcalar = [h('p', { class: 'anlam' }, w.tr)];
    if (ESYAZIM[w.id]) parcalar.push(esyazimNot(w));
    if (w.tk) parcalar.push(w.ff ? h('div', { class: 'yanlis-dost' }, h('b', null, 'Yanlış dost: '), w.tk)
                                 : h('div', { class: 'benzer' }, h('b', null, 'Türkçedeki benzeri: '), w.tk));
    if (PILOT_SET[w.id] && state.settings.pilot) {
      parcalar.push(h('div', { class: 'resim' }, h('img', { src: 'resimler/' + w.w + '.svg', alt: w.w + ' için açıklayıcı çizim', width: 360, height: 180, loading: 'lazy' })));
    } else if (RESIMLI_SET[w.id] && state.settings.kelimeResim) {
      parcalar.push(h('div', { class: 'resim' }, h('img', { src: 'resimler/kelime/' + resimAd(w) + '.svg', alt: resimAlt(w), width: 360, height: 180, loading: 'lazy' })));
    }
    if (w.syn.length) parcalar.push(alan('Eş anlamlılar', h('span', { lang: 'en' }, w.syn.join(', '))));
    parcalar.push(alan('Örnek', [ornekCumle(w), h('p', { class: 'ceviri' }, w.extr)]));
    if (w.col) parcalar.push(alan('Kalıp', w.col));
    if (w.conf.length) parcalar.push(alan('Karıştırma', w.conf.join('; ')));
    if (w.fam.length) parcalar.push(alan('Kelime ailesi', w.fam.join(', ')));
    if (w.root) parcalar.push(alan('Kök', w.root));
    if (k && k.ss && k.ss.length) parcalar.push(alan('Senin cümlelerin', h('ul', { class: 'notlar' }, k.ss.map(function (s) { return h('li', null, s); }))));
    if (k && (k.lz || k.n || secenek.notAc)) parcalar.push(notKutusu(w));
    return parcalar;
  }
  function notKutusu(w) {
    var k = state.cards[w.id];
    var ta = h('textarea', { maxlength: 1000, 'aria-label': w.w + ' için hafıza notu', placeholder: 'Kendi hafıza ipucun: bir benzetme, Türkçe bir çağrışım, bir sahne…' });
    ta.value = (k && k.n) || '';
    var durum = h('span', { class: 'cok-kucuk' });
    var kutu = h('div', { class: 'alan not-kutu' },
      h('span', { class: 'ad' }, k && k.lz ? 'Zor kelime: kendi hafıza notun' : 'Hafıza notun'),
      k && k.lz ? h('p', { class: 'cok-kucuk' }, 'Bu kelimeyi 4 kez unuttun. Kendi bulduğun bir ipucu, hazır ipuçlarından daha iyi tutar.') : null,
      ta, h('div', { class: 'satir' }, h('button', { type: 'button', class: 'btn ince', onclick: function () {
        var kk = state.cards[w.id]; if (!kk) return;
        var v = ta.value.trim().slice(0, 1000);
        if (v) kk.n = v; else delete kk.n;
        kaydet(); durum.textContent = 'Kaydedildi';
      } }, 'Notu kaydet'), durum));
    return kutu;
  }
  function kartModal(w) {
    var k = state.cards[w.id];
    var bilgi = k ? ('Sonraki tekrar: ' + tarihYaz(k.due, true) + ' · kararlılık ' + sureYaz(Math.round(k.s)) + ' · unutma ' + k.lapses)
                  : 'Henüz çalışılmadı';
    modalAc(w.w, [h('div', { class: 'kart-on' }, h('div', { class: 'kelime', lang: 'en' }, w.w, sesDugmesi(w)), h('span', { class: 'tur' }, TUR_AD[w.pos])),
      kartArka(w, { notAc: !!k }), h('p', { class: 'cok-kucuk' }, bilgi)]);
  }

  // ---------- Bugün ----------
  var oturum = null; // { kuyruk: [{id, asama}], toplam, bitti, cevrildi, geriAl, tur }
  function sinavDurumu(g) {
    var kalan = SINAV - g, satirlar = [];
    if (kalan > 0) satirlar.push(h('b', null, 'Sınava ' + kalan + ' gün'), ' (' + tarihYaz(SINAV, true) + ', YÖKDİL/1)');
    else if (kalan === 0) satirlar.push(h('b', null, 'Sınav bugün. Başarılar!'));
    else satirlar.push('YÖKDİL/1 ' + tarihYaz(SINAV, true) + ' tarihinde yapıldı. Sonuçlar ' + tarihYaz(SONUC, true) + '.');
    var bas = null;
    if (g < BASVURU1) bas = 'Başvuru ' + tarihYaz(BASVURU1) + '–' + tarihYaz(BASVURU2, true) + ' arasında, geç başvuru ' + tarihYaz(GEC_BASVURU) + '.';
    else if (g <= BASVURU2) bas = 'Başvurular açık, son gün ' + tarihYaz(BASVURU2, true) + '.';
    else if (g <= GEC_BASVURU) bas = 'Normal başvuru bitti; geç başvurunun son günü ' + tarihYaz(GEC_BASVURU, true) + '.';
    return h('div', { class: 'kutu vurgu' }, h('p', { style: null }, satirlar),
      bas ? h('p', { class: 'kucuk ikincil' }, bas) : null,
      h('p', { class: 'cok-kucuk' }, 'Tarihler ÖSYM 2027 takviminden alındı; başvurudan önce ÖSYM\'nin sitesinden kontrol edin.'));
  }
  function planKutusu(g) {
    var kalanYeni = WORDS.filter(function (w) { return !state.cards[w.id]; }).length;
    var gunYeni = state.settings.newPerDay;
    var p = [];
    if (kalanYeni === 0) p.push('Listedeki bütün kelimeleri en az bir kez çalıştın. Şimdi iş tekrarlarda.');
    else if (g >= YALNIZ_TEKRAR && state.settings.reviewOnly) p.push('Sınava iki haftadan az kaldı: yeni kelime yok, yalnız tekrar. (Ayarlardan değiştirilebilir.)');
    else if (gunYeni > 0) {
      var gunSayisi = Math.ceil(kalanYeni / gunYeni), bitis = g + gunSayisi - 1;
      p.push('Günde ' + gunYeni + ' yeni kelimeyle kalan ' + kalanYeni + ' kelime ' + tarihYaz(bitis, true) + ' günü biter.');
      if (bitis >= YALNIZ_TEKRAR) {
        var gerek = Math.ceil(kalanYeni / Math.max(1, YALNIZ_TEKRAR - g));
        p.push(' Son iki haftayı yalnız tekrara ayırmak için günde ' + gerek + ' yeni kelime gerekir.');
      }
    }
    // Bugün yapılmayan gecikmiş tekrarlar yarına kalır; onlar da sayılır.
    var yarin = Object.keys(state.cards).filter(function (id) { return BY_ID[id] && state.cards[id].due <= g + 1; }).length;
    return h('p', { class: 'kucuk ikincil', id: 'yarin-tekrar' }, p.join(''), yarin ? ' Şu ana göre yarın ' + yarin + ' tekrar var.' : ' Şu ana göre yarın tekrar yok.');
  }
  // İlk açılış tanıtımı: kart yokken ve tanıtım kapatılmamışken Bugün ekranının başında üç adım.
  var TANITIM_ANAHTAR = ANAHTAR + '-tanitim', tanitimAdim = 0;
  var TANITIM = [
    ['Bu site ne yapar?', ['YÖKDİL Fen için ' + '{N} kelimeyi ve sınavın 80 soruluk düzenini çalıştırır.',
      'Her gün Bugün ekranındaki adımları yukarıdan aşağı yap: önce tekrar, sonra günün temel dersi (İngilizceyi sıfırdan anlatır), sonra yeni kelimeler ve kısa sorular. İngilizcen zayıfsa dersleri atlama; her soru türü dersi bitince alıştırmaya girer.']],
    ['Kartlar nasıl çalışır?', ['Kelimeyi gör, anlamını aklından söyle, sonra “Cevabı göster”e bas.',
      'Sonra ne kadar hatırladığını seç: Tekrar (bilemedim), Zor, İyi, Kolay. Site kelimeyi buna göre birkaç gün ya da hafta sonra yeniden sorar; düğmenin altındaki süre bunu gösterir.',
      'Dürüst seçmen önemli: bilemediğin kelimeye Tekrar dersen daha sık gelir, bu iyi bir şey.']],
    ['Kaydın bu cihazda', ['İlerlemen bu tarayıcıda tutulur, hesap yoktur. Tarayıcı verisi silinirse ilerleme gider.',
      'Haftada bir üstteki 💾 Yedekle düğmesiyle kod ya da dosya al. Başka cihazda aynı yerden geri yükleyebilirsin.',
      'Sorular sekmesinde kelime testleri, 2 tam deneme ve bölüm alıştırmaları var. Planda ilk deneme 24 Ocak’ta.']]
  ];
  function tanitimGerekli() {
    if (depoYok) return false;
    try { if (localStorage.getItem(TANITIM_ANAHTAR)) return false; } catch (e) { return false; }
    return Object.keys(state.cards).length === 0;
  }
  function tanitimKapat() {
    try { localStorage.setItem(TANITIM_ANAHTAR, '1'); } catch (e) {}
    tanitimAdim = 0; bugunCiz();
  }
  function tanitimKutusu() {
    var a = TANITIM[tanitimAdim], son = tanitimAdim === TANITIM.length - 1;
    var kutu = h('section', { class: 'kutu tanitim', 'aria-label': 'Siteyi tanıyalım' });
    ekle(kutu, h('div', { class: 'adim-ust' }, h('h2', null, a[0]), h('span', { class: 'rozet' }, (tanitimAdim + 1) + '/' + TANITIM.length)));
    a[1].forEach(function (s) { ekle(kutu, h('p', null, s.replace('{N}', String(WORDS.length)))); });
    var satir = h('div', { class: 'satir' });
    if (tanitimAdim > 0) ekle(satir, h('button', { type: 'button', class: 'btn', id: 'tanitim-geri', onclick: function () { tanitimAdim--; bugunCiz(); } }, 'Geri'));
    ekle(satir, h('button', { type: 'button', class: 'btn ana', id: 'tanitim-ileri', onclick: function () { if (son) tanitimKapat(); else { tanitimAdim++; bugunCiz(); } } }, son ? 'Başlayalım' : 'Sonraki'));
    if (!son) ekle(satir, h('button', { type: 'button', class: 'btn ince', id: 'tanitim-gec', onclick: tanitimKapat }, 'Geç'));
    ekle(kutu, satir);
    return kutu;
  }
  function bugunCiz() {
    var kok = bosalt($('#bugun'));
    if (oturum) { oturumCiz(kok); return; }
    var g = bugun();
    var vade = vadesiGelenler(g), hak = yeniHakki(g), yeni = yeniGrupSec(hak, g);
    var gorulen = Object.keys(state.cards).filter(function (id) { return BY_ID[id]; }).length;
    var olgunSay = Object.keys(state.cards).filter(function (id) { return BY_ID[id] && olgun(state.cards[id]); }).length;
    if (tanitimGerekli()) ekle(kok, tanitimKutusu());
    ekle(kok, sinavDurumu(g));
    var denemeler = state.exams.filter(function (e) { return DENEMELER[e.id]; });
    var ort = denemeler.length ? denemeler.reduce(function (t, e) { return t + denemePuani(e); }, 0) / denemeler.length : null;
    ekle(kok, h('div', { class: 'sayilar' },
      h('div', { class: 'sayi' }, h('b', null, String(vade.length)), h('span', null, 'bugünkü tekrar')),
      h('div', { class: 'sayi' }, h('b', null, gorulen + '/' + WORDS.length), h('span', null, 'görülen kelime')),
      h('div', { class: 'sayi' }, h('b', null, String(olgunSay)), h('span', null, 'oturmuş (21+ gün)')),
      h('div', { class: 'sayi' }, h('b', null, ort === null ? '–' : ort.toFixed(1).replace('.', ',')), h('span', null, 'deneme ortalaması'))));
    ekle(kok, adimlarKutusu(g, vade, yeni));
    if (resimliHavuz().length >= 2) ekle(kok, h('div', { class: 'kutu resimle-davet' }, h('div', { class: 'satir ara' },
      h('div', null, h('h2', null, 'Resimle öğren'), h('p', { class: 'kucuk ikincil' }, 'Resim, ses ve yazıyla kısa tur: en çok 8 kelime, 5 dakika.')),
      h('button', { type: 'button', class: 'btn', id: 'resimle-bugun', onclick: function () { sekmeGit('resimle'); } }, '🖼 Başla'))));
    var yh = yedekHatirlatma(); if (yh) ekle(kok, yh);
    if (depoYok) uyariGoster('Tarayıcı bu sitede kayıt tutmaya izin vermiyor (gizli sekme olabilir). Çalışabilirsin ama ilerleme kaydedilmez.', true);
  }
  function oturumBaslat(tur) {
    var g = bugun(), kuyruk;
    if (tur === 'tekrar') kuyruk = vadesiGelenler(g).map(function (id) { return { id: id, asama: 'hatirla' }; });
    else kuyruk = yeniGrupSec(yeniHakki(g), g).map(function (w) { return { id: w.id, asama: 'tanis' }; });
    if (!kuyruk.length) { bugunCiz(); return; }
    oturum = { tur: tur, gun: g, kuyruk: kuyruk, toplam: kuyruk.length, bitti: 0, cevrildi: false, ipucuAcik: false, geriAl: null, olgunSayac: 0, yazSonuc: null, yazGirdi: '', yazIpucu: false };
    bugunCiz();
    window.scrollTo(0, 0);
  }
  function kuyrugaEkle(oge, uzaklik) {
    var pos = Math.min(oturum.kuyruk.length, uzaklik);
    oturum.kuyruk.splice(pos, 0, oge);
  }
  function oturumCiz(kok) {
    if (oturum.gun !== bugun()) { oturum = null; bugunCiz(); return; } // gece yarısı geçtiyse yeniden kur
    var o = oturum.kuyruk[0];
    if (!o) { oturumSonu(kok); return; }
    var w = BY_ID[o.id];
    if (!w) { oturum.kuyruk.shift(); oturumCiz(kok); return; }
    var k = state.cards[w.id];
    var alanKart = h('div', { class: 'kart-alan' });
    var yuzde = Math.round(100 * oturum.bitti / Math.max(1, oturum.toplam));
    var cubuk = h('div', { class: 'ilerleme-cubuk' }, h('div'));
    cubuk.firstChild.style.width = yuzde + '%';
    ekle(alanKart, h('div', { class: 'satir ara' },
      h('span', { class: 'kucuk ikincil' }, (oturum.tur === 'yeni' ? 'Yeni kelimeler' : 'Tekrar') + ': ' + oturum.bitti + '/' + oturum.toplam + ' tamam, sırada ' + oturum.kuyruk.length),
      h('div', { class: 'satir' },
        oturum.geriAl ? h('button', { type: 'button', class: 'btn ince', id: 'geri-al', onclick: geriAl }, 'Geri al') : null,
        h('button', { type: 'button', class: 'btn ince', onclick: function () { oturum = null; bugunCiz(); } }, 'Bitir'))));
    ekle(alanKart, cubuk);
    var kart = h('div', { class: 'kart' });
    var etiketler = h('div');
    if (o.asama === 'tanis') ekle(etiketler, h('span', { class: 'etiket yeni' }, 'Yeni kelime'));
    else if (!k) ekle(etiketler, h('span', { class: 'etiket yeni' }, 'Yeni kelime: hatırla'));
    else if (k.st === 3) ekle(etiketler, h('span', { class: 'etiket zor' }, 'Yeniden öğreniliyor'));
    else if (k.st === 1) ekle(etiketler, h('span', { class: 'etiket yeni' }, 'Bugün öğrenilen'));
    else ekle(etiketler, h('span', { class: 'etiket tekrar' }, 'Tekrar'));
    if (k && k.lz) ekle(etiketler, h('span', { class: 'etiket zor' }, 'Zor kelime'));
    ekle(kart, etiketler);
    var yazMod = o.asama === 'hatirla' && yazarakMi(w, k);
    if (yazMod && !oturum.cevrildi) ekle(kart, yazmaSorusu(w));
    else ekle(kart, h('div', { class: 'kart-on' }, h('div', { class: 'kelime', id: 'kart-kelime', lang: 'en' }, w.w, sesDugmesi(w)), h('span', { class: 'tur' }, TUR_AD[w.pos])));
    if (yazMod && !oturum.cevrildi) { /* soru yukarıda */ }
    else if (o.asama === 'tanis') {
      var tahmin = ipucuVar(w) && !oturum.cevrildi;
      if (tahmin) {
        ekle(kart, h('div', { class: 'ipucu' }, h('b', null, 'Önce tahmin et. '), 'İpucu: ',
          w.tk && !w.ff ? 'Türkçede “' + w.tk.split(' (')[0] + '” diye bir benzeri var. ' : '',
          /-|\+/.test(w.root) ? 'Kök: ' + w.root : ''));
        ekle(kart, h('button', { type: 'button', class: 'btn ana goster-btn', id: 'goster', onclick: function () { oturum.cevrildi = true; bugunCiz(); } }, 'Anlamını göster'));
      } else {
        ekle(kart, kartArka(w));
        ekle(kart, h('p', { class: 'cok-kucuk' }, 'Birkaç kart sonra bu kelimeyi senden hatırlamanı isteyeceğim.'));
        ekle(kart, h('button', { type: 'button', class: 'btn ana goster-btn', id: 'tamam', onclick: function () {
          oturum.kuyruk.shift(); kuyrugaEkle({ id: w.id, asama: 'hatirla' }, 3); oturum.cevrildi = false; oturum.geriAl = null; bugunCiz();
        } }, 'Tamam, sonra sor'));
      }
    } else if (!oturum.cevrildi) {
      ekle(kart, h('p', { class: 'cok-kucuk', style: null }, 'Anlamını aklından söyle, sonra çevir.'));
      ekle(kart, h('button', { type: 'button', class: 'btn ana goster-btn', id: 'goster', onclick: function () { oturum.cevrildi = true; bugunCiz(); } }, 'Cevabı göster'));
    } else {
      var ys = yazMod ? oturum.yazSonuc : null;
      if (ys) ekle(kart, yazmaSonucKutusu(w, ys));
      ekle(kart, kartArka(w));
      if (olgun(k) && state.settings.sentencePrompt && oturum.olgunSayac % 4 === 0) ekle(kart, cumleKutusu(w));
      var dugmeler = h('div', { class: 'notlar-btn', role: 'group', 'aria-label': 'Ne kadar iyi hatırladın?' });
      [[1, 'Tekrar', 'unuttum'], [2, 'Zor', ''], [3, 'İyi', ''], [4, 'Kolay', '']].forEach(function (d) {
        var kapali = ys && d[0] > ys.ust, oner = ys && d[0] === Math.min(ys.ust, 3);
        ekle(dugmeler, h('button', { type: 'button', class: 'not-btn g' + d[0] + (oner ? ' onerilen' : ''), 'data-not': d[0], disabled: kapali ? true : null,
          'aria-disabled': kapali ? 'true' : null, onclick: function () { notVer(d[0]); } },
          d[1], h('small', null, d[0] === 1 ? 'bugün tekrar' : onizleme(w.id, d[0], oturum.gun))));
      });
      ekle(kart, dugmeler);
      ekle(kart, h('details', { class: 'not-yardim cok-kucuk' }, h('summary', null, 'Hangisini seçmeliyim?'),
        h('ul', null, h('li', null, h('b', null, 'Tekrar: '), 'anlamı bilemedin ya da yanlış hatırladın. Bugün yeniden gelir.'),
          h('li', null, h('b', null, 'Zor: '), 'buldun ama uzun düşündün ya da emin değildin.'),
          h('li', null, h('b', null, 'İyi: '), 'birkaç saniyede doğru hatırladın. Çoğu zaman bu.'),
          h('li', null, h('b', null, 'Kolay: '), 'hiç düşünmeden bildin. Bir sonraki tekrar epey uzağa atılır.')),
        h('p', null, 'Klavye: boşluk çevirir, 1–4 seçer.')));
    }
    ekle(alanKart, kart);
    ekle(kok, alanKart);
  }
  function yazmaSorusu(w) {
    var kok = h('div', { class: 'yazma' });
    ekle(kok, h('p', { class: 'cok-kucuk ikincil' }, 'Yazarak hatırla: Türkçesi verilen kelimenin İngilizcesini yaz.'));
    ekle(kok, h('div', { class: 'kart-on' }, h('p', { class: 'anlam yazma-anlam', id: 'yazma-anlam' }, w.tr), h('span', { class: 'tur' }, TUR_AD[w.pos])));
    var gc = gizliCumle(w); if (gc) ekle(kok, gc);
    var bas = yazimNormal(basKelime(w.w));
    var ipucu = oturum.yazIpucu ? h('p', { class: 'kucuk', id: 'yazma-ipucu' }, 'İlk harf: ', h('b', { lang: 'en' }, bas.charAt(0)), ' · ' + bas.replace(/ /g, '').length + ' harf' + (/ /.test(bas) ? ', ' + bas.split(' ').length + ' kelime' : '')) : null;
    var uyari = oturum.yazUyari ? h('p', { class: 'kucuk yazma-uyari', id: 'yazma-uyari', role: 'status' }, oturum.yazUyari) : null;
    var girdi = h('input', { type: 'text', id: 'yazma-girdi', class: 'yazma-girdi', lang: 'en', autocomplete: 'off', autocapitalize: 'off', autocorrect: 'off', spellcheck: 'false',
      enterkeyhint: 'done', maxlength: 60, 'aria-labelledby': 'yazma-anlam', placeholder: 'İngilizcesi…' });
    girdi.value = oturum.yazGirdi || '';
    girdi.addEventListener('input', function () { oturum.yazGirdi = girdi.value; });
    var form = h('form', { class: 'yazma-form', onsubmit: function (e) { e.preventDefault(); yazmaKontrol(w, girdi.value); } },
      girdi, h('button', { type: 'submit', class: 'btn ana', id: 'yazma-kontrol' }, 'Kontrol et'));
    ekle(kok, [uyari, form, ipucu]);
    ekle(kok, h('div', { class: 'satir' },
      oturum.yazIpucu ? null : h('button', { type: 'button', class: 'btn ince', id: 'yazma-harf', onclick: function () { oturum.yazIpucu = true; bugunCiz(); } }, 'İlk harfi göster'),
      h('button', { type: 'button', class: 'btn ince', id: 'yazma-bilmiyorum', onclick: function () { yazmaKontrol(w, ''); } }, 'Bilmiyorum')));
    ekle(kok, h('p', { class: 'cok-kucuk ikincil' }, 'Küçük bir yazım hatası “Zor” sayılır; ilk harfe bakarsan en çok “Zor” verebilirsin.'));
    setTimeout(function () { var x = document.getElementById('yazma-girdi'); if (x && document.activeElement !== x) try { x.focus({ preventScroll: true }); } catch (e) { /* geç */ } }, 0);
    return kok;
  }
  function yazmaKontrol(w, girdi) {
    if (!oturum || oturum.cevrildi) return;
    var r = yazimDegerlendir(w, girdi);
    if (r.tip === 'es' && !oturum.yazUyari) {
      // eş anlamlı yazdıysa bir kez daha dener; ilk harf açılır
      oturum.yazUyari = '“' + String(girdi).trim() + '” da uyan bir kelime, ama bu kartın kelimesi başka. Bir kez daha dene.';
      oturum.yazIpucu = true; oturum.yazGirdi = ''; bugunCiz(); return;
    }
    if (oturum.yazUyari && r.ust > 2) r.ust = 2; // ikinci denemede en çok Zor
    if (oturum.yazIpucu && r.ust > 2) r.ust = 2;
    r.girdi = String(girdi).trim().slice(0, 60);
    oturum.yazSonuc = r; oturum.yazUyari = ''; oturum.cevrildi = true;
    bugunCiz();
    konus(w.w);
    var b = document.querySelector('.not-btn.onerilen'); if (b) try { b.focus({ preventScroll: true }); } catch (e) { /* geç */ }
  }
  function yazmaSonucKutusu(w, r) {
    var metin = { dogru: 'Doğru yazdın.', yazim: 'Neredeyse: küçük bir yazım hatası var.', es: 'Uyan bir kelime yazdın ama bu kartınki başka.', yanlis: 'Yanlış.', bos: 'Bilemedin.' }[r.tip];
    var not = r.ust === 1 ? 'Bu kart bugün yeniden gelecek: yalnız “Tekrar” seçilebilir.' : (r.ust === 2 ? 'En çok “Zor” seçebilirsin.' : 'Ne kadar çabuk bulduğuna göre İyi ya da Kolay seç.');
    return h('div', { class: 'yazma-sonuc ' + (r.ust >= 2 && r.tip !== 'es' ? 'dogru' : 'yanlis'), role: 'status', id: 'yazma-sonuc' },
      h('p', null, h('b', null, metin), r.girdi ? [' Senin yazdığın: ', h('span', { lang: 'en', class: 'yazilan' }, r.girdi), '.'] : null),
      r.tip !== 'dogru' ? h('p', null, 'Doğrusu: ', h('b', { lang: 'en' }, basKelime(w.w))) : null,
      h('p', { class: 'cok-kucuk' }, not));
  }
  function cumleKutusu(w) {
    var k = state.cards[w.id];
    var ta = h('textarea', { maxlength: 300, 'aria-label': 'Bu kelimeyle kendi cümlen', placeholder: 'Örnek: ' + (w.w.split(' ')[0]) + ' … (Fen konusu, kendi alanından)' });
    var durum = h('span', { class: 'cok-kucuk' });
    return h('div', { class: 'alan cumle-kutu' }, h('span', { class: 'ad' }, 'Bu kelime oturdu: kendi cümleni yaz (isteğe bağlı)'), ta,
      h('div', { class: 'satir' }, h('button', { type: 'button', class: 'btn ince', onclick: function () {
        var v = ta.value.trim().slice(0, 300); if (!v || !k) return;
        k.ss = (k.ss || []).concat([v]).slice(-5); kaydet(); durum.textContent = 'Kaydedildi'; ta.value = '';
      } }, 'Cümleyi kaydet'), durum));
  }
  function notVer(g) {
    if (!oturum || !oturum.cevrildi) return;
    var o = oturum.kuyruk[0]; if (!o || o.asama !== 'hatirla') return;
    var ys = yazarakMi(BY_ID[o.id], state.cards[o.id]) ? oturum.yazSonuc : null;
    if (ys && g > ys.ust) return;
    var onceTestUzunluk = state.tests.length, onceTestSon = state.tests.length ? Object.assign({}, state.tests[state.tests.length - 1]) : null;
    var onceKuyruk = oturum.kuyruk.slice(), onceBitti = oturum.bitti, onceLog = state.log.length;
    var onceGun = Object.assign({}, gunluk(oturum.gun));
    var k0 = state.cards[o.id];
    if (olgun(k0)) oturum.olgunSayac++;
    var sonuc = notla(o.id, g, oturum.gun);
    if (ys) yazmaKaydet(oturum.gun, ys.ust >= 2 && ys.tip !== 'es');
    oturum.yazSonuc = null; oturum.yazGirdi = ''; oturum.yazIpucu = false; oturum.yazUyari = '';
    oturum.kuyruk.shift();
    if (sonuc.kalir) kuyrugaEkle({ id: o.id, asama: 'hatirla' }, 4); else oturum.bitti++;
    oturum.geriAl = { id: o.id, once: sonuc.once, kuyruk: onceKuyruk, bitti: onceBitti, log: onceLog, gun: onceGun, yaz: ys, tl: onceTestUzunluk, ts: onceTestSon };
    oturum.cevrildi = false;
    kaydet();
    var k = state.cards[o.id];
    if (k.lz && sonuc.once && !sonuc.once.lz) bildir('“' + BY_ID[o.id].w + '” zor kelime oldu. Kartlar bölümünden kendine bir hafıza notu yazabilirsin.');
    bugunCiz();
  }
  function geriAl() {
    var u = oturum && oturum.geriAl; if (!u) return;
    if (u.once) state.cards[u.id] = u.once; else delete state.cards[u.id];
    state.log.length = Math.min(state.log.length, u.log);
    state.daily[oturum.gun] = u.gun;
    if (u.yaz) { state.tests.length = Math.min(state.tests.length, u.tl); if (u.ts && state.tests.length) state.tests[state.tests.length - 1] = u.ts; oturum.yazSonuc = u.yaz; }
    oturum.kuyruk = u.kuyruk; oturum.bitti = u.bitti; oturum.geriAl = null; oturum.cevrildi = true;
    kaydet(); bugunCiz();
  }
  function oturumSonu(kok) {
    var g = bugun();
    var kalanTekrar = vadesiGelenler(g).length, kalanYeni = yeniGrupSec(yeniHakki(g), g).length;
    ekle(kok, h('div', { class: 'kutu' }, h('h2', null, 'Bu oturum bitti'),
      h('p', null, oturum.toplam + ' kartın hepsini en az bir kez doğru hatırladın.'),
      h('div', { class: 'satir' },
        kalanTekrar ? h('button', { type: 'button', class: 'btn ana', onclick: function () { oturumBaslat('tekrar'); } }, 'Kalan tekrarlar (' + kalanTekrar + ')') : null,
        kalanYeni ? h('button', { type: 'button', class: 'btn', onclick: function () { oturumBaslat('yeni'); } }, 'Yeni kelimeler (' + kalanYeni + ')') : null,
        h('button', { type: 'button', class: 'btn', id: 'ozet-don', onclick: function () { oturum = null; bugunCiz(); } }, 'Özete dön'))));
  }

  // ---------- Kartlar ----------
  var kartFiltre = { q: '', durum: 'hepsi', kat: 'hepsi', goster: 60 };
  function kartDurumu(w) {
    var k = state.cards[w.id];
    if (!k) return 'yeni';
    if (k.lz) return 'zor';
    if (olgun(k)) return 'olgun';
    return 'tekrar';
  }
  /* Kelimeler listesinde küçük resim (31 Ara 19:08): kelime, Türkçesi ve çizim yan yana görünsün (ikili kodlama).
     Denemenin PILOT/KONTROL kelimeleri listede resimsiz kalır (RESIMLI_SET onları içermez), pilot resmi fazladan gösterilmez.
     Ayarlar > "Sık kelimelerin resimleri" kapalıysa listede de resim yok. Yazı satırda olduğu için resim süs sayılır (alt=""). */
  function listeResmi(w) {
    if (!RESIMLI_SET[w.id] || !state.settings.kelimeResim) return null;
    return h('img', { class: 'liste-resim', src: resimSrc(w), alt: '', width: 72, height: 36, loading: 'lazy', decoding: 'async' });
  }
  function kartlarCiz() {
    var kok = bosalt($('#kartlar'));
    var ara = h('input', { type: 'search', placeholder: 'İngilizce veya Türkçe ara…', 'aria-label': 'Kelime ara', value: kartFiltre.q });
    var durum = h('select', { class: 'secim', 'aria-label': 'Duruma göre süz' });
    [['hepsi', 'Hepsi'], ['yeni', 'Görülmemiş'], ['tekrar', 'Öğreniliyor'], ['olgun', 'Oturmuş (21+ gün)'], ['zor', 'Zor kelimeler'], ['vade', 'Bugün tekrarı olanlar'], ['pilot', 'Resim denemesi'], ['resimli', 'Resimli'], ['ff', 'Yanlış dostlar'], ['not', 'Notu olanlar']]
      .forEach(function (x) { ekle(durum, h('option', { value: x[0] }, x[1])); });
    durum.value = kartFiltre.durum;
    var kat = h('select', { class: 'secim', 'aria-label': 'Türe göre süz' }, h('option', { value: 'hepsi' }, 'Bütün türler'));
    Object.keys(KAT_AD).forEach(function (c) { ekle(kat, h('option', { value: c }, KAT_AD[c])); });
    kat.value = kartFiltre.kat;
    var liste = h('ul', { class: 'liste', id: 'kart-liste' });
    var sayac = h('p', { class: 'kucuk ikincil' });
    var daha = h('div');
    function yenile() {
      kartFiltre.q = ara.value; kartFiltre.durum = durum.value; kartFiltre.kat = kat.value;
      var q = kucuk(ara.value.trim()), g = bugun();
      var bulunan = WORDS.filter(function (w) {
        if (kartFiltre.kat !== 'hepsi' && w.cat !== kartFiltre.kat) return false;
        var k = state.cards[w.id], d = kartFiltre.durum;
        if (d === 'vade' && !(k && k.due <= g)) return false;
        if (d === 'pilot' && !(PILOT_SET[w.id] || KONTROL_SET[w.id])) return false;
        if (d === 'resimli' && !(PILOT_SET[w.id] || RESIMLI_SET[w.id])) return false;
        if (d === 'ff' && !w.ff) return false;
        if (d === 'not' && !(k && (k.n || k.ss))) return false;
        if (['yeni', 'tekrar', 'olgun', 'zor'].indexOf(d) >= 0 && kartDurumu(w) !== d) return false;
        if (!q) return true;
        return kucuk(w.w).indexOf(q) >= 0 || kucuk(w.tr).indexOf(q) >= 0 || w.syn.some(function (s) { return kucuk(s).indexOf(q) >= 0; });
      });
      if (q) bulunan.sort(function (a, b) { return (kucuk(a.w).indexOf(q) === 0 ? 0 : 1) - (kucuk(b.w).indexOf(q) === 0 ? 0 : 1) || a.sira - b.sira; });
      sayac.textContent = bulunan.length + ' kelime';
      bosalt(liste); bosalt(daha);
      bulunan.slice(0, kartFiltre.goster).forEach(function (w) {
        var d = kartDurumu(w);
        var ad = { yeni: 'görülmedi', tekrar: 'öğreniliyor', olgun: 'oturdu', zor: 'zor' }[d];
        var kucukResim = listeResmi(w);
        ekle(liste, h('li', null, h('button', { type: 'button', class: kucukResim ? 'resimli' : null, onclick: function () { kartModal(w); } },
          kucukResim,
          h('span', null, h('span', { class: 'w' }, w.w), ' ', h('span', { class: 'tur' }, TUR_AD[w.pos]), h('span', { class: 't' }, w.tr)),
          h('span', { class: 'etiket ' + d }, ad))));
      });
      if (bulunan.length > kartFiltre.goster) ekle(daha, h('button', { type: 'button', class: 'btn', onclick: function () { kartFiltre.goster += 60; yenile(); } }, 'Daha fazla göster (' + (bulunan.length - kartFiltre.goster) + ' kaldı)'));
      if (!bulunan.length) ekle(liste, h('li', { class: 'kucuk ikincil bos-satir' }, 'Bu süzgece uyan kelime yok.'));
    }
    var zaman = null;
    ara.addEventListener('input', function () { clearTimeout(zaman); kartFiltre.goster = 60; zaman = setTimeout(yenile, 150); });
    durum.addEventListener('change', function () { kartFiltre.goster = 60; yenile(); });
    kat.addEventListener('change', function () { kartFiltre.goster = 60; yenile(); });
    ekle(kok, h('div', { class: 'kutu resimle-davet' }, h('div', { class: 'satir ara' },
      h('p', { class: 'ro-davet-metin' }, h('b', null, 'Resimle öğren: '), 'resmi gör, dinle, eşleştir, resimden yaz.'),
      h('button', { type: 'button', class: 'btn', id: 'kartlar-resimle', onclick: function () { sekmeGit('resimle'); } }, '🖼 Resimle öğren'))));
    ekle(kok, h('div', { class: 'kutu' }, h('h2', null, 'Bütün kelimeler'), h('div', { class: 'arama tek' }, ara), h('div', { class: 'arama iki' }, durum, kat), sayac));
    ekle(kok, liste); ekle(kok, daha);
    yenile();
  }

  // ---------- Resimle öğren (31 Ara) ----------
  /* Kısa tur: 1) tanışma (resim + kelime + ses + Türkçe + örnek), 2) eşleştirme (en çok 4 resim–4 kelime) ve sesi dinleyip resmi seçme,
     3) hatırlama (yalnız resim, İngilizcesini yaz; bağlaç/edat kalıbında 4 seçenekten seç). En çok 8 kelime; 5 dakika dolunca
     kalan tanışma ve eşleştirme atlanır, tanışılan kelimelerin hatırlamasına geçilir. Denemenin PILOT/KONTROL kelimeleri girmez
     (RESIMLI_SET onları dışarıda tutar).
     FSRS: tanışma ve eşleştirme karta yazılmaz. Hatırlamada yanlış/bilmiyorum → Tekrar (kart bugünkü tekrara gelir; oturmuş
     kartta unutma sayılır). Doğru → kart yeni ya da vadesi gelmişse not: tam doğru İyi, küçük yazım hatası, ikinci deneme ya da
     seçmeli cevap Zor. Vadesi gelmemiş kartın aralığı doğru cevapla uzatılmaz (aynı gün yığma tekrar kararlılığı şişirmesin). */
  var RO_SURE = 300000, RO_EN_COK = 8, roBoyut = 6;
  var ro = null;
  function resimSrc(w) { return 'resimler/kelime/' + resimAd(w) + '.svg'; }
  function resimliHavuz() { return WORDS.filter(function (w) { return RESIMLI_SET[w.id]; }); }
  function resimleSec(n, g) {
    n = Math.max(1, Math.min(RO_EN_COK, n));
    var havuz = resimliHavuz(), secilen = [], sira = {};
    RESIMLI.forEach(function (id, i) { sira[id] = i; });
    function uyar(w) {
      return secilen.length < n && secilen.indexOf(w) < 0 &&
        !secilen.some(function (x) { return yakin(x, w) || basKelime(x.w) === basKelime(w.w); });
    }
    function kk(w) { return state.cards[w.id]; }
    // 1) vadesi gelmiş resimli kartlar (en çok yarısı): zor kelime ve kararlılığı düşük olan önce
    havuz.filter(function (w) { return kk(w) && kk(w).due <= g; })
      .sort(function (a, b) { return (kk(b).lz ? 1 : 0) - (kk(a).lz ? 1 : 0) || kk(a).s - kk(b).s; })
      .forEach(function (w) { if (secilen.length < Math.ceil(n / 2) && uyar(w)) secilen.push(w); });
    // 2) hiç görülmemiş resimli kelimeler, sınavda sık olan önce
    havuz.filter(function (w) { return !kk(w); }).sort(function (a, b) { return sira[a.id] - sira[b.id]; })
      .forEach(function (w) { if (uyar(w)) secilen.push(w); });
    // 3) yetmezse öğrenilmekte olanlar, kararlılığı düşük önce
    havuz.filter(function (w) { return kk(w); }).sort(function (a, b) { return kk(a).s - kk(b).s; })
      .forEach(function (w) { if (uyar(w)) secilen.push(w); });
    return secilen;
  }
  function roGruplar(ids) { // 4'ten büyük listeyi eşit gruplara böl (6 → 3+3, 7 → 4+3, 8 → 4+4)
    var adet = Math.ceil(ids.length / 4), gr = [], bas = 0;
    for (var i = 0; i < adet; i++) { var boy = Math.ceil((ids.length - bas) / (adet - i)); gr.push(ids.slice(bas, bas + boy)); bas += boy; }
    return gr;
  }
  function resimleBaslat(n) {
    var g = bugun(), sec_ = resimleSec(n || roBoyut, g);
    if (sec_.length < 2) { ro = null; resimleCiz(); return; }
    var ids = sec_.map(function (w) { return w.id; }), adimlar = [];
    ids.forEach(function (id) { adimlar.push({ t: 'tanis', id: id }); });
    roGruplar(karistir(ids)).forEach(function (gr) { adimlar.push({ t: 'esle', ids: gr, resim: karistir(gr), kelime: karistir(gr) }); });
    if (sesVar()) karistir(ids).filter(function (id) { return sesUygun(BY_ID[id]); }).forEach(function (id) { adimlar.push({ t: 'dinle', id: id, secenek: roSecenek(id, ids) }); });
    karistir(ids).forEach(function (id) { adimlar.push({ t: 'hatirla', id: id, secenek: roSecenek(id, ids) }); });
    ro = { gun: g, bas: Date.now(), ids: ids, adimlar: adimlar, i: 0, tanisilan: {}, hata: {}, sonuc: {}, secili: null, eslesen: {}, yanlis: null,
      cevap: null, girdi: '', uyari: '', ipucu: false, kesildi: false, kayit: null };
    resimleCiz();
    window.scrollTo(0, 0);
  }
  // 4 seçenek: hedef + oturumdaki diğer kelimeler, yetmezse havuzdan (hedefe yakın anlamlı olmayan)
  function roSecenek(id, ids) {
    var w = BY_ID[id], liste = [id];
    karistir(ids).concat(karistir(resimliHavuz().map(function (x) { return x.id; }))).forEach(function (x) {
      if (liste.length >= 4 || liste.indexOf(x) >= 0) return;
      var y = BY_ID[x];
      if (!y || yakin(y, w) || basKelime(y.w) === basKelime(w.w) || cakisir(y, w)) return;
      liste.push(x);
    });
    return karistir(liste);
  }
  function roSureDoldu() { return Date.now() - ro.bas > RO_SURE; }
  function roIlerle() {
    ro.i++; ro.secili = null; ro.eslesen = {}; ro.yanlis = null; ro.cevap = null; ro.girdi = ''; ro.uyari = ''; ro.ipucu = false;
    // süre dolduysa: tanışma/eşleştirme/dinleme atlanır; yalnız tanışılan kelimelerin hatırlaması kalır
    if (!ro.kesildi && roSureDoldu() && ro.adimlar[ro.i] && ro.adimlar[ro.i].t !== 'hatirla') {
      ro.kesildi = true;
      ro.adimlar = ro.adimlar.slice(0, ro.i).concat(ro.adimlar.slice(ro.i).filter(function (a) { return a.t === 'hatirla' && ro.tanisilan[a.id]; }));
    }
    resimleCiz();
  }
  function roNot(w, r) { // r: { tip, ust }; FSRS'e yansıt, ölçüm kaydına yaz
    var g = ro.gun, k = state.cards[w.id], not = r.ust >= 3 ? 3 : r.ust, etki;
    var bildi = r.tip === 'dogru' || r.tip === 'yazim' || r.tip === 'secdogru';
    if (!bildi) not = 1;
    if (not === 1) { notla(w.id, 1, g); etki = 'one'; }
    else if (!k || k.due <= g) { notla(w.id, not, g); etki = k ? 'not' : 'yeni'; }
    else etki = 'erken';
    var son = ro.kayit;
    if (!son || state.tests.indexOf(son) < 0 || son.n >= 500) { son = ro.kayit = { d: g, ty: 'resimogren', n: 0, ok: 0 }; state.tests.push(son); }
    son.n++; if (bildi) son.ok++;
    if (state.tests.length > 500) state.tests = state.tests.slice(-500);
    ro.sonuc[w.id] = { tip: r.tip, bildi: bildi, etki: etki, girdi: r.girdi || '' };
    kaydet();
  }
  function roResim(w, alt) { return h('div', { class: 'resim' }, h('img', { src: resimSrc(w), alt: alt, width: 360, height: 180 })); }
  function resimleCiz() {
    var kok = bosalt($('#resimle'));
    if (!ro || ro.gun !== bugun()) { ro = null; resimleGiris(kok); return; }
    var a = ro.adimlar[ro.i];
    if (!a) { resimleSon(kok); return; }
    var toplam = ro.adimlar.length, kalanSn = Math.max(0, Math.round((RO_SURE - (Date.now() - ro.bas)) / 1000));
    var asamaAd = { tanis: '1. Tanış', esle: '2. Eşleştir', dinle: '2. Dinle ve seç', hatirla: '3. Hatırla' }[a.t];
    var cubuk = h('div', { class: 'ilerleme-cubuk' }, h('div'));
    cubuk.firstChild.style.width = Math.round(100 * ro.i / toplam) + '%';
    var kutu = h('div', { class: 'kutu resimle', 'data-asama': a.t });
    ekle(kutu, h('div', { class: 'satir ara' },
      h('span', { class: 'kucuk ikincil', id: 'ro-durum' }, asamaAd + ' · adım ' + (ro.i + 1) + '/' + toplam + (kalanSn > 0 ? ' · ' + Math.ceil(kalanSn / 60) + ' dk içinde' : ' · süre doldu')),
      h('button', { type: 'button', class: 'btn ince', id: 'ro-bitir', onclick: function () { ro.adimlar = ro.adimlar.slice(0, ro.i); resimleCiz(); } }, 'Bitir')));
    ekle(kutu, cubuk);
    if (a.t === 'tanis') roTanis(kutu, BY_ID[a.id]);
    else if (a.t === 'esle') roEsle(kutu, a);
    else if (a.t === 'dinle') roDinle(kutu, a);
    else roHatirla(kutu, a);
    ekle(kok, kutu);
  }
  function resimleGiris(kok) {
    var havuz = resimliHavuz(), g = bugun();
    var vade = havuz.filter(function (w) { var k = state.cards[w.id]; return k && k.due <= g; }).length;
    var yeni = havuz.filter(function (w) { return !state.cards[w.id]; }).length;
    var kutu = h('div', { class: 'kutu' }, h('h2', null, 'Resimle öğren'),
      h('p', null, 'Kısa bir tur: önce kelimeyi resmiyle, sesiyle ve Türkçesiyle tanırsın, sonra resimlerle eşleştirirsin, en sonda yalnız resme bakıp İngilizcesini yazarsın. Bir tur en çok 8 kelime ve 5 dakika.'),
      h('p', { class: 'kucuk ikincil' }, havuz.length + ' kelimenin resmi var: ' + yeni + ' tanesini hiç görmedin, ' + vade + ' tanesinin bugün tekrarı var. Tura önce bugünkü resimli tekrarlar, sonra sınavda sık geçen yeni kelimeler girer.'));
    if (havuz.length < 2) { ekle(kutu, h('p', null, 'Resimli kelime yok. Ayarlardan resimleri açabilirsin.')); ekle(kok, kutu); return; }
    var boy = h('select', { class: 'secim', id: 'ro-boyut', 'aria-label': 'Turdaki kelime sayısı' });
    [4, 6, 8].forEach(function (n) { ekle(boy, h('option', { value: n }, n + ' kelime')); });
    boy.value = String(roBoyut);
    boy.addEventListener('change', function () { roBoyut = parseInt(boy.value, 10) || 6; });
    ekle(kutu, h('div', { class: 'satir' }, boy, h('button', { type: 'button', class: 'btn ana', id: 'ro-basla', onclick: function () { resimleBaslat(roBoyut); } }, 'Tura başla')));
    ekle(kutu, h('p', { class: 'cok-kucuk' }, 'Tanışma ve eşleştirme kartının tekrar zamanını değiştirmez. Son adımda bilemediğin kelime bugünkü tekrara eklenir; bildiğin yeni kelime ertesi gün tekrar gelir. Denemenin 40 kelimesi bu tura girmez.'));
    ekle(kok, kutu);
  }
  function roTanis(kutu, w) {
    ro.tanisilan[w.id] = 1;
    ekle(kutu, roResim(w, resimAlt(w)));
    ekle(kutu, h('div', { class: 'kart-on' }, h('div', { class: 'kelime', id: 'ro-kelime', lang: 'en' }, w.w, sesDugmesi(w)), h('span', { class: 'tur' }, TUR_AD[w.pos])));
    ekle(kutu, h('p', { class: 'anlam', id: 'ro-anlam' }, w.tr));
    if (ESYAZIM[w.id]) ekle(kutu, esyazimNot(w));
    ekle(kutu, [ornekCumle(w), h('p', { class: 'ceviri' }, w.extr)]);
    ekle(kutu, h('p', { class: 'cok-kucuk' }, 'Resme bak, kelimeyi dinle ve bir kez yüksek sesle söyle.'));
    ekle(kutu, h('button', { type: 'button', class: 'btn ana goster-btn', id: 'ro-devam', onclick: roIlerle }, 'Sonraki'));
    setTimeout(function () { if (ro && ro.adimlar[ro.i] && ro.adimlar[ro.i].id === w.id && ro.adimlar[ro.i].t === 'tanis') konus(w.w); }, 0);
  }
  function roEsle(kutu, a) {
    var bitti = a.ids.every(function (id) { return ro.eslesen[id]; });
    ekle(kutu, h('p', { class: 'kucuk', id: 'ro-yonerge' }, bitti ? 'Hepsi eşleşti.' : 'Bir resme, sonra onun kelimesine dokun (ya da önce kelimeye).'));
    var izgara = h('div', { class: 'ro-esle' });
    var resimler = h('div', { class: 'ro-resimler', role: 'group', 'aria-label': 'Resimler' });
    a.resim.forEach(function (id, i) {
      var w = BY_ID[id], sec_ = ro.secili === 'r:' + id, ok = ro.eslesen[id], yan = ro.yanlis && ro.yanlis.indexOf('r:' + id) >= 0;
      ekle(resimler, h('button', { type: 'button', class: 'ro-resim' + (sec_ ? ' secili' : '') + (ok ? ' eslesti' : '') + (yan ? ' yanlis' : ''), 'data-id': id,
        'aria-pressed': sec_ ? 'true' : 'false', disabled: ok ? true : null, 'aria-label': 'Resim ' + (i + 1) + ': ' + resimEtiket(w) + (ok ? ' = ' + basKelime(w.w) : ''),
        onclick: function () { roEsleSec('r:' + id, a); } }, h('img', { src: resimSrc(w), alt: '', width: 180, height: 90 }), ok ? h('span', { class: 'ro-ad', lang: 'en' }, basKelime(w.w)) : null));
    });
    var kelimeler = h('div', { class: 'ro-kelimeler', role: 'group', 'aria-label': 'Kelimeler' });
    a.kelime.forEach(function (id) {
      var w = BY_ID[id], sec_ = ro.secili === 'k:' + id, ok = ro.eslesen[id], yan = ro.yanlis && ro.yanlis.indexOf('k:' + id) >= 0;
      ekle(kelimeler, h('button', { type: 'button', class: 'btn ro-kelime' + (sec_ ? ' secili' : '') + (ok ? ' eslesti' : '') + (yan ? ' yanlis' : ''), 'data-id': id,
        'aria-pressed': sec_ ? 'true' : 'false', disabled: ok ? true : null, lang: 'en', onclick: function () { roEsleSec('k:' + id, a); } }, basKelime(w.w)));
    });
    ekle(izgara, [resimler, kelimeler]);
    ekle(kutu, izgara);
    if (ro.yanlis) ekle(kutu, h('p', { class: 'kucuk yazma-uyari', role: 'status', id: 'ro-esle-yanlis' }, 'Bu ikisi eşleşmiyor, bir daha dene.'));
    if (bitti) ekle(kutu, h('button', { type: 'button', class: 'btn ana goster-btn', id: 'ro-devam', onclick: roIlerle }, 'Sonraki'));
  }
  function roEsleSec(anahtar, a) {
    ro.yanlis = null;
    var onceki = ro.secili;
    if (!onceki || onceki.charAt(0) === anahtar.charAt(0)) { ro.secili = onceki === anahtar ? null : anahtar; resimleCiz(); return; }
    var x = onceki.slice(2), y = anahtar.slice(2);
    ro.secili = null;
    if (x === y) { ro.eslesen[x] = 1; konus(BY_ID[x].w); }
    else {
      ro.yanlis = [onceki, anahtar];
      var rid = onceki.charAt(0) === 'r' ? x : y; ro.hata[rid] = (ro.hata[rid] || 0) + 1;
    }
    resimleCiz();
  }
  function roDinle(kutu, a) {
    var w = BY_ID[a.id];
    ekle(kutu, h('p', { class: 'kucuk', id: 'ro-yonerge' }, 'Dinle ve doğru resmi seç.'));
    ekle(kutu, h('div', { class: 'satir' }, h('button', { type: 'button', class: 'btn', id: 'ro-dinle', onclick: function () { konus(w.w); } }, '🔊 Yeniden dinle')));
    var grup = h('div', { class: 'ro-resimler ro-dort', role: 'group', 'aria-label': 'Resimler' });
    a.secenek.forEach(function (id, i) {
      var y = BY_ID[id], cevapli = ro.cevap !== null, dogru = id === a.id, secildi = ro.cevap === id;
      ekle(grup, h('button', { type: 'button', class: 'ro-resim' + (cevapli && dogru ? ' eslesti' : '') + (cevapli && secildi && !dogru ? ' yanlis' : ''), 'data-id': id,
        disabled: cevapli ? true : null, 'aria-label': 'Resim ' + (i + 1) + ': ' + resimEtiket(y) + (cevapli ? ' = ' + basKelime(y.w) : ''),
        onclick: function () { if (ro.cevap !== null) return; ro.cevap = id; if (id !== a.id) ro.hata[a.id] = (ro.hata[a.id] || 0) + 1; resimleCiz(); } },
        h('img', { src: resimSrc(y), alt: '', width: 180, height: 90 }), cevapli ? h('span', { class: 'ro-ad', lang: 'en' }, basKelime(y.w)) : null));
    });
    ekle(kutu, grup);
    if (ro.cevap !== null) {
      var d = ro.cevap === a.id;
      ekle(kutu, h('div', { class: 'yazma-sonuc ' + (d ? 'dogru' : 'yanlis'), role: 'status', id: 'ro-sonuc' },
        h('p', null, h('b', null, d ? 'Doğru. ' : 'Yanlış. '), h('span', { lang: 'en' }, basKelime(w.w)), ': ' + w.tr)));
      ekle(kutu, h('button', { type: 'button', class: 'btn ana goster-btn', id: 'ro-devam', onclick: roIlerle }, 'Sonraki'));
    } else setTimeout(function () { if (ro && ro.adimlar[ro.i] === a && ro.cevap === null) konus(w.w); }, 0);
  }
  function roHatirla(kutu, a) {
    var w = BY_ID[a.id], sonuc = ro.sonuc[a.id];
    ekle(kutu, roResim(w, soruResimAlt(w)));
    var yaz = yazilabilir(w);
    if (!sonuc) {
      if (yaz) {
        var bas = yazimNormal(basKelime(w.w));
        ekle(kutu, h('p', { class: 'soru-cumle', id: 'ro-soru' }, 'Bu çizim hangi ' + TUR_AD[w.pos] + '? İngilizcesini yaz.'));
        if (ro.uyari) ekle(kutu, h('p', { class: 'kucuk yazma-uyari', role: 'status', id: 'ro-uyari' }, ro.uyari));
        var girdi = h('input', { type: 'text', id: 'ro-girdi', class: 'yazma-girdi', lang: 'en', autocomplete: 'off', autocapitalize: 'off', autocorrect: 'off', spellcheck: 'false',
          enterkeyhint: 'done', maxlength: 60, 'aria-labelledby': 'ro-soru', placeholder: 'İngilizcesi…' });
        girdi.value = ro.girdi || '';
        girdi.addEventListener('input', function () { ro.girdi = girdi.value; });
        ekle(kutu, h('form', { class: 'yazma-form', id: 'ro-form', onsubmit: function (e) { e.preventDefault(); roYazKontrol(w, girdi.value); } },
          girdi, h('button', { type: 'submit', class: 'btn ana', id: 'ro-kontrol' }, 'Kontrol et')));
        if (ro.ipucu) ekle(kutu, h('p', { class: 'kucuk', id: 'ro-ipucu' }, 'İlk harf: ', h('b', { lang: 'en' }, bas.charAt(0)), ' · ' + bas.replace(/ /g, '').length + ' harf'));
        ekle(kutu, h('div', { class: 'satir' }, h('button', { type: 'button', class: 'btn ince', id: 'ro-bilmiyorum', onclick: function () { roYazKontrol(w, ''); } }, 'Bilmiyorum')));
        setTimeout(function () { var x = document.getElementById('ro-girdi'); if (x && document.activeElement !== x) try { x.focus({ preventScroll: true }); } catch (e) { /* geç */ } }, 0);
      } else {
        ekle(kutu, h('p', { class: 'soru-cumle', id: 'ro-soru' }, 'Bu çizim hangi ' + TUR_AD[w.pos] + '? Seç.'));
        var sg = h('div', { class: 'ro-kelimeler ro-secmeli', role: 'group', 'aria-labelledby': 'ro-soru' });
        a.secenek.forEach(function (id) {
          ekle(sg, h('button', { type: 'button', class: 'btn ro-kelime', 'data-id': id, lang: 'en', onclick: function () {
            roNot(w, { tip: id === a.id ? 'secdogru' : 'secyanlis', ust: id === a.id ? 2 : 1, girdi: basKelime(BY_ID[id].w) }); resimleCiz(); konus(w.w);
          } }, basKelime(BY_ID[id].w)));
        });
        ekle(kutu, sg);
        ekle(kutu, h('div', { class: 'satir' }, h('button', { type: 'button', class: 'btn ince', id: 'ro-bilmiyorum', onclick: function () { roNot(w, { tip: 'bos', ust: 1 }); resimleCiz(); konus(w.w); } }, 'Bilmiyorum')));
      }
      return;
    }
    var metin = { dogru: 'Doğru yazdın.', yazim: 'Doğru, küçük bir yazım hatasıyla.', secdogru: 'Doğru.', secyanlis: 'Yanlış.', es: 'Uyan bir kelime, ama bu çizimin kelimesi başka.', yanlis: 'Yanlış.', bos: 'Bilemedin.' }[sonuc.tip];
    var etki = { one: 'Bu kelime bugünkü tekrarına eklendi.', yeni: 'Kartı açıldı; ilk tekrarı ' + (state.settings.firstNextDay ? 'yarın.' : 'birkaç gün sonra.'), not: 'Kartın tekrar zamanı buna göre kuruldu.', erken: 'Kartın tekrarı zaten ileride; zamanı değişmedi.' }[sonuc.etki];
    ekle(kutu, h('div', { class: 'yazma-sonuc ' + (sonuc.bildi ? 'dogru' : 'yanlis'), role: 'status', id: 'ro-sonuc' },
      h('p', null, h('b', null, metin), sonuc.girdi && sonuc.tip !== 'dogru' ? [' Senin cevabın: ', h('span', { lang: 'en', class: 'yazilan' }, sonuc.girdi), '.'] : null),
      h('p', null, h('b', { lang: 'en' }, basKelime(w.w)), ' ', sesDugmesi(w), ': ' + w.tr),
      h('p', { class: 'cok-kucuk' }, etki)));
    ekle(kutu, h('button', { type: 'button', class: 'btn ana goster-btn', id: 'ro-devam', onclick: roIlerle }, 'Sonraki'));
  }
  function roYazKontrol(w, girdi) {
    if (!ro || ro.sonuc[w.id]) return;
    var r = yazimDegerlendir(w, girdi);
    if (r.tip === 'es' && !ro.uyari) { // eş anlamlı yazdıysa bir kez daha; ilk harf açılır
      ro.uyari = '“' + String(girdi).trim().slice(0, 60) + '” da uyan bir kelime, ama bu çizimin kelimesi başka. Bir kez daha dene.';
      ro.ipucu = true; ro.girdi = ''; resimleCiz(); return;
    }
    if (ro.uyari && r.ust > 2) r.ust = 2; // ikinci denemede en çok Zor
    r.girdi = String(girdi).trim().slice(0, 60);
    roNot(w, r);
    resimleCiz();
    konus(w.w);
    var b = document.getElementById('ro-devam'); if (b) try { b.focus({ preventScroll: true }); } catch (e) { /* geç */ }
  }
  function resimleSon(kok) {
    var ids = ro.ids.filter(function (id) { return ro.sonuc[id]; }), bildi = ids.filter(function (id) { return ro.sonuc[id].bildi; });
    var dk = Math.max(1, Math.round((Date.now() - ro.bas) / 60000));
    var kutu = h('div', { class: 'kutu', id: 'ro-ozet' }, h('h2', null, 'Tur bitti'),
      h('p', null, ids.length ? 'Resimden ' + ids.length + ' kelimenin ' + bildi.length + ' tanesini hatırladın (' + dk + ' dk).' : 'Hatırlama adımına gelmeden bitirdin; kartlarda bir şey değişmedi.'),
      ro.kesildi ? h('p', { class: 'kucuk ikincil' }, '5 dakika dolduğu için kalan tanışma ve eşleştirme atlandı.') : null);
    if (ids.length) ekle(kutu, h('ul', { class: 'notlar ro-liste' }, ids.map(function (id) {
      var w = BY_ID[id], s = ro.sonuc[id];
      return h('li', { class: s.bildi ? 'dogru' : 'yanlis' }, h('span', { 'aria-hidden': 'true' }, s.bildi ? '✓ ' : '✗ '), h('b', { lang: 'en' }, basKelime(w.w)), ' · ' + w.tr + (s.bildi ? '' : ' (bugünkü tekrarda)'));
    })));
    ekle(kutu, h('div', { class: 'satir' },
      h('button', { type: 'button', class: 'btn ana', id: 'ro-yeni-tur', onclick: function () { resimleBaslat(roBoyut); } }, 'Yeni tur'),
      vadesiGelenler(bugun()).length ? h('button', { type: 'button', class: 'btn', id: 'ro-tekrar', onclick: function () { ro = null; sekmeGit('bugun'); oturumBaslat('tekrar'); } }, 'Tekrarlara geç') : null,
      h('button', { type: 'button', class: 'btn ince', id: 'ro-kapat', onclick: function () { ro = null; resimleCiz(); } }, 'Kapat')));
    ekle(kok, kutu);
  }

  // ---------- Testler (YÖKDİL tarzı 5 seçenek) ----------
  var HARF = ['A', 'B', 'C', 'D', 'E'];
  function ingilizceMi(m) { var k = kucuk(String(m)); return !!BY_W[k] || PREPS.indexOf(k) >= 0; }
  var PREPS = ['of', 'on', 'in', 'to', 'for', 'with', 'from', 'by', 'at', 'into'];
  // Bağlaç işlevleri: aynı soruda birbirine çok yakın işlevler birlikte seçenek olmaz.
  var ISLEV_GRUP = { 'karşıtlık': 'zıtlık' };
  var ISLEV_YAKIN = { 'zıtlık': ['düzeltme'], 'düzeltme': ['zıtlık', 'yerine geçme'], 'yerine geçme': ['düzeltme', 'seçenek'], 'seçenek': ['yerine geçme'],
    'ekleme': ['vurgu', 'benzerlik'], 'benzerlik': ['ekleme'], 'vurgu': ['ekleme', 'açıklama'], 'açıklama': ['vurgu', 'örnekleme'], 'örnekleme': ['açıklama'],
    'koşul': ['koşulsuzluk'], 'koşulsuzluk': ['koşul', 'zıtlık'], 'neden': ['amaç'], 'amaç': ['neden'] };
  var ISLEV_AD = { 'zıtlık': 'zıtlık / karşıtlık' };
  function islevler(w) {
    var s = {};
    (w.fn || []).forEach(function (f) { s[ISLEV_GRUP[f] || f] = 1; });
    return Object.keys(s);
  }
  function islevCakisir(a, b) { // a, b: işlev listeleri
    return a.some(function (x) { return b.indexOf(x) >= 0 || b.some(function (y) { return (ISLEV_YAKIN[x] || []).indexOf(y) >= 0; }); });
  }
  function islevAd(f) { return ISLEV_AD[f] || f; }
  function anaIslev(w) { return (w.fn || [])[0] || ''; }
  // İki parçalı kalıplar (not only ... but also, either ... or) tek sözcüklü bağlaçlarla eşlenmez.
  function yapiTuru(w) { return /\.\.\./.test(w.w) || /eşleşen/.test(w.col || '') ? 'kalip' : 'tek'; }
  function anlamParcalari(w) {
    return w.tr.replace(/\([^)]*\)/g, '').split(/[,;]/).map(function (x) { return kucuk(x.trim()); }).filter(Boolean);
  }
  function cakisir(a, b) {
    if (yakin(a, b)) return true;
    var A = anlamParcalari(a), B = anlamParcalari(b);
    return A.some(function (x) { return B.indexOf(x) >= 0; });
  }
  // Çeldirici olacak kelime: aynı yazılışlı bütün kelimeler (ör. range fiil/isim) hedefe uzak olmalı.
  function celdiriciOlur(x, w) {
    return !(BY_W[kucuk(x.w)] || [x]).some(function (y) { return cakisir(y, w); });
  }
  function synTaban(s) { return String(s).split(' (')[0].trim(); }
  /* doğru metin + çeldirici adayları -> 5 farklı seçenek (büyük/küçük harf ve boşluk farkı sayılmaz). Yetmezse null. */
  function seceneklerKur(dogru, celdiriciler) {
    var gor = {}, liste = [dogru];
    gor[kucuk(dogru).replace(/\s+/g, ' ')] = 1;
    for (var i = 0; i < celdiriciler.length && liste.length < 5; i++) {
      var m = celdiriciler[i], a = kucuk(m).replace(/\s+/g, ' ');
      if (!m || gor[a]) continue;
      gor[a] = 1; liste.push(m);
    }
    if (liste.length < 5) return null;
    var karisik = karistir(liste);
    return { s: karisik, d: karisik.indexOf(dogru) };
  }
  function bosluklu(w, span) {
    var p = h('p', { class: 'soru-cumle', lang: 'en' });
    ekle(p, [w.ex.slice(0, span[0]), h('span', { class: 'bos', 'aria-label': 'boşluk' }, '_____'), w.ex.slice(span[1])]);
    return p;
  }
  function ayniTur(w) {
    return WORDS.filter(function (x) { return x.pos === w.pos && x.id !== w.id; });
  }
  // Cümleli sorularda şıklar rastgele seçilmez: yalnız o cümleye uymadığı elle belirlenen kelimeler (tek doğru cevap).
  // Sınavdaki gibi zorlaştırmak için aynı ekle biten ve boyu yakın olanlar öne alınır (ör. implementation yanında suspension).
  var EKLER = ['ation', 'tion', 'sion', 'ment', 'ance', 'ence', 'ness', 'ity', 'ise', 'ize', 'ate', 'ify', 'ous', 'ive', 'ible', 'able', 'ical', 'al', 'ic', 'ly'];
  function ekOf(s) {
    s = kucuk(s);
    for (var i = 0; i < EKLER.length; i++) if (s.length > EKLER[i].length + 2 && s.slice(-EKLER[i].length) === EKLER[i]) return EKLER[i];
    return '';
  }
  function benzerlik(x, w) {
    var e = ekOf(w.w), puan = Math.random();
    if (e && ekOf(x.w) === e) puan += 2;
    else if (e && e.slice(-2) === ekOf(x.w).slice(-2)) puan += 1;
    if (Math.abs(x.w.length - w.w.length) <= 3) puan += 1;
    return puan;
  }
  function cumleCeldiricileri(w) {
    return ayniTur(w).filter(function (x) { return (w.yanlis || []).indexOf(x.w) >= 0 && celdiriciOlur(x, w); })
      .map(function (x) { return { w: x.w, p: benzerlik(x, w) }; })
      .sort(function (a, b) { return b.p - a.p; })
      .map(function (x) { return x.w; });
  }
  var TESTLER = {
    bosluk: { ad: 'Boşluk doldurma', ac: 'Sınavın 1–6. soruları gibi: cümledeki boşluğa uyan kelime.',
      uygun: function (w) { return !!w.gap && w.cat !== 'baglac'; },
      kur: function (w) {
        var o = seceneklerKur(w.w, cumleCeldiricileri(w)); if (!o) return null;
        var yer = w.ex.slice(w.gap[0], w.gap[1]);
        return { soru: [bosluklu(w, w.gap), h('p', { class: 'cok-kucuk' }, 'Seçenekler sözlük biçiminde; cümlede çekimli hâli gerekebilir.')], o: o, w: w,
          not: kucuk(yer) !== kucuk(w.w) ? 'Cümlede “' + yer + '” biçiminde geçiyor.' : '' };
      } },
    anlam: { ad: 'İngilizce → Türkçe', ac: 'Kelimeyi gör, Türkçe anlamını seç.',
      uygun: function () { return true; },
      kur: function (w) {
        var c = karistir(ayniTur(w).filter(function (x) { return !cakisir(x, w); })).map(function (x) { return x.tr; });
        var o = seceneklerKur(w.tr, c); if (!o) return null;
        return { soru: h('p', { class: 'soru-cumle' }, h('b', { lang: 'en' }, w.w), ' (' + TUR_AD[w.pos] + ') ne demek?'), o: o, w: w };
      } },
    kelime: { ad: 'Türkçe → İngilizce', ac: 'Türkçe anlamı gör, İngilizce kelimeyi seç.',
      uygun: function () { return true; },
      kur: function (w) {
        var c = karistir(ayniTur(w).filter(function (x) { return celdiriciOlur(x, w); })).map(function (x) { return x.w; });
        var o = seceneklerKur(w.w, c); if (!o) return null;
        return { soru: h('p', { class: 'soru-cumle' }, '“' + w.tr + '” anlamına gelen ' + TUR_AD[w.pos] + ' hangisi?'), o: o, w: w };
      } },
    es: { ad: 'Eş anlamlı', ac: 'Anlamca en yakın kelimeyi bul. Okuma ve çeviri sorularında çok işe yarar.',
      uygun: function (w) { return w.syn.length > 0 && w.cat !== 'baglac'; },
      kur: function (w) {
        var dogru = synTaban(w.syn[0]);
        var synSet = {}; w.syn.forEach(function (s) { synSet[kucuk(synTaban(s))] = 1; }); synSet[kucuk(w.w)] = 1;
        var c = karistir(ayniTur(w).filter(function (x) {
          if (synSet[kucuk(x.w)] || !celdiriciOlur(x, w)) return false;
          return !x.syn.some(function (s) { return synSet[kucuk(synTaban(s))]; });
        })).map(function (x) { return x.w; });
        var o = seceneklerKur(dogru, c); if (!o) return null;
        return { soru: h('p', { class: 'soru-cumle' }, h('b', { lang: 'en' }, w.w), ' kelimesine anlamca en yakın olan hangisi?'), o: o, w: w,
          not: 'Eş anlamlıları: ' + w.syn.join(', ') + '.' };
      } },
    baglac: { ad: 'Bağlaç işlevi', ac: 'Sınavın 13–20. ve paragraf soruları için: bağlacın cümleye kattığı anlam.',
      uygun: function (w) { return w.cat === 'baglac' && islevler(w).length > 0; },
      kur: function (w) {
        var f = islevler(w), ikinci = Math.random() < 0.5 ? TESTLER.baglac.ayniIslev(w, f) : null;
        if (ikinci) return ikinci;
        {
          var tum = {}; WORDS.forEach(function (x) { islevler(x).forEach(function (y) { tum[y] = 1; }); });
          var c = karistir(Object.keys(tum).filter(function (y) { return !islevCakisir([y], f); })).map(islevAd);
          var o = seceneklerKur(islevAd(f[0]), c); if (!o) return null;
          return { soru: [ornekCumle(w, 'soru-cumle'), h('p', null, 'Bu cümlede “' + w.w + '” hangi anlamı katıyor?')], o: o, w: w,
            not: f.length > 1 ? 'Bu bağlacın işlevleri: ' + f.map(islevAd).join(', ') + '.' : '' };
        }
      },
      ayniIslev: function (w, f) {
        // Doğru cevap: ana işlevi (ilk yazılan, gruplanmamış) ve cümledeki kullanım biçimi aynı olan bağlaç.
        // Böylece similarly için as (asıl işlevi neden), even though için conversely, moreover için not only ... but also çıkmaz.
        var esler = WORDS.filter(function (x) { return x.cat === 'baglac' && x.id !== w.id && anaIslev(x) === anaIslev(w) && yapiTuru(x) === yapiTuru(w); });
        if (!esler.length) return null;
        var dogruW = sec(esler, 1)[0];
        var c2 = karistir(WORDS.filter(function (x) { return x.cat === 'baglac' && islevler(x).length && !islevCakisir(islevler(x), f) && !islevCakisir(islevler(x), islevler(dogruW)); })).map(function (x) { return x.w; });
        var o2 = seceneklerKur(dogruW.w, c2); if (!o2) return null;
        return { soru: h('p', { class: 'soru-cumle' }, '“' + w.w + '” ile aynı işlevde (' + islevAd(f[0]) + ') kullanılan hangisi?'), o: o2, w: w,
          not: dogruW.w + ': ' + dogruW.tr + '.' };
      } },
    edat: { ad: 'Edat', ac: 'Sınavın 7–12. soruları gibi: kalıptaki edatı bul.',
      uygun: function (w) { return !!w.pg; },
      kur: function (w) {
        var dogru = kucuk(w.ex.slice(w.pg[0], w.pg[1]));
        var haric = (w.pa || []).map(kucuk);
        var c = karistir(PREPS.filter(function (p) { return p !== dogru && haric.indexOf(p) < 0; }));
        var o = seceneklerKur(dogru, c); if (!o) return null;
        return { soru: bosluklu(w, w.pg), o: o, w: w, not: w.col ? 'Kalıp: ' + w.col : '' };
      } },
    karis: { ad: 'Karıştırılanlar', ac: 'Birbirine benzeyen kelimeler (affect/effect gibi). Çeldiriciler bilerek benzer seçildi.',
      // Örnek cümlesinde karıştırılan kelime de anlamlı olabildiği için bu türde sorulmayanlar (elle incelendi):
      haric: { increase_v: 1, chronic_adj: 1, distinct_adj: 1, distinctive_adj: 1, benign_adj: 1, porous_adj: 1, transparent_adj: 1,
        implicit_adj: 1, efficiency_n: 1, accuracy_n: 1, continuously_adv: 1, climate_term: 1 },
      uygun: function (w) { return w.conf.length > 0 && !!w.gap && w.cat !== 'baglac' && !TESTLER.karis.haric[w.id]; },
      kur: function (w) {
        // Karıştırılan kelime listede varsa ve anlamı hedefle örtüşüyorsa (precise/accurate gibi) iki seçenek de doğru olabilir: alma.
        var synSet = {}; w.syn.forEach(function (s) { synSet[kucuk(synTaban(s))] = 1; });
        var benzer = w.conf.map(synTaban).filter(function (x) {
          if (kucuk(x) === kucuk(w.w) || synSet[kucuk(x)]) return false;
          return !(BY_W[kucuk(x)] || []).some(function (y) {
            var A = anlamParcalari(y), B = anlamParcalari(w);
            return A.some(function (a) { return B.indexOf(a) >= 0; }) || y.syn.some(function (s) { return kucuk(synTaban(s)) === kucuk(w.w); });
          });
        });
        var o = seceneklerKur(w.w, benzer.concat(cumleCeldiricileri(w))); if (!o) return null;
        return { soru: [bosluklu(w, w.gap), h('p', { class: 'cok-kucuk' }, 'Seçenekler sözlük biçiminde.')], o: o, w: w,
          not: 'Karıştırılan: ' + w.conf.join('; ') + '.' };
      } },
    // Yazarak cevaplı türler (30 Ara): seçenek yok, kelimeyi kullanıcı üretir. Karışık teste girmez; FSRS'e gitmez, yalnız test kaydı.
    dinle: { ad: 'Dinle-yaz', ac: 'Kelimeyi dinle, duyduğunu yaz. Telaffuzu ve yazımı birlikte çalıştırır.', yazili: true,
      uygun: function (w) { return sesVar() && sesUygun(w) && yazilabilir(w); },
      kur: function (w) {
        return { soru: [h('p', { class: 'soru-cumle', id: 'yazili-soru' }, 'Duyduğun kelimeyi yaz (' + TUR_AD[w.pos] + ').'),
          h('div', { class: 'satir' },
            h('button', { type: 'button', class: 'btn', id: 'dinle-tekrar', onclick: function () { konus(basKelime(w.w)); } }, '🔊 Yeniden dinle'),
            h('button', { type: 'button', class: 'btn ince', id: 'dinle-yavas', onclick: function () { konus(basKelime(w.w), 0.6); } }, 'Yavaş dinle'))],
          w: w, sesli: true };
      } },
    resim: { ad: 'Resimden kelime', ac: 'Çizime bak, hangi İngilizce kelime olduğunu yaz.', yazili: true,
      // Denemenin iki grubu (PILOT/KONTROL) bu teste girmez: resimli grup fazladan görülmesin, ölçüm bozulmasın.
      uygun: function (w) { return !!RESIMLI_SET[w.id] && yazilabilir(w); },
      kur: function (w) {
        var bas = yazimNormal(basKelime(w.w));
        return { soru: [h('div', { class: 'resim' }, h('img', { src: 'resimler/kelime/' + resimAd(w) + '.svg', alt: soruResimAlt(w), width: 360, height: 180 })),
          h('p', { class: 'soru-cumle', id: 'yazili-soru' }, 'Bu çizim hangi ' + TUR_AD[w.pos] + '? İngilizcesini yaz (' + bas.replace(/ /g, '').length + ' harf).')],
          w: w };
      } },
    // Sesli telaffuz: kelimeyi dinle, mikrofona söyle; tarayıcının tanıdığı metin kelimeyle karşılaştırılır.
    soyle: { ad: 'Sesli telaffuz', ac: 'Kelimeyi dinle, sonra sen söyle. Tarayıcı anlarsa doğru sayılır.', soylemeli: true,
      uygun: function (w) { return tanimaVar() && sesUygun(w) && yazilabilir(w); },
      kur: function (w) {
        return { soru: [h('p', { class: 'soru-kelime', lang: 'en' }, basKelime(w.w), ' ', sesDugmesi(w)),
          h('p', { class: 'kucuk ikincil' }, TUR_AD[w.pos] + ': ' + w.tr),
          h('p', { class: 'soru-cumle', id: 'soyle-soru' }, 'Önce dinle, sonra “Söyle”ye basıp kelimeyi yüksek sesle söyle.')], w: w };
      } },
    // Habersiz yoklama (Bugün'den açılır, seçicide yok): 2–7 gün önce öğrenilen kelimenin Türkçesini görüp İngilizcesini yaz. Resim yok.
    yoklama: { ad: 'Habersiz yoklama', ac: 'Birkaç gün önce öğrendiğin kelimeler: Türkçesini gör, İngilizcesini yaz.', yazili: true,
      uygun: function (w) { return yazilabilir(w); },
      kur: function (w) {
        var bas = yazimNormal(basKelime(w.w));
        return { soru: [h('p', { class: 'soru-kelime' }, w.tr), h('p', { class: 'soru-cumle', id: 'yazili-soru' }, 'Bu ' + TUR_AD[w.pos] + ' İngilizcede ne? (' + bas.replace(/ /g, '').length + ' harf)')], w: w };
      } }
  };
  var TEST_SIRA = ['karma', 'bosluk', 'anlam', 'kelime', 'es', 'baglac', 'edat', 'karis', 'dinle', 'resim', 'soyle'];
  var testSecim = { ty: 'karma', kaynak: 'calisilan', n: 10 };
  var test = null; // { ty, sorular: [], i, dogru, yanlislar: [], cevaplandi }
  function testHavuzu(ty, kaynak) {
    var tipler = ty === 'karma' ? ['bosluk', 'anlam', 'kelime', 'es', 'baglac', 'edat', 'karis'] : [ty];
    var kelimeler = WORDS.filter(function (w) {
      var k = state.cards[w.id];
      if (kaynak === 'calisilan') return !!k;
      if (kaynak === 'zor') return k && (k.lz || k.lapses > 0);
      return true;
    });
    return { tipler: tipler, kelimeler: kelimeler.filter(function (w) { return tipler.some(function (t) { return TESTLER[t].uygun(w); }); }) };
  }
  function soruUret(ty, kaynak, n) {
    var hv = testHavuzu(ty, kaynak), sorular = [], kullanilan = {};
    var adaylar = karistir(hv.kelimeler);
    for (var tur = 0; tur < 3 && sorular.length < n; tur++) {
      for (var i = 0; i < adaylar.length && sorular.length < n; i++) {
        var w = adaylar[i]; if (kullanilan[w.id]) continue;
        var tipler = karistir(hv.tipler.filter(function (t) { return TESTLER[t].uygun(w); }));
        for (var j = 0; j < tipler.length; j++) {
          var s = TESTLER[tipler[j]].kur(w);
          if (s) { s.ty = tipler[j]; sorular.push(s); kullanilan[w.id] = 1; break; }
        }
      }
    }
    return sorular;
  }
  var TEST_AD_EK = { dagarcik: 'Kelime dağarcığı tahmini', yazma: 'Yazarak hatırlama (kart tekrarı)', kok: 'Kök testi', bolum: 'Bölüm alıştırması', deneme: 'Deneme sınavı', gunkarma: 'Günlük karışık alıştırma', resimogren: 'Resimle öğren (resimden hatırlama)' };
  function testlerCiz() {
    var kok = bosalt($('#testler'));
    if (test) { testSoruCiz(kok); return; }
    if (dagarcik) { dagarcikCiz(kok); return; }
    var kutu = h('div', { class: 'kutu' }, h('h2', null, 'Test çöz'),
      h('p', { class: 'kucuk ikincil' }, 'Bir tür seç, sonra Testi başlat. Çoğu türde 5 seçenek var; Dinle-yaz ve Resimden kelimede cevabı yazarsın, Sesli telaffuzda söylersin. Cevaptan hemen sonra açıklama gelir.'));
    var tipKutu = h('div', { class: 'test-secim', role: 'radiogroup', 'aria-label': 'Test türü' });
    if ((testSecim.ty === 'dinle' && !sesVar()) || (testSecim.ty === 'soyle' && !tanimaVar())) testSecim.ty = 'karma';
    TEST_SIRA.forEach(function (t) {
      if (t === 'dinle' && !sesVar()) return; // tarayıcıda ses yoksa bu tür hiç görünmez
      if (t === 'soyle' && !tanimaVar()) return; // konuşma tanıma yoksa sesli telaffuz da görünmez
      var ad = t === 'karma' ? 'Karışık' : TESTLER[t].ad, ac = t === 'karma' ? 'Bütün türlerden karışık sorular.' : TESTLER[t].ac;
      ekle(tipKutu, h('button', { type: 'button', role: 'radio', 'aria-checked': testSecim.ty === t ? 'true' : 'false', class: 'btn' + (testSecim.ty === t ? ' ana' : ''), 'data-tur': t,
        onclick: function () { testSecim.ty = t; testlerCiz(); } }, h('b', null, ad), h('small', null, ac)));
    });
    ekle(kutu, tipKutu);
    var kaynak = h('select', { class: 'secim', 'aria-label': 'Soru kaynağı' },
      h('option', { value: 'calisilan' }, 'Çalıştığım kelimeler'), h('option', { value: 'zor' }, 'Unuttuğum kelimeler'), h('option', { value: 'hepsi' }, 'Bütün liste'));
    kaynak.value = testSecim.kaynak;
    kaynak.addEventListener('change', function () { testSecim.kaynak = kaynak.value; testlerCiz(); });
    var sayi = h('select', { class: 'secim', 'aria-label': 'Soru sayısı' }, [10, 20, 40].map(function (n) { return h('option', { value: n }, n + ' soru'); }));
    sayi.value = String(testSecim.n);
    sayi.addEventListener('change', function () { testSecim.n = parseInt(sayi.value, 10); });
    var hv = testHavuzu(testSecim.ty, testSecim.kaynak);
    ekle(kutu, h('div', { class: 'satir bosluk-ust' }, kaynak, sayi));
    ekle(kutu, h('p', { class: 'kucuk ikincil' }, 'Bu seçimle soru sorulabilecek kelime: ' + hv.kelimeler.length));
    if (hv.kelimeler.length < 5) {
      ekle(kutu, h('p', { class: 'kucuk' }, testSecim.kaynak === 'hepsi' ? 'Bu türde yeterli soru yok.' : 'Bu kaynakta yeterli kelime yok. Önce birkaç kelime çalış ya da bütün listeden çöz.'));
      // Yeni gelen kullanıcı burada takılmasın: tek dokunuşla bütün listeden başlat (30 Ara 18:00).
      if (testSecim.kaynak !== 'hepsi' && testHavuzu(testSecim.ty, 'hepsi').kelimeler.length >= 5) {
        ekle(kutu, h('button', { type: 'button', class: 'btn ana bosluk-ust', id: 'test-hepsi', onclick: function () {
          testSecim.kaynak = 'hepsi';
          var sorular = soruUret(testSecim.ty, 'hepsi', testSecim.n);
          if (!sorular.length) { bildir('Soru üretilemedi.'); return; }
          test = { ty: testSecim.ty, sorular: sorular, i: 0, dogru: 0, yanlislar: [], cevap: null };
          testlerCiz();
        } }, 'Bütün listeden başlat'));
      }
    } else {
      ekle(kutu, h('button', { type: 'button', class: 'btn ana bosluk-ust', id: 'test-basla', onclick: function () {
        var sorular = soruUret(testSecim.ty, testSecim.kaynak, testSecim.n);
        if (!sorular.length) { bildir('Soru üretilemedi.'); return; }
        test = { ty: testSecim.ty, sorular: sorular, i: 0, dogru: 0, yanlislar: [], cevap: null };
        testlerCiz();
      } }, 'Testi başlat'));
    }
    ekle(kok, kutu);
    var sonDg = state.tests.filter(function (t) { return t.ty === 'dagarcik'; }).slice(-1)[0];
    ekle(kok, h('div', { class: 'kutu' }, h('h2', null, 'Kaç kelime biliyorum?'),
      h('p', { class: 'kucuk ikincil' }, 'Listeden ' + DG_GERCEK + ' kelime ve aralarına karışmış ' + DG_SAHTE + ' uydurma kelime gelir; her birine “Biliyorum” ya da “Bilmiyorum” dersin. Sonra “biliyorum” dediklerinden birkaçının anlamı sorulur. Uydurma kelimeye “biliyorum” demek ve anlamı bilememek tahmini düşürür. 3–4 dakika sürer, kartları değiştirmez.'),
      sonDg ? h('p', { class: 'kucuk', id: 'dagarcik-son' }, 'Son tahmin (' + tarihYaz(sonDg.d) + '): ' + dagarcikHavuzu().length + ' kelimeden yaklaşık ' + Math.round(dagarcikHavuzu().length * sonDg.ok / 100) + '.') : null,
      h('button', { type: 'button', class: 'btn bosluk-ust', id: 'dagarcik-basla', onclick: dagarcikBaslat }, 'Tahmini başlat')));
    var son = state.tests.slice(-5).reverse();
    if (son.length) {
      ekle(kok, h('div', { class: 'kutu' }, h('h2', null, 'Son testler'), h('ul', { class: 'notlar' }, son.map(function (t) {
        if (t.ty === 'dagarcik') return h('li', null, tarihYaz(t.d) + ': Kelime dağarcığı tahmini, listenin yaklaşık %' + t.ok + '’i');
        return h('li', null, tarihYaz(t.d) + ': ' + (t.ty === 'karma' ? 'Karışık' : (TESTLER[t.ty] ? TESTLER[t.ty].ad : (TEST_AD_EK[t.ty] || t.ty))) + ', ' + t.ok + '/' + t.n + ' doğru');
      }))));
    }
  }
  /* Kelime dağarcığı tahmini (evet/hayır testi, uydurma kelime düzeltmesi + anlam sınaması).
     Tahmin = N × (h − f) / (1 − f) × v; h: gerçek kelimelere "biliyorum" oranı, f: uydurmalara, v: anlamı sorulanlarda doğru oranı. */
  var DG_GERCEK = 30, DG_SAHTE = 6, DG_SINA = 6;
  var DG_UYDURMA = ['plorbify', 'mantigrate', 'trovulent', 'fendicate', 'glossimate', 'brastical', 'vemorize', 'snolvent', 'cratinous', 'drensify', 'quorbital', 'plimsate'];
  var dagarcik = null; // { asama: 'evet'|'sina'|'son', ogeler: [{w|sahte, evet}], i, sina: [{q, cevap}], j, kayitli }
  function dagarcikHavuzu() { return WORDS.filter(function (w) { return !/\.\.\.|\//.test(w.w); }); }
  function dagarcikBaslat() {
    var gercek = sec(dagarcikHavuzu(), DG_GERCEK).map(function (w) { return { w: w, evet: null }; });
    var sahte = sec(DG_UYDURMA.filter(function (x) { return !BY_W[x]; }), DG_SAHTE).map(function (x) { return { sahte: x, evet: null }; });
    dagarcik = { asama: 'evet', ogeler: karistir(gercek.concat(sahte)), i: 0, sina: [], j: 0 };
    testlerCiz();
  }
  function dagarcikEvet(evet) {
    var d = dagarcik; if (!d || d.asama !== 'evet') return;
    d.ogeler[d.i].evet = evet; d.i++;
    if (d.i >= d.ogeler.length) {
      var bilinen = karistir(d.ogeler.filter(function (o) { return o.w && o.evet; }));
      d.sina = [];
      for (var k = 0; k < bilinen.length && d.sina.length < DG_SINA; k++) { var q = TESTLER.anlam.kur(bilinen[k].w); if (q) d.sina.push({ q: q, cevap: null }); }
      d.asama = d.sina.length ? 'sina' : 'son';
    }
    testlerCiz();
  }
  function dagarcikSina(i) {
    var d = dagarcik; if (!d || d.asama !== 'sina') return;
    d.sina[d.j].cevap = i; d.j++;
    if (d.j >= d.sina.length) d.asama = 'son';
    testlerCiz();
  }
  function dagarcikHesap(d, N) {
    var gercek = d.ogeler.filter(function (o) { return o.w; }), sahte = d.ogeler.filter(function (o) { return o.sahte; });
    var hO = gercek.filter(function (o) { return o.evet; }).length / gercek.length, fO = sahte.length ? sahte.filter(function (o) { return o.evet; }).length / sahte.length : 0;
    var p = fO >= 1 ? 0 : Math.max(0, (hO - fO) / (1 - fO));
    var dogru = d.sina.filter(function (x) { return x.cevap === x.q.o.d; }).length, v = d.sina.length ? dogru / d.sina.length : 1;
    return { yuzde: Math.round(100 * p * v), tahmin: Math.round(N * p * v), sahteEvet: sahte.filter(function (o) { return o.evet; }).length, sahte: sahte.length, sorulan: d.sina.length, dogru: dogru, ham: Math.round(N * hO) };
  }
  function dagarcikCiz(kok) {
    var d = dagarcik, kutu = h('div', { class: 'kutu', id: 'dagarcik' });
    ekle(kutu, h('div', { class: 'satir ara' }, h('h2', null, 'Kaç kelime biliyorum?'),
      d.asama !== 'son' ? h('button', { type: 'button', class: 'btn ince', id: 'dagarcik-birak', onclick: function () { dagarcik = null; testlerCiz(); } }, 'Bırak') : null));
    if (d.asama === 'evet') {
      var o = d.ogeler[d.i];
      ekle(kutu, h('p', { class: 'kucuk ikincil' }, (d.i + 1) + '/' + d.ogeler.length + ' · Anlamını biliyor musun? Emin değilsen “Bilmiyorum” de.'));
      ekle(kutu, h('p', { class: 'soru-kelime', lang: 'en', id: 'dagarcik-kelime' }, o.w ? basKelime(o.w.w) : o.sahte));
      ekle(kutu, h('div', { class: 'satir ikili' },
        h('button', { type: 'button', class: 'btn ana', id: 'dg-evet', onclick: function () { dagarcikEvet(true); } }, 'Biliyorum'),
        h('button', { type: 'button', class: 'btn', id: 'dg-hayir', onclick: function () { dagarcikEvet(false); } }, 'Bilmiyorum')));
    } else if (d.asama === 'sina') {
      var x = d.sina[d.j];
      ekle(kutu, h('p', { class: 'kucuk ikincil' }, 'Biliyorum dediklerinden: ' + (d.j + 1) + '/' + d.sina.length));
      ekle(kutu, x.q.soru);
      var secs = h('div', { class: 'secenekler', role: 'group', 'aria-label': 'Seçenekler' });
      x.q.o.s.forEach(function (m, i) { ekle(secs, h('button', { type: 'button', class: 'secenek', 'data-i': i, onclick: function () { dagarcikSina(i); } }, h('span', { class: 'harf' }, HARF[i] + ')'), ' ', m)); });
      ekle(kutu, secs);
    } else {
      var N = dagarcikHavuzu().length, r = dagarcikHesap(d, N);
      if (!d.kayitli) { state.tests.push({ d: bugun(), ty: 'dagarcik', n: 100, ok: r.yuzde }); /* yüzde: eski kayıt sınırı (n ≤ 500) bozulmasın */ if (state.tests.length > 500) state.tests = state.tests.slice(-500); d.kayitli = true; kaydet(); }
      ekle(kutu, h('p', { class: 'buyuk', id: 'dagarcik-sonuc' }, 'Listedeki ' + N + ' kelimeden yaklaşık ', h('b', null, String(r.tahmin)), '’ini biliyorsun.'));
      var not = h('ul', { class: 'notlar' }, h('li', null, '“Biliyorum” dediğin gerçek kelime oranı ' + N + ' kelimede yaklaşık ' + r.ham + ' eder.'),
        h('li', null, 'Uydurma kelimelere “biliyorum” dediğin: ' + r.sahteEvet + '/' + r.sahte + (r.sahteEvet ? '. Bu, tahmini aşağı çekti; emin olmadığında “Bilmiyorum” demek daha doğru sonuç verir.' : '. İyi: tahmin güvenilir.')),
        r.sorulan ? h('li', null, 'Anlamı sorulan ' + r.sorulan + ' kelimeden ' + r.dogru + '’ini bildin' + (r.dogru < r.sorulan ? '; tahmin bu oranla düzeltildi.' : '.')) : null);
      ekle(kutu, not);
      var uy = d.ogeler.filter(function (o) { return o.sahte; }).map(function (o) { return o.sahte; });
      ekle(kutu, h('p', { class: 'cok-kucuk ikincil' }, 'Uydurma kelimeler: ' + uy.join(', ') + '. Tek seferlik tahmin ±%15 oynayabilir; birkaç hafta arayla tekrarla, gidişe bak.'));
      ekle(kutu, h('button', { type: 'button', class: 'btn bosluk-ust', id: 'dagarcik-kapat', onclick: function () { dagarcik = null; testlerCiz(); } }, 'Testlere dön'));
    }
    ekle(kok, kutu);
  }
  function testSoruCiz(kok) {
    var s = test.sorular[test.i];
    if (!s) { testSonuCiz(kok); return; }
    var kutu = h('div', { class: 'kutu' });
    ekle(kutu, h('div', { class: 'satir ara' }, h('span', { class: 'kucuk ikincil' }, 'Soru ' + (test.i + 1) + '/' + test.sorular.length + ' · ' + TESTLER[s.ty].ad + ' · doğru ' + test.dogru),
      h('button', { type: 'button', class: 'btn ince', onclick: function () { test = null; testlerCiz(); } }, 'Testi bırak')));
    ekle(kutu, s.soru);
    if (TESTLER[s.ty].yazili) { yaziliSoruCiz(kutu, s); ekle(kok, kutu); return; }
    if (TESTLER[s.ty].soylemeli) { soyleSoruCiz(kutu, s); ekle(kok, kutu); return; }
    var secs = h('div', { class: 'secenekler', role: 'group', 'aria-label': 'Seçenekler' });
    s.o.s.forEach(function (m, i) {
      var b = h('button', { type: 'button', class: 'secenek', 'data-i': i, onclick: function () { cevapla(i); } }, h('span', { class: 'harf' }, HARF[i] + ')'), ' ', h('span', { lang: ingilizceMi(m) ? 'en' : null }, m));
      if (test.cevap !== null) {
        b.disabled = true;
        if (i === s.o.d) b.classList.add('dogru');
        else if (i === test.cevap) b.classList.add('yanlis');
      }
      ekle(secs, b);
    });
    ekle(kutu, secs);
    if (test.cevap !== null) {
      var w = s.w, dogruMu = test.cevap === s.o.d;
      var ac = h('div', { class: 'aciklama', role: 'status' }, h('p', null, h('b', null, dogruMu ? 'Doğru. ' : 'Yanlış. '), 'Cevap: ' + HARF[s.o.d] + ') ' + s.o.s[s.o.d]));
      ekle(ac, h('p', null, h('b', { lang: 'en' }, w.w), ' (' + TUR_AD[w.pos] + '): ' + w.tr));
      if (s.not) ekle(ac, h('p', { class: 'kucuk' }, s.not));
      if (ESYAZIM[w.id]) ekle(ac, esyazimNot(w));
      if (!dogruMu) {
        var secilen = s.o.s[test.cevap], sw = (BY_W[kucuk(secilen)] || [])[0] || WORDS.filter(function (x) { return x.tr === secilen; })[0];
        if (sw && sw.id !== w.id) ekle(ac, h('p', { class: 'kucuk' }, 'Senin seçtiğin “' + sw.w + '”: ' + sw.tr));
      }
      ekle(ac, ornekCumle(w)); ekle(ac, h('p', { class: 'ceviri' }, w.extr));
      ekle(kutu, ac);
      ekle(kutu, h('button', { type: 'button', class: 'btn ana bosluk-ust', id: 'sonraki', onclick: function () { test.i++; test.cevap = null; testlerCiz(); } },
        test.i + 1 < test.sorular.length ? 'Sonraki soru' : 'Sonucu gör'));
    }
    ekle(kok, kutu);
    var odak = test.cevap !== null ? $('#sonraki') : null;
    if (odak) odak.focus();
  }
  /* Yazarak cevaplı test sorusu. test.ys: { girdi, uyari, ipucu, sonuc } */
  function yaziliSoruCiz(kutu, s) {
    var w = s.w, ys = test.ys || (test.ys = { girdi: '', uyari: '', ipucu: false, sonuc: null, calindi: false });
    if (s.sesli && !ys.calindi && !ys.sonuc) { ys.calindi = true; konus(basKelime(w.w)); }
    var bas = yazimNormal(basKelime(w.w));
    if (!ys.sonuc) {
      if (ys.uyari) ekle(kutu, h('p', { class: 'kucuk yazma-uyari', id: 'yazili-uyari', role: 'status' }, ys.uyari));
      var girdi = h('input', { type: 'text', id: 'yazili-girdi', class: 'yazma-girdi', lang: 'en', autocomplete: 'off', autocapitalize: 'off', autocorrect: 'off', spellcheck: 'false',
        enterkeyhint: 'done', maxlength: 60, 'aria-labelledby': 'yazili-soru', placeholder: 'İngilizcesi…' });
      girdi.value = ys.girdi;
      girdi.addEventListener('input', function () { ys.girdi = girdi.value; });
      ekle(kutu, h('form', { class: 'yazma-form', id: 'yazili-form', onsubmit: function (e) { e.preventDefault(); yaziliKontrol(girdi.value); } },
        girdi, h('button', { type: 'submit', class: 'btn ana', id: 'yazili-kontrol' }, 'Kontrol et')));
      if (ys.ipucu) ekle(kutu, h('p', { class: 'kucuk', id: 'yazili-ipucu' }, 'İlk harf: ', h('b', { lang: 'en' }, bas.charAt(0)), ' · ' + bas.replace(/ /g, '').length + ' harf'));
      ekle(kutu, h('div', { class: 'satir' },
        ys.ipucu ? null : h('button', { type: 'button', class: 'btn ince', id: 'yazili-harf', onclick: function () { ys.ipucu = true; testlerCiz(); } }, 'İlk harfi göster'),
        h('button', { type: 'button', class: 'btn ince', id: 'yazili-bilmiyorum', onclick: function () { yaziliKontrol(''); } }, 'Bilmiyorum')));
      ekle(kutu, h('p', { class: 'cok-kucuk ikincil' }, (s.ty === 'dinle' ? 'Dinle-yazda yazım da ölçülür: küçük bir yazım hatası yanlış sayılır.' :
        'Küçük bir yazım hatası doğru sayılır, doğrusu gösterilir.') + ' İlk harfe bakarsan bulsan da doğru sayılmaz.'));
      setTimeout(function () { var x = document.getElementById('yazili-girdi'); if (x && document.activeElement !== x) try { x.focus({ preventScroll: true }); } catch (e) { /* geç */ } }, 0);
      return;
    }
    var r = ys.sonuc, dogruMu = r.sayildi;
    var metin = { dogru: 'Doğru.', yazim: s.ty === 'dinle' ? 'Neredeyse: yazım hatası var.' : 'Doğru, küçük bir yazım hatasıyla.', es: 'Uyan bir kelime ama sorulan başka.', yanlis: 'Yanlış.', bos: 'Bilemedin.' }[r.tip];
    var ac = h('div', { class: 'aciklama yazma-sonuc ' + (dogruMu ? 'dogru' : 'yanlis'), role: 'status', id: 'yazili-sonuc' },
      h('p', null, h('b', null, (r.ipucu && (r.tip === 'dogru' || r.tip === 'yazim') ? 'Buldun, ama ilk harf yardımıyla: doğru sayılmadı.' : metin)), r.girdi ? [' Senin yazdığın: ', h('span', { lang: 'en', class: 'yazilan' }, r.girdi), '.'] : null),
      h('p', null, h('b', { lang: 'en' }, w.w), ' (' + TUR_AD[w.pos] + '): ' + w.tr, ' ', sesDugmesi(w)));
    ekle(ac, ornekCumle(w)); ekle(ac, h('p', { class: 'ceviri' }, w.extr));
    ekle(kutu, ac);
    ekle(kutu, h('button', { type: 'button', class: 'btn ana bosluk-ust', id: 'sonraki', onclick: function () { test.i++; test.cevap = null; test.ys = null; testlerCiz(); } },
      test.i + 1 < test.sorular.length ? 'Sonraki soru' : 'Sonucu gör'));
    setTimeout(function () { var b = document.getElementById('sonraki'); if (b) try { b.focus({ preventScroll: true }); } catch (e) { /* geç */ } }, 0);
  }
  /* Yazılan cevabı değerlendir. Doğru sayılan: tam doğru; resimde küçük yazım hatası da. İlk harf ipucuyla bulunan doğru sayılmaz. */
  function yaziliKontrol(girdi) {
    if (!test || test.cevap !== null || !test.ys) return;
    var s = test.sorular[test.i], ys = test.ys, r = yazimDegerlendir(s.w, girdi);
    if (r.tip === 'es' && !ys.uyari) {
      ys.uyari = '“' + String(girdi).trim().slice(0, 40) + '” da uyan bir kelime, ama sorulan başka. Bir kez daha dene.';
      ys.ipucu = true; ys.girdi = ''; testlerCiz(); return;
    }
    var bildi = r.tip === 'dogru' || (r.tip === 'yazim' && s.ty !== 'dinle');
    r.ipucu = ys.ipucu; r.sayildi = bildi && !ys.ipucu; r.girdi = String(girdi).trim().slice(0, 60);
    ys.sonuc = r; test.cevap = r.sayildi ? 1 : 0;
    if (r.sayildi) test.dogru++; else if (test.yanlislar.indexOf(s.w.id) < 0) test.yanlislar.push(s.w.id);
    testlerCiz();
    if (s.ty !== 'dinle') konus(basKelime(s.w.w));
  }
  /* Sesli telaffuz sorusu. test.ss: { deneme, durum, duyulan, sonuc } durum: bos | dinliyor | anlasilmadi | izin | hata */
  var tanima = null;
  function tanimaDurdur() { if (tanima) { try { tanima.abort(); } catch (e) { /* geç */ } tanima = null; } }
  function soyleSoruCiz(kutu, s) {
    var w = s.w, ss = test.ss || (test.ss = { deneme: 0, durum: 'bos', duyulan: [], sonuc: null, calindi: false });
    if (!ss.calindi && !ss.sonuc) { ss.calindi = true; konus(basKelime(w.w)); }
    if (!ss.sonuc) {
      var mesaj = { dinliyor: 'Dinliyorum… kelimeyi şimdi söyle.', anlasilmadi: 'Anlaşılmadı' + (ss.duyulan.length ? ' (duyulan: “' + ss.duyulan[0] + '”)' : '') + '. Bir daha dene.',
        izin: 'Mikrofon izni yok. Tarayıcıdan izin verip yeniden dene ya da soruyu geç.', hata: 'Ses tanınamadı (bağlantı ya da mikrofon). Yeniden dene ya da soruyu geç.' }[ss.durum];
      if (mesaj) ekle(kutu, h('p', { class: 'kucuk yazma-uyari', id: 'soyle-durum', role: 'status' }, mesaj));
      ekle(kutu, h('div', { class: 'satir' },
        h('button', { type: 'button', class: 'btn ana', id: 'soyle-basla', disabled: ss.durum === 'dinliyor' ? true : null, onclick: soyleBaslat }, '🎤 Söyle' + (ss.deneme ? ' (' + (ss.deneme + 1) + '/3)' : '')),
        h('button', { type: 'button', class: 'btn ince', id: 'soyle-gec', onclick: function () { soyleSonuc(null); } }, 'Geç')));
      ekle(kutu, h('p', { class: 'cok-kucuk ikincil' }, 'Üç denemede anlaşılmazsa yanlış sayılır. “Geç” dediğin soru puana girmez. Tarayıcın sesi tanımak için internete gönderebilir.'));
      return;
    }
    var r = ss.sonuc;
    var ac = h('div', { class: 'aciklama yazma-sonuc ' + (r.atla ? '' : r.ok ? 'dogru' : 'yanlis'), role: 'status', id: 'soyle-sonuc' },
      h('p', null, h('b', null, r.atla ? 'Geçildi, puana girmedi.' : r.ok ? 'Anlaşıldı, doğru.' : 'Üç denemede anlaşılmadı.'),
        r.duyulan ? [' Duyulan: ', h('span', { lang: 'en', class: 'yazilan' }, r.duyulan), '.'] : null),
      h('p', null, h('b', { lang: 'en' }, w.w), ' (' + TUR_AD[w.pos] + '): ' + w.tr, ' ', sesDugmesi(w)));
    ekle(ac, ornekCumle(w)); ekle(ac, h('p', { class: 'ceviri' }, w.extr));
    ekle(kutu, ac);
    ekle(kutu, h('button', { type: 'button', class: 'btn ana bosluk-ust', id: 'sonraki', onclick: function () { test.i++; test.cevap = null; test.ss = null; testlerCiz(); } },
      test.i + 1 < test.sorular.length ? 'Sonraki soru' : 'Sonucu gör'));
  }
  function soyleBaslat() {
    if (!test || !test.ss || test.ss.sonuc || !tanimaVar()) return;
    var s = test.sorular[test.i], ss = test.ss, R = tanimaSinifi(), bitti = false;
    tanimaDurdur(); sesiDurdur();
    try {
      var t = new R(); tanima = t;
      t.lang = state.settings.voice || 'en-GB'; t.maxAlternatives = 5; t.interimResults = false; t.continuous = false;
      t.onresult = function (e) {
        bitti = true; var alt = [];
        try { var r0 = e.results[0]; for (var i = 0; i < r0.length; i++) alt.push(String(r0[i].transcript || '').trim()); } catch (x) { /* geç */ }
        soyleDegerlendir(s, alt);
      };
      t.onerror = function (e) {
        bitti = true; if (test && test.ss === ss && !ss.sonuc) {
          var k = e && e.error;
          if (k === 'no-speech' || k === 'nomatch') soyleDegerlendir(s, []);
          else { ss.durum = (k === 'not-allowed' || k === 'service-not-allowed') ? 'izin' : 'hata'; testlerCiz(); }
        }
      };
      t.onend = function () { tanima = null; if (!bitti && test && test.ss === ss && !ss.sonuc) soyleDegerlendir(s, []); };
      ss.durum = 'dinliyor'; testlerCiz();
      t.start();
    } catch (e) { ss.durum = 'hata'; tanima = null; testlerCiz(); }
  }
  /* Tanınan seçeneklerden biri kelimeyle (küçük yazım farkıyla) uyuşuyorsa doğru. */
  function soyleUyar(w, alt) {
    // Tanınan cümlenin içinde kelime kadar uzun her ardışık parça denenir; "carry out" gibi çok kelimeli ifadeler de bulunur (30 Ara 18:00).
    var uzun = basKelime(w.w).trim().split(/\s+/).length;
    return alt.some(function (a) {
      var p = a.replace(/[.,!?]/g, ' ').trim().split(/\s+/), adaylar = [a.replace(/[.,!?]/g, '')];
      for (var n = 1; n <= uzun; n++) for (var i = 0; i + n <= p.length; i++) adaylar.push(p.slice(i, i + n).join(' '));
      return adaylar.some(function (x) { var r = yazimDegerlendir(w, x); return r.tip === 'dogru' || r.tip === 'yazim'; });
    });
  }
  function soyleDegerlendir(s, alt) {
    if (!test || !test.ss || test.ss.sonuc || test.sorular[test.i] !== s) return;
    var ss = test.ss; ss.deneme++; ss.duyulan = alt.filter(Boolean);
    if (soyleUyar(s.w, ss.duyulan)) { soyleSonuc({ ok: true, duyulan: ss.duyulan[0] || '' }); return; }
    if (ss.deneme >= 3) { soyleSonuc({ ok: false, duyulan: ss.duyulan[0] || '' }); return; }
    ss.durum = 'anlasilmadi'; testlerCiz();
  }
  function soyleSonuc(r) {
    if (!test || !test.ss || test.ss.sonuc) return;
    tanimaDurdur();
    var s = test.sorular[test.i];
    test.ss.sonuc = r || { atla: true };
    if (!r) { test.atlanan = (test.atlanan || 0) + 1; test.cevap = 0; }
    else { test.cevap = r.ok ? 1 : 0; if (r.ok) test.dogru++; else if (test.yanlislar.indexOf(s.w.id) < 0) test.yanlislar.push(s.w.id); }
    testlerCiz();
  }
  function cevapla(i) {
    if (!test || test.cevap !== null) return;
    if (TESTLER[test.sorular[test.i].ty].yazili || TESTLER[test.sorular[test.i].ty].soylemeli) return;
    var s = test.sorular[test.i];
    test.cevap = i;
    if (i === s.o.d) test.dogru++; else if (test.yanlislar.indexOf(s.w.id) < 0) test.yanlislar.push(s.w.id);
    testlerCiz();
  }
  function testSonuCiz(kok) {
    var sayilanN = test.sorular.length - (test.atlanan || 0);
    if (!test.kayitli) {
      tanimaDurdur();
      if (sayilanN > 0) state.tests.push({ d: bugun(), ty: test.ty, n: sayilanN, ok: test.dogru });
      if (state.tests.length > 500) state.tests = state.tests.slice(-500);
      test.kayitli = true; kaydet();
    }
    var g = bugun();
    var calisilan = test.yanlislar.filter(function (id) { return state.cards[id] && state.cards[id].due > g; });
    var kutu = h('div', { class: 'kutu' }, h('h2', null, 'Sonuç: ' + test.dogru + '/' + sayilanN),
      h('p', null, sayilanN ? 'Başarı: %' + Math.round(100 * test.dogru / sayilanN) : 'Bütün soruları geçtin; puan yok.'),
      test.atlanan ? h('p', { class: 'cok-kucuk ikincil' }, test.atlanan + ' soruyu geçtin, puana girmedi.') : null,
      test.ty === 'yoklama' ? h('p', { class: 'kucuk' }, test.dogru === sayilanN ? 'Birkaç gün sonra da hatırladın: bu kelimeler oturuyor.' : 'Unuttuğun kelimeler birkaç gün içinde silinmeye başlamış; aşağıdan bugünkü tekrara ekleyebilirsin.') : null);
    if (test.yanlislar.length) {
      ekle(kutu, h('p', { class: 'kucuk' }, 'Yanlış yaptığın kelimeler: ' + test.yanlislar.map(function (id) { return BY_ID[id].w; }).join(', ')));
      if (!calisilan.length) ekle(kutu, h('p', { class: 'cok-kucuk' }, 'Bu kelimeler zaten bugünkü tekrarında.'));
      if (calisilan.length) ekle(kutu, h('button', { type: 'button', class: 'btn ana', id: 'yanlis-tekrar', onclick: function (e) {
        calisilan.forEach(function (id) { state.cards[id].due = g; });
        kaydet(); e.target.disabled = true; e.target.textContent = calisilan.length + ' kelime bugünkü tekrara eklendi';
      } }, 'Yanlışları bugün tekrar et (' + calisilan.length + ')'));
      var yeniOlan = test.yanlislar.filter(function (id) { return !state.cards[id]; }).length;
      if (yeniOlan) ekle(kutu, h('p', { class: 'cok-kucuk' }, yeniOlan + ' kelimeyi henüz çalışmadın; sırası gelince yeni kelime olarak öğreneceksin.'));
    }
    ekle(kutu, h('div', { class: 'satir bosluk-ust' },
      h('button', { type: 'button', class: 'btn', id: 'yeni-test', onclick: function () { test = null; testlerCiz(); } }, 'Yeni test'),
      test.gunluk ? h('button', { type: 'button', class: 'btn ana', id: 'bugune-don', onclick: function () { test = null; sekmeGit('bugun'); } }, 'Bugünün adımlarına dön') : null));
    ekle(kok, kutu);
  }

  // ---------- Kökler ----------
  var kokTest = null;
  var KOK_TUR = { 'önek': 'Önekler (başa gelenler)', 'sonek': 'Sonekler (sona gelenler)', 'kök': 'Kökler' };
  function koklerCiz() {
    var kok = bosalt($('#kokler'));
    if (kokTest) { kokTestCiz(kok); return; }
    ekle(kok, h('div', { class: 'kutu' }, h('h2', null, 'Kökler ve ekler'),
      h('p', { class: 'kucuk ikincil' }, 'Bilmediğin bir kelimeyi sınavda çözmenin en hızlı yolu parçalarına bakmaktır. Mavi kelimeler listede var; dokununca kartı açılır.'),
      ROOTS.length >= 5 ? h('button', { type: 'button', class: 'btn ana', id: 'kok-test', onclick: function () { kokTest = { sorular: kokSorulari(10), i: 0, dogru: 0, cevap: null }; koklerCiz(); } }, 'Eklerle 10 soruluk test') : null));
    Object.keys(KOK_TUR).forEach(function (t) {
      var grup = ROOTS.filter(function (r) { return r.t === t; });
      if (!grup.length) return;
      var kap = h('div', { class: 'kok-grup' });
      grup.forEach(function (r) {
        ekle(kap, h('div', { class: 'kok' }, h('b', null, r.a), ' ', r.m, h('div', null, r.ex.map(function (x) {
          var w = (BY_W[kucuk(x)] || [])[0];
          return w ? h('button', { type: 'button', class: 'cip', onclick: function () { kartModal(w); } }, x) : h('span', { class: 'cip' }, x);
        }))));
      });
      ekle(kok, h('div', { class: 'kutu' }, h('h3', null, KOK_TUR[t] + ' (' + grup.length + ')'), kap));
    });
  }
  function kokSorulari(n) {
    var sorular = [];
    karistir(ROOTS).forEach(function (r) {
      if (sorular.length >= n) return;
      var c = karistir(ROOTS.filter(function (x) { return x.a !== r.a && kucuk(x.m) !== kucuk(r.m); })).map(function (x) { return x.m; });
      var o = seceneklerKur(r.m, c);
      if (o) sorular.push({ r: r, o: o });
    });
    return sorular;
  }
  function kokTestCiz(kok) {
    var t = kokTest, s = t.sorular[t.i];
    var kutu = h('div', { class: 'kutu' });
    if (!s) {
      if (!t.kayitli) { state.tests.push({ d: bugun(), ty: 'kok', n: t.sorular.length, ok: t.dogru }); t.kayitli = true; kaydet(); }
      ekle(kutu, [h('h2', null, 'Sonuç: ' + t.dogru + '/' + t.sorular.length),
        h('div', { class: 'satir' }, h('button', { type: 'button', class: 'btn ana', onclick: function () { kokTest = { sorular: kokSorulari(10), i: 0, dogru: 0, cevap: null }; koklerCiz(); } }, 'Yeniden'),
          h('button', { type: 'button', class: 'btn', onclick: function () { kokTest = null; koklerCiz(); } }, 'Listeye dön'))]);
      ekle(kok, kutu); return;
    }
    ekle(kutu, h('div', { class: 'satir ara' }, h('span', { class: 'kucuk ikincil' }, 'Soru ' + (t.i + 1) + '/' + t.sorular.length),
      h('button', { type: 'button', class: 'btn ince', onclick: function () { kokTest = null; koklerCiz(); } }, 'Bırak')));
    ekle(kutu, h('p', { class: 'soru-cumle' }, '“', h('b', null, s.r.a), '” ne anlama gelir?'));
    if (s.r.ex.length) ekle(kutu, h('p', { class: 'cok-kucuk' }, 'Örnekler: ' + s.r.ex.slice(0, 3).join(', ')));
    var secs = h('div', { class: 'secenekler' });
    s.o.s.forEach(function (m, i) {
      var b = h('button', { type: 'button', class: 'secenek', onclick: function () {
        if (t.cevap !== null) return; t.cevap = i; if (i === s.o.d) t.dogru++; koklerCiz();
      } }, h('span', { class: 'harf' }, HARF[i] + ')'), ' ', m);
      if (t.cevap !== null) { b.disabled = true; if (i === s.o.d) b.classList.add('dogru'); else if (i === t.cevap) b.classList.add('yanlis'); }
      ekle(secs, b);
    });
    ekle(kutu, secs);
    if (t.cevap !== null) {
      ekle(kutu, h('div', { class: 'aciklama' }, h('b', null, s.r.a), ' (' + s.r.t + '): ' + s.r.m + '. Örnek: ' + s.r.ex.join(', ')));
      var sonraki = h('button', { type: 'button', class: 'btn ana bosluk-ust', id: 'kok-sonraki', onclick: function () { t.i++; t.cevap = null; koklerCiz(); } }, 'Sonraki');
      ekle(kutu, sonraki);
    }
    ekle(kok, kutu);
    if (t.cevap !== null) sonraki.focus();
  }

  // ---------- İlerleme ----------
  function oran(ok, n) { return n ? Math.round(100 * ok / n) : null; }
  function yuzdeYaz(x) { return x === null ? '–' : '%' + x; }
  function grupIstatistik(ids) {
    var ogrenilen = 0, s = 0, ilkN = 0, ilkOk = 0, tumN = 0, tumOk = 0, ilkGor = {};
    ids.forEach(function (id) { var k = state.cards[id]; if (k) { ogrenilen++; s += k.s; } });
    state.log.forEach(function (e) {
      if (ids.indexOf(e[1]) < 0 || e[4] !== 'r' || e[3] < 1) return;
      tumN++; if (e[2] > 1) tumOk++;
      if (!ilkGor[e[1]]) { ilkGor[e[1]] = 1; ilkN++; if (e[2] > 1) ilkOk++; }
    });
    return { ogrenilen: ogrenilen, ortS: ogrenilen ? s / ogrenilen : null, ilkN: ilkN, ilk: oran(ilkOk, ilkN), tumN: tumN, tum: oran(tumOk, tumN) };
  }
  function cubukGrafik(degerler, etiketler, renk) {
    var max = Math.max.apply(null, degerler.concat([1]));
    var kap = h('div', { class: 'cubuklar' });
    kap.style.gridTemplateColumns = 'repeat(' + degerler.length + ', 1fr)';
    degerler.forEach(function (v, i) {
      var c = h('div');
      c.style.height = Math.round(100 * v / max) + '%';
      if (renk) c.style.background = renk;
      ekle(kap, h('div', { class: 'cubuk', title: etiketler[i] + ': ' + v }, h('span', null, String(v)), c, h('span', null, etiketler[i])));
    });
    return kap;
  }
  function ilerlemeCiz() {
    var kok = bosalt($('#ilerleme')), g = bugun();
    var ids = Object.keys(state.cards).filter(function (id) { return BY_ID[id]; });
    var olgunS = ids.filter(function (id) { return olgun(state.cards[id]); }).length;
    var zor = ids.filter(function (id) { return state.cards[id].lz; }).length;
    var son30 = state.log.filter(function (e) { return e[4] === 'r' && e[0] > g - 30; });
    var hatirlama = oran(son30.filter(function (e) { return e[2] > 1; }).length, son30.length);
    ekle(kok, h('div', { class: 'sayilar' },
      h('div', { class: 'sayi' }, h('b', null, ids.length + '/' + WORDS.length), h('span', null, 'görülen')),
      h('div', { class: 'sayi' }, h('b', null, String(olgunS)), h('span', null, 'oturmuş (21+ gün)')),
      h('div', { class: 'sayi' }, h('b', null, yuzdeYaz(hatirlama)), h('span', null, 'son 30 gün hatırlama')),
      h('div', { class: 'sayi' }, h('b', null, String(zor)), h('span', null, 'zor kelime'))));
    ekle(kok, denemeOzetKutusu());
    ekle(kok, olcumKutusu(g, hatirlama, son30.length));
    if (son30.length) ekle(kok, h('p', { class: 'cok-kucuk' }, 'Hedef hatırlama oranı %' + Math.round(state.settings.retention * 100) + '. Gerçek oran bunun çok altındaysa günlük yeni kelime sayısını azalt.'));

    var ileri = [], etk = [];
    for (var i = 0; i < 7; i++) {
      ileri.push(ids.filter(function (id) { var d = state.cards[id].due; return i === 0 ? d <= g : d === g + i; }).length);
      etk.push(i === 0 ? 'bugün' : tarihYaz(g + i).split(' ')[0] + ' ' + tarihYaz(g + i).split(' ')[1].slice(0, 3));
    }
    ekle(kok, h('div', { class: 'kutu' }, h('h2', null, 'Önümüzdeki 7 günün tekrarları'), cubukGrafik(ileri, etk)));

    var gecmis = [], getk = [];
    for (var j = 13; j >= 0; j--) { var d = state.daily[g - j]; gecmis.push(d ? d.n + d.r : 0); getk.push(String(new Date((g - j) * GUN_MS).getUTCDate())); }
    ekle(kok, h('div', { class: 'kutu' }, h('h2', null, 'Son 14 gün çalışılan kart'), cubukGrafik(gecmis, getk, '#15803d')));

    var tablo = h('table', null, h('thead', null, h('tr', null, h('th', null, 'Tür'), h('th', null, 'Görülen'), h('th', null, 'Oturmuş'))));
    var tb = h('tbody');
    Object.keys(KAT_AD).forEach(function (c) {
      var hepsi = WORDS.filter(function (w) { return w.cat === c; });
      var gor = hepsi.filter(function (w) { return state.cards[w.id]; }).length;
      var ol = hepsi.filter(function (w) { return olgun(state.cards[w.id]); }).length;
      ekle(tb, h('tr', null, h('td', null, KAT_AD[c]), h('td', null, gor + '/' + hepsi.length), h('td', null, String(ol))));
    });
    ekle(tablo, tb);
    ekle(kok, h('div', { class: 'kutu' }, h('h2', null, 'Türlere göre'), h('div', { class: 'tablo-kap' }, tablo)));

    var p = grupIstatistik(PILOT), k = grupIstatistik(KONTROL);
    var pt = h('table', null, h('thead', null, h('tr', null, h('th', null, ''), h('th', null, 'Resimli (20)'), h('th', null, 'Resimsiz (20)'))),
      h('tbody', null,
        h('tr', null, h('td', null, 'Öğrenilen'), h('td', null, String(p.ogrenilen)), h('td', null, String(k.ogrenilen))),
        h('tr', null, h('td', null, 'İlk tekrarda hatırlama'), h('td', null, yuzdeYaz(p.ilk) + ' (' + p.ilkN + ')'), h('td', null, yuzdeYaz(k.ilk) + ' (' + k.ilkN + ')')),
        h('tr', null, h('td', null, 'Bütün tekrarlarda hatırlama'), h('td', null, yuzdeYaz(p.tum) + ' (' + p.tumN + ')'), h('td', null, yuzdeYaz(k.tum) + ' (' + k.tumN + ')')),
        h('tr', null, h('td', null, 'Ortalama kararlılık'), h('td', null, p.ortS === null ? '–' : sureYaz(Math.round(p.ortS))), h('td', null, k.ortS === null ? '–' : sureYaz(Math.round(k.ortS))))));
    var yorum;
    if (!state.settings.pilot) yorum = 'Resim denemesi kapalı.';
    else if (p.ilkN < 15 || k.ilkN < 15) yorum = 'Karşılaştırma için her grupta en az 15 ilk tekrar gerekiyor. Şimdilik veri birikiyor.';
    else {
      var fark = p.ilk - k.ilk;
      yorum = fark >= 10 ? 'Resimli kelimeleri ilk tekrarda ' + fark + ' puan daha iyi hatırlıyorsun. Resimler sende işe yarıyor gibi görünüyor.'
        : fark <= -10 ? 'Resimli kelimeleri daha kötü hatırlıyorsun (' + (-fark) + ' puan). Resimler dikkat dağıtıyor olabilir.'
        : 'İki grup arasında belirgin bir fark yok (' + (fark >= 0 ? '+' : '') + fark + ' puan). Resim çizmeye zaman harcamaya değmeyebilir.';
    }
    ekle(kok, h('div', { class: 'kutu' }, h('h2', null, 'Resim denemesi'),
      h('p', { class: 'kucuk ikincil' }, '20 kelimenin kart arkasında çizim var, onlara denk 20 kelimede yok. İki grup aynı günlerde öğretilir. Sık kelimelere eklenen resimler bu iki gruba dokunmaz.'),
      h('div', { class: 'tablo-kap' }, pt), h('p', { class: 'kucuk' }, yorum)));

    var testOzet = {};
    state.tests.forEach(function (t) { var o = testOzet[t.ty] = testOzet[t.ty] || { n: 0, ok: 0, adet: 0 }; o.n += t.n; o.ok += t.ok; o.adet++; });
    if (state.tests.length) {
      ekle(kok, h('div', { class: 'kutu' }, h('h2', null, 'Testler'), h('ul', { class: 'notlar' }, Object.keys(testOzet).map(function (ty) {
        var o = testOzet[ty], ad = ty === 'karma' ? 'Karışık' : ty === 'kok' ? 'Ekler' : (TESTLER[ty] ? TESTLER[ty].ad : (TEST_AD_EK[ty] || ty));
        if (ty === 'dagarcik') return h('li', null, ad + ': ' + o.adet + ' kez, son tahmin yukarıda');
        return h('li', null, ad + ': ' + o.adet + ' test, ' + yuzdeYaz(oran(o.ok, o.n)) + ' doğru');
      }))));
    }
    ekle(kok, ayarlar());
  }
  /* Ölçülen bilgi (30 Ara 19:00): kendi puanın yanında sitenin karar verdiği yazılı/sesli ölçümler, son 30 gün. */
  var OLCUM_TURLER = [['yazma', 'Yazarak hatırlama (kart tekrarı)'], ['yoklama', 'Habersiz yoklama'], ['dinle', 'Dinle-yaz'], ['resim', 'Resimden kelime'], ['resimogren', 'Resimle öğren (hatırlama)'], ['soyle', 'Sesli telaffuz']];
  function olcumKutusu(g, kendiOran, kendiN) {
    var kutu = h('div', { class: 'kutu', id: 'olcum' }, h('h2', null, 'Ölçülen bilgi (son 30 gün)'));
    var satirlar = [];
    OLCUM_TURLER.forEach(function (x) {
      var n = 0, ok = 0;
      state.tests.forEach(function (t) { if (t.ty === x[0] && t.d > g - 30) { n += t.n; ok += t.ok; } });
      if (n) satirlar.push(h('tr', { 'data-tur': x[0] }, h('td', null, x[1]), h('td', null, yuzdeYaz(oran(ok, n)) + ' (' + ok + '/' + n + ')')));
    });
    var dg = state.tests.filter(function (t) { return t.ty === 'dagarcik'; }).slice(-1)[0];
    if (!satirlar.length && !dg) {
      ekle(kutu, h('p', { class: 'kucuk ikincil' }, 'Burada kelimeyi gerçekten bilip bilmediğin görünür: kart tekrarında yazarak hatırlama, Sorular\'daki dinle-yaz, resimden kelime, sesli telaffuz ve Bugün\'deki habersiz yoklama. Kararı site verir, kendi puanın değil.'));
      return kutu;
    }
    if (satirlar.length) {
      var tb = h('tbody', null, kendiN ? h('tr', { class: 'kendi' }, h('td', null, 'Kendi puanınla hatırlama'), h('td', null, yuzdeYaz(kendiOran) + ' (' + kendiN + ')')) : null, satirlar);
      ekle(kutu, h('div', { class: 'tablo-kap' }, h('table', { class: 'bolum-tablo' }, h('thead', null, h('tr', null, h('th', null, 'Ölçüm'), h('th', null, 'Doğru'))), tb)));
    }
    if (dg) { var N = dagarcikHavuzu().length; ekle(kutu, h('p', { class: 'kucuk', id: 'olcum-dagarcik' }, 'Son dağarcık tahmini (' + tarihYaz(dg.d) + '): ' + N + ' kelimeden yaklaşık ' + Math.round(N * dg.ok / 100) + '.')); }
    ekle(kutu, h('p', { class: 'cok-kucuk' }, 'Yazarak sonuç kendi puanından çok düşükse kartlarda kendine fazla iyi not veriyor olabilirsin.'));
    return kutu;
  }
  function ayarSatiri(etiket, kontrol, aciklama) {
    var id = 'ayar-' + Math.random().toString(36).slice(2, 8);
    kontrol.id = id;
    return h('div', { class: 'ayar' }, h('label', { for: id }, etiket), kontrol, aciklama ? h('p', { class: 'cok-kucuk' }, aciklama) : null);
  }
  function ayarDegis(k, v) { state.settings[k] = v; if (k === 'retention') fsrsKur(); kaydet(); }
  function ayarlar() {
    var s = state.settings;
    var yeni = h('input', { type: 'number', min: 0, max: 60, step: 1, inputmode: 'numeric', class: 'secim', value: s.newPerDay });
    yeni.addEventListener('change', function () {
      var v = parseInt(yeni.value, 10);
      if (!(v >= 0 && v <= 60)) { yeni.value = s.newPerDay; return; }
      ayarDegis('newPerDay', v); bildir('Günlük yeni kelime: ' + v);
    });
    var hedef = h('select', { class: 'secim' }, [['0.85', '%85 (daha az tekrar)'], ['0.9', '%90 (önerilen)'], ['0.95', '%95 (daha çok tekrar)']].map(function (x) { return h('option', { value: x[0] }, x[1]); }));
    hedef.value = String(s.retention);
    hedef.addEventListener('change', function () { ayarDegis('retention', parseFloat(hedef.value)); bildir('Hedef hatırlama değişti. Yeni aralıklar bundan sonraki notlarda geçerli.'); });
    function anahtar(k) {
      var c = h('input', { type: 'checkbox', checked: s[k] });
      c.addEventListener('change', function () { ayarDegis(k, c.checked); });
      return c;
    }
    var ses = h('select', { class: 'secim' }, h('option', { value: 'en-GB' }, 'İngiliz'), h('option', { value: 'en-US' }, 'Amerikan'));
    ses.value = s.voice;
    ses.addEventListener('change', function () { ayarDegis('voice', ses.value); konus('example'); });
    var tema = h('select', { class: 'secim' }, h('option', { value: 'sistem' }, 'Cihaza göre'), h('option', { value: 'acik' }, 'Açık'), h('option', { value: 'koyu' }, 'Koyu'));
    tema.value = s.tema || 'sistem';
    tema.addEventListener('change', function () { ayarDegis('tema', tema.value); temaUygula(); });
    var silKap = h('div', { class: 'bosluk-ust' });
    function silCiz(adim) {
      bosalt(silKap);
      if (!adim) ekle(silKap, h('button', { type: 'button', class: 'btn tehlike', id: 'sil-1', onclick: function () { silCiz(1); } }, 'Tüm ilerlemeyi sil'));
      else ekle(silKap, [h('p', { class: 'kucuk' }, 'Bütün kartlar, notlar ve test sonuçları silinecek. Önce yedek kodunu almak isteyebilirsin.'),
        h('div', { class: 'satir' }, h('button', { type: 'button', class: 'btn tehlike', id: 'sil-2', onclick: function () {
          var ayar = state.settings; state = yeniDurum(); state.settings = ayar; oturum = null; test = null; kaydet(); bildir('İlerleme silindi.'); hepsiniCiz();
        } }, 'Evet, hepsini sil'), h('button', { type: 'button', class: 'btn', onclick: function () { silCiz(0); } }, 'Vazgeç'))]);
    }
    silCiz(0);
    return h('div', { class: 'kutu' }, h('h2', null, 'Ayarlar'),
      ayarSatiri('Günlük yeni kelime', yeni, '15 önerilir: 673 kelime yaklaşık 45 günde biter. Tekrarlar ağır gelirse azalt.'),
      ayarSatiri('Hedef hatırlama', hedef, 'Yüksek hedef daha sık tekrar demek.'),
      ayarSatiri('İlk tekrar ertesi gün', anahtar('firstNextDay'), 'Yeni kelimenin ilk tekrarı bir gece uykudan sonra gelir.'),
      ayarSatiri('Akşam önerisi', anahtar('eveningHint'), 'Gündüz yeni kelimeye başlarken akşamı hatırlatır.'),
      ayarSatiri('Resim denemesi', anahtar('pilot'), 'Kapatırsan resimler gizlenir ve deneme kelimeleri öne alınmaz.'),
      ayarSatiri('Sık kelimelerin resimleri', anahtar('kelimeResim'), 'Sınavda sık çıkan ' + Object.keys(RESIMLI_SET).length + ' kelimenin kart arkasında, yeni kelime tanıtımında ve Kelimeler listesinde çizim gösterir. Denemenin resimsiz 20 kelimesi resimsiz kalır.'),
      ayarSatiri('Son 2 hafta yalnız tekrar', anahtar('reviewOnly'), tarihYaz(YALNIZ_TEKRAR, true) + ' gününden sonra yeni kelime verilmez.'),
      ayarSatiri('Kendi cümleni yaz', anahtar('sentencePrompt'), 'Oturmuş kelimelerde arada bir kendi cümleni yazman istenir.'),
      ayarSatiri('Yazarak hatırlama', anahtar('yazarak'), 'Daha önce görülmüş kelimelerin tekrarlarında, ikide bir, Türkçe anlamı görüp İngilizcesini yazarsın. Doğru mu yanlış mı sen değil site karar verir.'),
      ayarSatiri('Görünüm', tema, 'Koyu tema gece göz yormaz. “Cihaza göre” telefonun açık/koyu ayarını izler. Kelime resimleri koyu temada da beyaz zeminde kalır.'),
      ayarSatiri('Telaffuz', ses, '🔊 düğmesinin, Dinle-yaz ve Sesli telaffuz testlerinin kullandığı İngilizce söyleyiş.'), silKap);
  }

  // ---------- Çalışma planı (28 Şubat 2027'ye kadar gün gün) ----------
  var PLAN_BAS = gunNo(2026, 12, 27), DENEME1_GUN = gunNo(2027, 1, 24), DENEME2_GUN = gunNo(2027, 2, 21);
  var GUN_ADLARI = ['Pazar', 'Pazartesi', 'Salı', 'Çarşamba', 'Perşembe', 'Cuma', 'Cumartesi'];
  function haftaGunu(g) { return new Date(g * GUN_MS).getUTCDay(); }
  // Bölüm alıştırmaları gün gün sırayla döner; böylece her bölüme düzenli olarak dönülür.
  var BOLUM_SIRA = ['kelime', 'edat', 'dilbilgisi', 'cloze', 'tamamlama', 'ceviri_it', 'paragraf', 'ceviri_ti', 'bozan', 'okuma'];
  var BOLUM_AD = { kelime: 'Kelime (1–6)', edat: 'Edat (7–12)', dilbilgisi: 'Dilbilgisi ve bağlaç (13–20)', cloze: 'Boşluk doldurma metni (21–30)',
    tamamlama: 'Cümle tamamlama (31–41)', ceviri_it: 'İngilizceden Türkçeye çeviri (42–47)', ceviri_ti: 'Türkçeden İngilizceye çeviri (48–53)',
    paragraf: 'Paragraf tamamlama (54–59)', bozan: 'Anlamı bozan cümle (60–65)', okuma: 'Okuma parçaları (66–80)' };
  /* Günlük karışık alıştırma: dersi bitirilmiş bölümlerden her gün az soru (az ve sık tekrar).
     Dersi yapılmamış bölüm karışmaz; hiç bilmeyen öğrenci önce dersi görür, sonra o bölümden soru gelir. */
  var KARMA = [{ b: 'dilbilgisi', ders: 'bg1', n: 1, ad: 'bağlaç' }, { b: 'ceviri_it', ders: 'cv2', n: 1, ad: 'İngilizceden çeviri' },
    { b: 'ceviri_ti', ders: 'cv3', n: 1, ad: 'Türkçeden çeviri' }, { b: 'cloze', ders: 'cz1', n: 2, ad: 'boşluklu metin' },
    { b: 'paragraf', ders: 'pt1', n: 1, ad: 'paragraf' }, { b: 'bozan', ders: 'ab1', n: 1, ad: 'anlamı bozan' }];
  /* Bağlaç sorusu: dilbilgisi bölümünde doğru şıkkı listedeki bir bağlaç olan soru (ör. "so / that" = so-x-that).
     Zaman ya da ilgi zamiri sorusu bağlaç alıştırmasına karışmaz; öğrenci "bağlaç" başlığı altında yalnız bağlaç görür. */
  function baglacKaydi(q) {
    if (!q || q.b !== 'dilbilgisi' || !q.s || typeof q.s[q.c] !== 'string') return null;
    var k = q.s[q.c].toLowerCase().trim().replace(/\s*\/\s*/g, ' x ').replace(/\s+/g, '-');
    return BY_ID[k + '_conj'] || BY_ID[k.split('-x-')[0] + '_conj'] || null;
  }
  function baglacSorusu(q) { return !!baglacKaydi(q); }
  /* Grup alıştırması: bg1-bg7 her biri yalnız kendi grubunun sorularını açar. Hiç bilmeyen öğrenci bg1'i bitirince
     henüz görmediği koşul ya da zaman bağlacıyla karşılaşmaz. Grup, doğru şıktaki bağlacın ilk işlevinden (fn[0]) gelir. */
  var BAGLAC_GRUP = { baglac_zitlik: ['zıtlık', 'karşıtlık', 'düzeltme'], baglac_sebep: ['neden', 'sonuç'], baglac_amac: ['amaç'],
    baglac_kosul: ['koşul', 'koşulsuzluk'], baglac_zaman: ['zaman'], baglac_ekleme: ['ekleme', 'örnekleme', 'açıklama', 'vurgu'],
    baglac_benzer: ['benzerlik', 'seçenek', 'olumsuzluk', 'belirsizlik', 'yerine geçme'] };
  function baglacGrubu(q) {
    var w = baglacKaydi(q), f = w && w.fn && w.fn[0];
    if (!f) return null;
    for (var g in BAGLAC_GRUP) if (BAGLAC_GRUP[g].indexOf(f) >= 0) return g;
    return null;
  }
  function karmaAcik(g) { return KARMA.filter(function (k) { var d = state.done[k.ders]; return !!d && (g >= bugun() || d <= g); }); }
  /* Bölümün ön dersi: dersi görülmemiş bölüm günün bölüm alıştırmasına gelmez. Hiç bilmeyen öğrenci ilk gün
     çeviri ya da paragraf sorusuyla karşılaşıp bırakmasın; sıra o bölümü atlar, dersi bitince bölüm sıraya girer. */
  var BOLUM_ON_DERS = { edat: 'd09', dilbilgisi: 'd10', cloze: 'cz1', tamamlama: 'd15', ceviri_it: 'cv2', paragraf: 'pt1', ceviri_ti: 'cv3', bozan: 'ab1', okuma: 'd15' };
  function bolumAcik(b, g) {
    var on = BOLUM_ON_DERS[b];
    if (!on || !DERSLER.some(function (x) { return x.id === on; })) return true;
    var d = state.done[on];
    return !!d && (g >= bugun() || d <= g);
  }
  function gununBolumu(g) {
    var i = (Math.max(g, PLAN_BAS) - PLAN_BAS) % BOLUM_SIRA.length;
    for (var k = 0; k < BOLUM_SIRA.length; k++) { var b = BOLUM_SIRA[(i + k) % BOLUM_SIRA.length]; if (bolumAcik(b, g)) return b; }
    return 'kelime';
  }
  function faz(g) {
    if (g > SINAV) return { ad: 'Sınav sonrası', no: 5 };
    if (g === SINAV) return { ad: 'Sınav günü', no: 4 };
    if (g >= YALNIZ_TEKRAR) return { ad: 'Son iki hafta: yalnız tekrar', no: 3 };
    if (g > DENEME1_GUN) return { ad: 'Pekiştirme', no: 2 };
    return { ad: 'Temel', no: 1 };
  }
  /* Bir günün planı: maddeler sırayla yapılır. tur: tekrar, yeni, test, bolum, deneme, inceleme, hafif, sinav */
  /* Kalan ders Deneme 1'e kadarki günlerden fazlaysa günde 2 ders önerilir; dersler yetişince yeniden 1 olur. */
  function gunDersHedefi(g) {
    if (g >= DENEME1_GUN) return 1;
    var kalan = DERSLER.filter(function (x) { return !state.done[x.id] || state.done[x.id] >= g; }).length;
    return kalan > DENEME1_GUN - g ? 2 : 1;
  }
  function gunPlani(g) {
    var f = faz(g), m = [];
    if (g > SINAV) return { faz: f, maddeler: [] };
    if (g === SINAV) return { faz: f, maddeler: [{ tur: 'sinav', ad: 'YÖKDİL/1. Kimlik ve sınav giriş belgesini unutma. Başarılar!' }] };
    if (g === SINAV - 1) return { faz: f, maddeler: [{ tur: 'tekrar', ad: 'Hafif tekrar: yalnız bugünkü kartlar' }, { tur: 'hafif', ad: 'Erken yat; yeni çalışma yok' }] };
    var bolumSayi = f.no >= 2 ? 10 : 5;
    m.push({ tur: 'tekrar', ad: 'Bugünkü tekrarlar' });
    // Ders kalmışsa deneme günleri ve son iki hafta dışında her gün bir ders (33 ders Deneme 1'e kadar sığmıyor).
    var dersGunu = g !== DENEME1_GUN && g !== DENEME2_GUN && g < YALNIZ_TEKRAR;
    if (g === DENEME1_GUN || g === DENEME2_GUN) {
      m.push({ tur: 'deneme', ad: (g === DENEME1_GUN ? 'Deneme 1' : 'Deneme 2') + ': 80 soru, 180 dakika', id: g === DENEME1_GUN ? 'd1' : 'd2' });
      return { faz: f, maddeler: m };
    }
    if (g === DENEME1_GUN + 1 || g === DENEME2_GUN + 1) {
      m.push({ tur: 'inceleme', ad: (g === DENEME1_GUN + 1 ? 'Deneme 1' : 'Deneme 2') + ' yanlışlarını açıklamalarıyla incele', id: g === DENEME1_GUN + 1 ? 'd1' : 'd2' });
    }
    // Temel dönemde her gün sıradaki ders; o günden önce hepsi bittiyse madde kalkar.
    if (dersGunu && DERSLER.some(function (x) { return !state.done[x.id] || state.done[x.id] >= g; })) {
      var sd = g === bugun() ? siradaki(DERSLER) : null, dh = gunDersHedefi(g);
      var dy = DERSLER.filter(function (x) { return state.done[x.id] === g; }).length;
      m.push({ tur: 'ders', hedef: dh, ad: dh > 1
        ? (g > bugun() ? 'Temel dersler: ' + dh + ' ders' // gelecek günde "bugün" ve 0/2 yazmaz
          : 'Temel dersler: ' + (g === bugun() ? 'bugün ' : '') + dh + ' ders (' + Math.min(dy, dh) + '/' + dh + ')') + (sd ? ', sıradaki: ' + sd.baslik : '')
        : (sd ? 'Temel ders: ' + sd.baslik : 'Bir temel ders') });
    }
    if (g < YALNIZ_TEKRAR) m.push({ tur: 'yeni', ad: state.settings.newPerDay + ' yeni kelime' });
    if (haftaGunu(g) === 0) m.push({ tur: 'test', ad: 'Haftalık karışık kelime testi (20 soru)', n: 20, kaynak: 'calisilan' });
    else if (f.no === 3) m.push({ tur: 'test', ad: 'Unuttuğun kelimelerden test (10 soru)', n: 10, kaynak: 'zor' });
    else m.push({ tur: 'test', ad: 'Kelime testi (10 soru)', n: 10, kaynak: 'calisilan' });
    if (g === bugun()) {
      var yk = yoklamaAdaylari(g), yy = state.tests.some(function (t) { return t.d === g && t.ty === 'yoklama'; });
      if (yy || yk.length >= YOKLAMA_EN_AZ) m.push({ tur: 'yoklama', ad: 'Habersiz yoklama: birkaç gün önce öğrendiğin ' + (yy ? '' : yk.length + ' ') + 'kelime' });
    }
    if (OKUMA.parcalar.length) {
      var sb = g === bugun() ? siradaki(bolumler()) : null, shk = sb ? hikayeBul(sb.id) : null;
      m.push({ tur: 'parca', ad: shk ? 'Hikâye: ' + shk.ad + ' (' + (shk.bolumler.indexOf(sb) + 1) + '/' + shk.bolumler.length + ')' : 'Bir okuma' });
    }
    if (g === bugun() && (bavulVakti().length || (state.daily[g] && state.daily[g].b))) m.push({ tur: 'bavul', ad: 'Bavulundaki kelimeler' });
    var b = gununBolumu(g);
    m.push({ tur: 'bolum', ad: 'Bölüm alıştırması: ' + BOLUM_AD[b] + ', ' + bolumSayi + ' soru', bolum: b, n: bolumSayi });
    var ka = karmaAcik(g);
    if (ka.length) m.push({ tur: 'karma', ad: 'Günlük karışık alıştırma: ' + ka.reduce(function (t, k) { return t + k.n; }, 0) + ' soru (' + ka.map(function (k) { return k.ad; }).join(', ') + ')' });
    return { faz: f, maddeler: m };
  }
  function gunTestleri(g, tip) {
    return state.tests.filter(function (t) { return t.d === g && (tip === 'bolum' ? t.ty === 'bolum' : tip === 'karma' ? t.ty === 'gunkarma' : !GUN_TEST_DISI[t.ty]); });
  }
  // Kelime testi adımını tamamlamayan kayıtlar: kendi adımı olanlar, kart tekrarındaki yazma ve dağarcık tahmini.
  var GUN_TEST_DISI = { bolum: 1, deneme: 1, kok: 1, gunkarma: 1, yazma: 1, yoklama: 1, dagarcik: 1, resimogren: 1 };
  /* Habersiz yoklama: 2–7 gün önce ilk kez görülen, bugün tekrarı olmayan kelimeler (gün tohumuyla karışık, en çok 5). */
  var YOKLAMA_EN_AZ = 3, YOKLAMA_EN_COK = 5;
  function gunKaristir(dizi, g) {
    function hs(x) { var t = g * 31 + 7; for (var i = 0; i < x.length; i++) t = (t * 33 + x.charCodeAt(i)) % 1000003; return t; }
    return dizi.map(function (w) { return [hs(w.id), w]; }).sort(function (a, b) { return a[0] - b[0]; }).map(function (x) { return x[1]; });
  }
  function yoklamaAdaylari(g) {
    var uy = WORDS.filter(function (w) {
      var k = state.cards[w.id];
      return k && typeof k.first === 'number' && g - k.first >= 2 && g - k.first <= 7 && k.due > g && yazilabilir(w);
    });
    return gunKaristir(uy, g).slice(0, YOKLAMA_EN_COK);
  }
  function yoklamaBaslat() {
    var g = bugun(), ad = yoklamaAdaylari(g);
    if (!ad.length) { bildir('Şu an yoklanacak kelime yok.'); return; }
    var sorular = ad.map(function (w) { var q = TESTLER.yoklama.kur(w); q.ty = 'yoklama'; return q; });
    test = { ty: 'yoklama', sorular: sorular, i: 0, dogru: 0, yanlislar: [], cevap: null, gunluk: true };
    sekmeGit('testler');
  }
  /* Bir madde o gün yapıldı mı? Bugün için canlı duruma, geçmiş günler için kayıtlara bakar. */
  function maddeYapildi(md, g, bugunMu) {
    var gl = state.daily[g] || { n: 0, r: 0 };
    switch (md.tur) {
      case 'tekrar': return bugunMu ? vadesiGelenler(g).length === 0 : gl.r > 0 || !Object.keys(state.cards).length;
      case 'yeni': return bugunMu ? (yeniHakki(g) === 0 || !WORDS.some(function (w) { return !state.cards[w.id]; })) : gl.n > 0;
      case 'test': return gunTestleri(g, 'test').length > 0;
      case 'bolum': return gunTestleri(g, 'bolum').length > 0;
      case 'karma': return gunTestleri(g, 'karma').length > 0;
      case 'yoklama': return state.tests.some(function (t) { return t.d === g && t.ty === 'yoklama'; });
      case 'deneme': return state.exams.some(function (e) { return e.d === g; });
      case 'inceleme': return !!(state.daily[g] && state.daily[g].i);
      case 'ders':
        if (!bugunMu || !md.hedef || md.hedef < 2) return !!gl.d;
        return DERSLER.filter(function (x) { return state.done[x.id] === g; }).length >= md.hedef || !siradaki(DERSLER);
      case 'bavul': return !!gl.b && !(bugunMu && bavulVakti().length);
      case 'parca': return !!gl.o;
      default: return false;
    }
  }
  function gunDurumu(g) {
    var p = gunPlani(g), yapilan = 0, sayilan = 0;
    p.maddeler.forEach(function (md) { if (md.tur === 'hafif' || md.tur === 'sinav') return; sayilan++; if (maddeYapildi(md, g, g === bugun())) yapilan++; });
    return { plan: p, yapilan: yapilan, toplam: sayilan };
  }

  /* Bugün ekranındaki “Bugünün adımları” kutusu */
  function adimlarKutusu(g, vade, yeni) {
    var d = gunDurumu(g), p = d.plan;
    var kutu = h('div', { class: 'kutu bosluk-ust adimlar' });
    ekle(kutu, h('div', { class: 'adim-ust' }, h('h2', null, 'Bugünün adımları'), h('span', { class: 'rozet' }, p.faz.ad)));
    if (!p.maddeler.length) { ekle(kutu, h('p', null, 'Sınav bitti. Sonuçlar ' + tarihYaz(SONUC, true) + ' tarihinde açıklanacak.')); return kutu; }
    if (d.toplam) {
      ekle(kutu, h('div', { class: 'adim-cubuk', role: 'progressbar', 'aria-valuemin': 0, 'aria-valuemax': d.toplam, 'aria-valuenow': d.yapilan, 'aria-label': 'Bugünün ilerlemesi' },
        h('span', { class: 'dolu w' + Math.round(10 * d.yapilan / d.toplam) })));
      ekle(kutu, h('p', { class: 'kucuk ikincil' }, d.yapilan + '/' + d.toplam + ' adım tamam' + (d.yapilan === d.toplam ? '. Bugünlük bu kadar, aferin.' : '.')));
    }
    var liste = h('ol', { class: 'adim-liste' });
    p.maddeler.forEach(function (md) {
      var tamam = md.tur !== 'hafif' && md.tur !== 'sinav' && maddeYapildi(md, g, true);
      var dugme = null, alt = null;
      if (!tamam) {
        if (md.tur === 'tekrar' && vade.length) dugme = h('button', { type: 'button', class: 'btn ana', id: 'tekrar-basla', onclick: function () { oturumBaslat('tekrar'); } }, 'Tekrara başla (' + vade.length + ')');
        else if (md.tur === 'yeni' && yeni.length) {
          dugme = h('button', { type: 'button', class: vade.length ? 'btn' : 'btn ana', id: 'yeni-basla', onclick: function () { oturumBaslat('yeni'); } }, 'Yeni kelimeleri öğren (' + yeni.length + ')');
          alt = h('p', { class: 'cok-kucuk' }, 'Bugünkü grup: ' + yeni.map(function (w) { return w.w; }).join(', '));
        } else if (md.tur === 'test') dugme = h('button', { type: 'button', class: 'btn', id: 'adim-test', onclick: function () { gunlukTestBaslat(md); } }, 'Testi başlat');
        else if (md.tur === 'yoklama') dugme = h('button', { type: 'button', class: 'btn', id: 'adim-yoklama', onclick: yoklamaBaslat }, 'Yoklamaya başla');
        else if (md.tur === 'ders') dugme = h('button', { type: 'button', class: 'btn', id: 'adim-ders', onclick: function () { var s = siradaki(DERSLER); if (s) dersAc(s.id); else { acikDers = null; sekmeGit('dersler'); } } }, 'Dersi aç');
        else if (md.tur === 'parca') dugme = h('button', { type: 'button', class: 'btn', id: 'adim-parca', onclick: function () { var b = siradaki(bolumler()), s = siradaki(OKUMA.parcalar); if (b) bolumAc(b.id); else if (s) parcaAc(s.id); else { acikBolum = null; sekmeGit('hikaye'); } } }, 'Oku');
        else if (md.tur === 'bavul') dugme = h('button', { type: 'button', class: 'btn', id: 'adim-bavul', onclick: bavulBaslat }, 'Bana sor (' + bavulVakti().length + ')');
        else if (md.tur === 'bolum') dugme = h('button', { type: 'button', class: 'btn', id: 'adim-bolum', onclick: function () { bolumAlistirmaBaslat(md.bolum, md.n, true); } }, 'Alıştırmaya başla');
        else if (md.tur === 'karma') dugme = h('button', { type: 'button', class: 'btn', id: 'adim-karma', onclick: function () { bolumAlistirmaBaslat('karma', 0, true); } }, 'Karışık alıştırmaya başla');
        else if (md.tur === 'deneme') dugme = h('button', { type: 'button', class: 'btn ana', id: 'adim-deneme', onclick: function () { denemeAc(md.id); } }, 'Denemeye git');
        else if (md.tur === 'inceleme') dugme = h('button', { type: 'button', class: 'btn', id: 'adim-inceleme', onclick: function () { gunluk(g).i = 1; kaydet(); denemeSonucAc(md.id); } }, 'İncele');
      }
      var ilkGun = md.tur === 'tekrar' && !Object.keys(state.cards).length;
      ekle(liste, h('li', { class: tamam ? (ilkGun ? 'tamam ilk-gun' : 'tamam') : '' }, h('span', { class: 'isaret', 'aria-hidden': 'true' }, tamam ? '✓' : '○'),
        h('div', null, h('span', null, md.tur === 'tekrar' && tamam && !vade.length && !(state.daily[g] && state.daily[g].r) ? (Object.keys(state.cards).length ? 'Bugün tekrar yok' : 'Tekrar: ilk kelimeleri öğrenince yarından başlar') : md.ad), tamam ? h('span', { class: 'gizli' }, ' (tamamlandı)') : null, alt, dugme ? h('div', { class: 'adim-btn' }, dugme) : null)));
    });
    ekle(kutu, liste);
    if (yeni.length && state.settings.eveningHint && new Date().getHours() < 17 && vade.length) {
      ekle(kutu, h('p', { class: 'kucuk ikincil' }, 'Öneri: tekrarları sabah, yeni kelimeleri akşam çalış. Yeni kelimenin ilk tekrarı ertesi sabah gelir; arada uyku olunca daha iyi kalır.'));
    }
    var hak = yeniHakki(g);
    if (!yeni.length && hak === 0 && g < SINAV && WORDS.some(function (w) { return !state.cards[w.id]; })) {
      ekle(kutu, h('p', { class: 'kucuk ikincil' }, g >= YALNIZ_TEKRAR && state.settings.reviewOnly ? 'Son iki hafta: yeni kelime eklenmiyor.' : 'Bugünkü yeni kelime hakkını kullandın. Yarın yenileri gelecek.'));
    }
    ekle(kutu, planKutusu(g));
    ekle(kutu, h('p', { class: 'cok-kucuk' }, h('a', { href: '#plan' }, 'Bütün planı gör')));
    return kutu;
  }
  function gunlukTestBaslat(md) {
    var kaynak = md.kaynak;
    if (testHavuzu('karma', kaynak).kelimeler.length < 5) kaynak = kaynak === 'zor' ? 'calisilan' : kaynak;
    if (testHavuzu('karma', kaynak).kelimeler.length < 5) kaynak = 'hepsi';
    testSecim.ty = 'karma'; testSecim.kaynak = kaynak; testSecim.n = md.n;
    var sorular = soruUret('karma', kaynak, md.n);
    if (!sorular.length) { bildir('Soru üretilemedi.'); return; }
    test = { ty: 'karma', sorular: sorular, i: 0, dogru: 0, yanlislar: [], cevap: null, gunluk: true };
    sekmeGit('testler');
  }

  /* Plan sekmesi */
  function planCiz() {
    var kok = bosalt($('#plan')), g = bugun();
    ekle(kok, sinavDurumu(g));
    var bilgi = h('div', { class: 'kutu' }, h('h2', null, 'Sınava kadar çalışma planı'),
      h('p', { class: 'kucuk' }, 'Her gün aynı sıra: önce o günün tekrarları, sonra temel ders (ilk haftalarda), yeni kelime, kısa bir test, bir hikâye bölümü ve bir bölüm alıştırması. Toplam 60–90 dakika. Aşağıdaki günlerde tekrar yazılmadı; her gün vardır.'),
      h('ul', { class: 'notlar' },
        h('li', null, h('b', null, 'Temel (' + tarihYaz(PLAN_BAS) + '–' + tarihYaz(DENEME1_GUN - 1) + '): '), 'günde bir temel ders (dersler Deneme 1’e yetişmiyorsa iki), ' + state.settings.newPerDay + ' yeni kelime, bir hikâye bölümü, 5 soruluk bölüm alıştırması.'),
        h('li', null, h('b', null, tarihYaz(DENEME1_GUN) + ' Pazar: '), 'Deneme 1 (80 soru, 180 dakika). Ertesi gün yanlışları incele.'),
        h('li', null, h('b', null, 'Pekiştirme (' + tarihYaz(DENEME1_GUN + 1) + '–' + tarihYaz(YALNIZ_TEKRAR - 1) + '): '), 'yeni kelime sürer, bölüm alıştırması 10 soruya çıkar.'),
        h('li', null, h('b', null, 'Son iki hafta (' + tarihYaz(YALNIZ_TEKRAR) + '–' + tarihYaz(SINAV - 1) + '): '), 'yeni kelime yok; tekrar, unuttuğun kelimeler ve bölüm alıştırması. ' + tarihYaz(DENEME2_GUN) + ' Pazar Deneme 2.'),
        h('li', null, h('b', null, tarihYaz(SINAV, true) + ' Pazar: '), 'sınav. Sonuçlar ' + tarihYaz(SONUC, true) + '.')));
    // Başvuru tarihleri yukarıdaki sınav kutusunda; ikinci kez yazılmaz.
    ekle(kok, bilgi);
    // Haftalar: pazartesiden pazara
    var ilk = Math.min(g, PLAN_BAS), basla = ilk - ((haftaGunu(ilk) + 6) % 7), son = SINAV;
    var haftaNo = 0;
    for (var hb = basla; hb <= son; hb += 7) {
      haftaNo++;
      var buHafta = g >= hb && g < hb + 7, gecmis = hb + 6 < g;
      var gunler = h('ol', { class: 'plan-gunler' });
      var yapilanGun = 0, gecenGun = 0;
      for (var x = hb; x < hb + 7 && x <= son; x++) {
        if (x < PLAN_BAS && x < g) continue;
        var dd = gunDurumu(x), metin = dd.plan.maddeler.filter(function (md, j, t) { return md.tur !== 'tekrar' || t.length === 1; }).map(function (md) { return md.ad; }).join(' · ');
        var durum = '', sinif = 'plan-gun';
        if (x === g) { sinif += ' bugun'; durum = dd.toplam ? dd.yapilan + '/' + dd.toplam : ''; }
        else if (x < g) { gecenGun++; if (dd.yapilan > 0) { yapilanGun++; durum = '✓ ' + dd.yapilan + '/' + dd.toplam; sinif += ' yapildi'; } else { durum = 'çalışılmadı'; sinif += ' kacti'; } }
        if (x === DENEME1_GUN || x === DENEME2_GUN || x === SINAV) sinif += ' onemli';
        if (x === BASVURU1) metin = 'Başvurular açılıyor. ' + metin;
        if (x === BASVURU2) metin = 'Başvurunun son günü. ' + metin;
        if (x === GEC_BASVURU) metin = 'Geç başvurunun son günü. ' + metin;
        ekle(gunler, h('li', { class: sinif, 'data-gun': x },
          h('div', { class: 'plan-tarih' }, h('b', null, tarihYaz(x)), h('span', null, GUN_ADLARI[haftaGunu(x)] + (x === g ? ' · bugün' : ''))),
          h('div', { class: 'plan-is' }, metin || 'Sınav sonrası.'),
          durum ? h('div', { class: 'plan-durum' }, durum) : null));
      }
      var ozet = haftaNo + '. hafta: ' + tarihYaz(hb) + '–' + tarihYaz(Math.min(hb + 6, son)) + ' · ' + faz(Math.max(hb, PLAN_BAS)).ad + (gecmis && gecenGun ? ' · ' + yapilanGun + '/' + gecenGun + ' gün çalışıldı' : '');
      var det = h('details', { class: 'kutu plan-hafta' + (buHafta ? ' bu-hafta' : ''), open: buHafta || null }, h('summary', null, ozet), gunler);
      ekle(kok, det);
    }
  }

  // ---------- Deneme sınavları ve bölüm alıştırması ----------
  var DENEMELER = {}, DENEME_LISTE = [], denemeDurum = 'bekliyor'; // bekliyor | hazir | yok
  var BOLUM_ARALIK = { kelime: [1, 6], edat: [7, 12], dilbilgisi: [13, 20], cloze: [21, 30], tamamlama: [31, 41], ceviri_it: [42, 47],
    ceviri_ti: [48, 53], paragraf: [54, 59], bozan: [60, 65], okuma: [66, 80] };
  var BOLUM_YONERGE = {
    kelime: 'Boşluğa uygun düşen sözcüğü bul.', edat: 'Boşluğa uygun düşen edatı veya ifadeyi bul.', dilbilgisi: 'Boşluğa uygun düşen ifadeyi bul.',
    cloze: 'Metindeki numaralı boşluğa uygun düşen ifadeyi bul.', tamamlama: 'Cümleyi uygun şekilde tamamlayan ifadeyi bul.',
    ceviri_it: 'İngilizce cümleye anlamca en yakın Türkçe cümleyi bul.', ceviri_ti: 'Türkçe cümleye anlamca en yakın İngilizce cümleyi bul.',
    paragraf: 'Paragrafta boş bırakılan yere uygun düşen cümleyi bul.', bozan: 'Okunduğunda parçanın anlam bütünlüğünü bozan cümleyi bul.',
    okuma: 'Parçaya göre soruyu cevapla.' };
  var SINAV_SN = 180 * 60, SINAV_ANAHTAR = ANAHTAR + '-sinav', SET_RE = /^[a-z0-9]{1,8}$/;
  var CIKMIS = [
    ['ÖSYM YÖKDİL sayfası', 'https://www.osym.gov.tr/SinavGrubu/Menu/506'],
    ['2026-YÖKDİL/2 soru kitapçıkları ve cevap anahtarları', 'https://www.osym.gov.tr/2026-yokdil2-temel-soru-kitapciklari-ve-cevap-anahtarlari-yayimlandi'],
    ['2026-YÖKDİL/1 soru kitapçıkları ve cevap anahtarları', 'https://www.osym.gov.tr/2026yokdil1-temel-soru-kitapciklari-ve-cevap-anahtarlari-yayimlandi'],
    ['2025-YÖKDİL/2 soru kitapçıkları ve cevap anahtarları', 'https://www.osym.gov.tr/TR,33366/2025-yokdil2-temel-soru-kitapciklari-ve-cevap-anahtarlari-yayimlandi-27072025.html'],
    ['2024-YÖKDİL/2 soru kitapçıkları ve cevap anahtarları', 'https://www.osym.gov.tr/2024yokdil2-sinavi-temel-soru-kitapciklari-ve-cevap-anahtarlari-yayimlandi'],
    ['2024-YÖKDİL/1 soru kitapçıkları ve cevap anahtarları', 'https://www.osym.gov.tr/TR,29205/2024-yokdil1-sinavi-temel-soru-kitapciklari-ve-cevap-anahtarlari-yayimlandi-25022024.html'],
    ['2023-YÖKDİL/1 soru kitapçıkları ve cevap anahtarları', 'https://www.osym.gov.tr/TR,25385/2023-yokdil1-sinavi-temel-soru-kitapciklari-ve-cevap-anahtarlari-yayimlandi-26032023.html']];
  var sinav = null;      // süren deneme: { id, bas, cv: [80], i, harita, onay }
  var sonuc = null;      // açık sonuç ekranı: { e: kayıt, hepsi }
  var alistirma = null;  // { sorular: [{ set, q }], i, dogru, cevap, gunluk, kayitli }
  var baslatOnay = null, sinavZaman = null;

  function metinMi(x, en) { return typeof x === 'string' && x.length <= en; }
  function setTemizle(s) {
    if (!s || typeof s !== 'object' || !SET_RE.test(String(s.id)) || !metinMi(s.ad, 60)) return null;
    var parcalar = {}, p = s.parcalar && typeof s.parcalar === 'object' ? s.parcalar : {};
    Object.keys(p).forEach(function (k) { var x = p[k]; if (SET_RE.test(k) && x && metinMi(x.metin, 8000)) parcalar[k] = { metin: x.metin }; });
    var sorular = [], gorulen = {};
    (Array.isArray(s.sorular) ? s.sorular : []).forEach(function (q) {
      // Denemede numara bölümü belirler (1-80). Alıştırma bankasında 81'den sonraki numaralar serbesttir; bölüm "b" alanından okunur.
      var serbest = s.tur === 'alistirma' && tamsayi(q && q.n, 81, 999);
      if (!q || !(serbest || tamsayi(q.n, 1, 80)) || gorulen[q.n] || !BOLUM_ARALIK[q.b] || (!serbest && (q.n < BOLUM_ARALIK[q.b][0] || q.n > BOLUM_ARALIK[q.b][1]))) return;
      if (!metinMi(q.k, 5000) || !Array.isArray(q.s) || q.s.length !== 5 || !q.s.every(function (o) { return metinMi(o, 800) && o.length; })) return;
      if (!tamsayi(q.c, 0, 4) || !metinMi(q.a, 4000)) return;
      var pid = q.p === null || q.p === undefined ? null : q.p;
      if (pid !== null && !parcalar[pid]) return;
      gorulen[q.n] = 1;
      sorular.push({ n: q.n, b: q.b, p: pid, k: q.k, s: q.s.slice(), c: q.c, a: q.a,
        w: (Array.isArray(q.w) ? q.w : []).filter(function (id) { return typeof id === 'string' && BY_ID[id]; }) });
    });
    sorular.sort(function (x, y) { return x.n - y.n; });
    var tur = s.tur === 'alistirma' ? 'alistirma' : 'deneme';
    if (tur === 'deneme' && sorular.length !== 80) return null;
    return { id: s.id, ad: s.ad, tur: tur, parcalar: parcalar, sorular: sorular };
  }
  function denemeKur(setler) {
    DENEMELER = {}; DENEME_LISTE = [];
    (setler || []).forEach(function (s) { var t = setTemizle(s); if (t && !DENEMELER[t.id]) { DENEMELER[t.id] = t; DENEME_LISTE.push(t); } });
    denemeDurum = DENEME_LISTE.length ? 'hazir' : 'yok';
    if (sinav && !DENEMELER[sinav.id]) { sinav = null; try { localStorage.removeItem(SINAV_ANAHTAR); } catch (e) { /* geç */ } }
    if (sinav) zamanlayiciKur();
  }
  function denemeYukle() {
    function al(yol) { return fetch(yol, { cache: 'no-cache' }).then(function (r) { if (!r.ok) throw new Error(yol); return r.json(); }); }
    return al('data/denemeler.json').then(function (liste) {
      var idler = (Array.isArray(liste) ? liste : []).map(function (x) { return x && x.id; }).filter(function (id) { return typeof id === 'string' && SET_RE.test(id); }).slice(0, 20);
      return Promise.all(idler.map(function (id) { return al('data/denemeler/' + id + '.json').catch(function () { return null; }); }));
    });
  }
  function denemePuani(e) { return denemeDogru(e) * 1.25; }
  function denemeDogru(e) {
    var set = DENEMELER[e.id], ok = 0;
    if (!set) return 0;
    set.sorular.forEach(function (q, i) { if ('ABCDE'.indexOf(e.cv[i]) === q.c) ok++; });
    return ok;
  }
  function puanYaz(p) { return (Math.round(p * 100) / 100).toFixed(2).replace(/\.?0+$/, '').replace('.', ','); }

  // ----- Süren denemenin kaydı (sayfa yenilense de kaybolmaz) -----
  function sinavKaydet() {
    if (!sinav) return;
    try { localStorage.setItem(SINAV_ANAHTAR, JSON.stringify({ id: sinav.id, bas: sinav.bas, i: sinav.i, cv: sinav.cv.map(function (x) { return x < 0 ? '-' : 'ABCDE'[x]; }).join('') })); }
    catch (e) { /* kayıt yoksa süre yine sürer */ }
  }
  function sinavOku() {
    var ham;
    try { ham = localStorage.getItem(SINAV_ANAHTAR); } catch (e) { return; }
    if (!ham) return;
    var o = null;
    try { o = JSON.parse(ham); } catch (e) { o = null; }
    var simdi = Date.now();
    if (o && typeof o === 'object' && SET_RE.test(String(o.id)) && typeof o.bas === 'number' && isFinite(o.bas) && o.bas <= simdi + 60000 && o.bas > simdi - 30 * GUN_MS &&
        tamsayi(o.i, 0, 79) && typeof o.cv === 'string' && /^[A-E-]{80}$/.test(o.cv)) {
      sinav = { id: o.id, bas: o.bas, i: o.i, cv: o.cv.split('').map(function (c) { return 'ABCDE'.indexOf(c); }), harita: false, onay: false };
    } else {
      try { localStorage.setItem(SINAV_ANAHTAR + '-bozuk-' + simdi, ham.slice(0, 20000)); localStorage.removeItem(SINAV_ANAHTAR); } catch (e) { /* geç */ }
      uyariGoster('Yarım kalan deneme kaydı bozuk olduğu için açılamadı.');
    }
  }
  function kalanSn() { return sinav ? SINAV_SN - Math.floor((Date.now() - sinav.bas) / 1000) : 0; }
  function sureMetni(sn) {
    sn = Math.max(0, sn);
    var s = Math.floor(sn / 3600), d = Math.floor(sn % 3600 / 60), x = sn % 60;
    return s + ':' + (d < 10 ? '0' : '') + d + ':' + (x < 10 ? '0' : '') + x;
  }
  function zamanlayiciKur() {
    if (sinavZaman || typeof setInterval !== 'function') return;
    sinavZaman = setInterval(function () {
      if (!sinav) { clearInterval(sinavZaman); sinavZaman = null; return; }
      var k = kalanSn(), el = $('#sinav-sure');
      if (el) { el.textContent = sureMetni(k); el.classList.toggle('az', k < 600); }
      if (k <= 0) sinavBitir(true);
    }, 1000);
  }
  function zamanlayiciDurdur() { if (sinavZaman) { clearInterval(sinavZaman); sinavZaman = null; } }

  function sinavBaslat(id) {
    if (!DENEMELER[id] || DENEMELER[id].tur !== 'deneme' || sinav) return;
    sinav = { id: id, bas: Date.now(), i: 0, cv: [], harita: false, onay: false };
    for (var i = 0; i < 80; i++) sinav.cv.push(-1);
    baslatOnay = null; sonuc = null; alistirma = null;
    sinavKaydet(); zamanlayiciKur(); denemeCiz();
  }
  function sinavSec(i) {
    if (!sinav) return;
    sinav.cv[sinav.i] = sinav.cv[sinav.i] === i ? -1 : i;
    sinav.onay = false; sinavKaydet(); denemeCiz();
  }
  function sinavGit(i) { if (!sinav) return; sinav.i = Math.max(0, Math.min(79, i)); sinav.onay = false; sinavKaydet(); denemeCiz(); var k = $('#deneme'); if (k && k.scrollIntoView) k.scrollIntoView(); }
  function sinavBitir(sureDoldu) {
    if (!sinav) return;
    var set = DENEMELER[sinav.id], g = bugun();
    var kayit = { id: sinav.id, d: g, sn: Math.min(SINAV_SN, Math.max(0, Math.round((Date.now() - sinav.bas) / 1000))), cv: sinav.cv.map(function (x) { return x < 0 ? '-' : 'ABCDE'[x]; }).join('') };
    state.exams.push(kayit);
    if (state.exams.length > 200) state.exams = state.exams.slice(-200);
    var ok = denemeDogru(kayit);
    state.tests.push({ d: g, ty: 'deneme', n: 80, ok: ok });
    if (state.tests.length > 500) state.tests = state.tests.slice(-500);
    set.sorular.forEach(function (q, i) { yanlisIsle(set.id, q.n, sinav.cv[i] === q.c); });
    kaydet();
    try { localStorage.removeItem(SINAV_ANAHTAR); } catch (e) { /* geç */ }
    sinav = null; zamanlayiciDurdur();
    sonuc = { e: kayit, hepsi: false };
    if (sureDoldu) bildir('Süre doldu; deneme kaydedildi.');
    if (aktif === 'deneme') denemeCiz(); else sekmeGit('deneme');
  }
  function yanlisIsle(setId, n, dogru) {
    var anahtar = setId + ':' + n, i = state.qw.indexOf(anahtar);
    if (dogru) { if (i >= 0) state.qw.splice(i, 1); }
    else if (i < 0) { state.qw.push(anahtar); if (state.qw.length > 1000) state.qw = state.qw.slice(-1000); }
  }

  // ----- Ortak soru çizimi -----
  function parcaKutusu(set, q) {
    if (!q.p) return null;
    var metin = set.parcalar[q.p].metin;
    var isaret = q.b === 'cloze' ? '(' + q.n + ') ----' : null;
    return h('div', { class: 'parca', lang: 'en' }, metin.split(/\n\s*\n/).map(function (p) {
      var i = isaret ? p.indexOf(isaret) : -1;
      return i < 0 ? h('p', null, p) : h('p', null, p.slice(0, i), h('mark', null, isaret), p.slice(i + isaret.length));
    }));
  }
  function soruGovdesi(set, q) {
    return [h('p', { class: 'yonerge' }, BOLUM_YONERGE[q.b] + (q.b === 'cloze' ? ' (' + q.n + ')' : '')),
      parcaKutusu(set, q), q.k ? h('p', { class: 'soru-kok', lang: q.b === 'ceviri_ti' ? 'tr' : 'en' }, q.k) : null];
  }
  function secenekCiz(q, secili, cozuldu, tikla) {
    var kutu = h('div', { class: 'secenekler', role: 'group', 'aria-label': 'Seçenekler' });
    q.s.forEach(function (m, i) {
      var b = h('button', { type: 'button', class: 'secenek', 'data-i': i, lang: q.b === 'ceviri_it' ? 'tr' : 'en', 'aria-pressed': !cozuldu ? (secili === i ? 'true' : 'false') : null,
        onclick: tikla ? function () { tikla(i); } : null }, h('span', { class: 'harf' }, HARF[i] + ')'), ' ', m);
      if (!cozuldu && secili === i) b.classList.add('secili');
      if (cozuldu) { b.disabled = true; if (i === q.c) b.classList.add('dogru'); else if (i === secili) b.classList.add('yanlis'); }
      ekle(kutu, b);
    });
    return kutu;
  }
  function aciklamaKutusu(q, secili) {
    var dogruMu = secili === q.c;
    var ac = h('div', { class: 'aciklama' }, h('p', null, h('b', null, secili < 0 ? 'Boş. ' : (dogruMu ? 'Doğru. ' : 'Yanlış. ')), 'Cevap: ' + HARF[q.c] + ') ' + q.s[q.c]), h('p', null, q.a));
    if (q.w.length) ekle(ac, h('p', { class: 'kucuk' }, h('b', null, 'Listeden kelimeler: '), q.w.map(function (id) { return BY_ID[id].w + ' (' + BY_ID[id].tr + ')'; }).join(', ')));
    return ac;
  }

  // ----- Ekranlar -----
  function denemeCiz() {
    var kok = bosalt($('#deneme'));
    if (denemeDurum === 'bekliyor') { ekle(kok, h('p', { class: 'yukleniyor' }, 'Deneme soruları yükleniyor…')); return; }
    if (denemeDurum === 'yok') { ekle(kok, h('div', { class: 'kutu' }, h('p', null, 'Deneme soruları yüklenemedi. İnternete bağlanıp sayfayı yenile.'))); cikmisKutusu(kok); return; }
    if (sinav) { if (kalanSn() <= 0) { sinavBitir(true); return; } sinavCiz(kok); return; }
    if (sonuc) { sonucCiz(kok); return; }
    if (alistirma) { alistirmaCiz(kok); return; }
    listeCiz(kok);
  }
  function listeCiz(kok) {
    var g = bugun();
    var dk = h('div', { class: 'kutu' }, h('h2', null, 'Tam deneme sınavı'),
      h('p', { class: 'kucuk' }, 'Gerçek sınavdaki sırayla 80 soru, 180 dakika. Yanlış cevap doğruyu götürmez, bu yüzden boş bırakma. Puan = doğru sayısı × 1,25.'),
      h('p', { class: 'kucuk ikincil' }, 'Planda Deneme 1 ' + tarihYaz(DENEME1_GUN) + ', Deneme 2 ' + tarihYaz(DENEME2_GUN) + ' günü. Bir denemeyi çözdükten sonra soruları tanıdık gelir; bu yüzden planlanan güne saklaman iyi olur.'));
    DENEME_LISTE.filter(function (s) { return s.tur === 'deneme'; }).forEach(function (s) {
      var kayitlar = state.exams.filter(function (e) { return e.id === s.id; }), son = kayitlar[kayitlar.length - 1];
      var durum = son ? 'Son çözüm ' + tarihYaz(son.d) + ': ' + denemeDogru(son) + ' doğru, puan ' + puanYaz(denemePuani(son)) : 'Henüz çözülmedi.';
      var dugmeler = h('div', { class: 'satir' });
      if (baslatOnay === s.id) {
        ekle(dugmeler, h('button', { type: 'button', class: 'btn ana', id: 'sinav-baslat-' + s.id, onclick: function () { sinavBaslat(s.id); } }, '180 dakikayı başlat'),
          h('button', { type: 'button', class: 'btn ince', onclick: function () { baslatOnay = null; denemeCiz(); } }, 'Vazgeç'));
      } else {
        ekle(dugmeler, h('button', { type: 'button', class: son ? 'btn' : 'btn ana', id: 'deneme-' + s.id, onclick: function () { baslatOnay = s.id; denemeCiz(); } }, son ? 'Yeniden çöz' : 'Başla'));
        if (son) ekle(dugmeler, h('button', { type: 'button', class: 'btn', id: 'sonuc-' + s.id, onclick: function () { sonuc = { e: son, hepsi: false }; denemeCiz(); } }, 'Sonucu incele'));
      }
      ekle(dk, h('div', { class: 'deneme-satir' }, h('b', null, s.ad), h('p', { class: 'kucuk ikincil' }, durum),
        baslatOnay === s.id ? h('p', { class: 'kucuk' }, 'Süre başlayınca durmaz; sayfayı kapatsan da işler. Cevapların bu tarayıcıda saklanır.') : null, dugmeler));
    });
    ekle(kok, dk);

    var havuz = alistirmaHavuzu();
    var bs = h('select', { class: 'secim', id: 'bolum-sec', 'aria-label': 'Bölüm' }, BOLUM_SIRA.map(function (b) {
      return h('option', { value: b }, BOLUM_AD[b] + ' · ' + havuz.filter(function (x) { return x.q.b === b; }).length + ' soru');
    }));
    bs.value = gununBolumu(g);
    var ns = h('select', { class: 'secim', id: 'bolum-sayi', 'aria-label': 'Soru sayısı' }, [5, 10, 15].map(function (n) { return h('option', { value: n }, n + ' soru'); }));
    ns.value = gununBolumu(g) && faz(g).no >= 2 ? '10' : '5';
    var bk = h('div', { class: 'kutu' }, h('h2', null, 'Bölüm alıştırması'),
      h('p', { class: 'kucuk' }, 'Tek bir bölümden sorular, her cevaptan sonra açıklama. Bugünün bölümü seçili geldi. Sorular ayrı bir alıştırma bankasından gelir; çözdüğün denemelerin soruları da eklenir.'),
      h('div', { class: 'satir' }, bs, ns),
      h('button', { type: 'button', class: 'btn ana bosluk-ust', id: 'bolum-basla', onclick: function () { bolumAlistirmaBaslat(bs.value, parseInt(ns.value, 10), false); } }, 'Alıştırmaya başla'));
    if (state.qw.length) ekle(bk, h('button', { type: 'button', class: 'btn bosluk-ust', id: 'yanlis-sorular', onclick: function () { bolumAlistirmaBaslat('yanlis', 10, false); } }, 'Yanlış yaptığım soruları tekrar çöz (' + state.qw.length + ')'));
    ekle(kok, bk);
    cikmisKutusu(kok);
  }
  function cikmisKutusu(kok) {
    ekle(kok, h('div', { class: 'kutu' }, h('h2', null, 'Çıkmış sorular (ÖSYM)'),
      h('p', { class: 'kucuk' }, 'ÖSYM geçmiş YÖKDİL sınavlarının soru kitapçıklarını ve cevap anahtarlarını kendi sitesinde yayımlıyor. Fen Bilimleri kitapçığını oradan açabilirsin. Bu sitedeki sorular özgündür; ÖSYM sorularından alınmadı.'),
      h('ul', { class: 'notlar baglantilar' }, CIKMIS.map(function (c) { return h('li', null, h('a', { href: c[1], target: '_blank', rel: 'noopener noreferrer' }, c[0])); }))));
  }
  function sinavCiz(kok) {
    var set = DENEMELER[sinav.id], q = set.sorular[sinav.i], cevapli = sinav.cv.filter(function (x) { return x >= 0; }).length;
    var k = kalanSn();
    ekle(kok, h('div', { class: 'sinav-ust' },
      h('div', null, h('b', null, set.ad), h('span', { class: 'kucuk ikincil' }, ' · ' + cevapli + '/80 cevaplandı')),
      h('span', { class: 'sinav-sure' + (k < 600 ? ' az' : ''), id: 'sinav-sure', role: 'timer', 'aria-label': 'Kalan süre' }, sureMetni(k)),
      h('div', { class: 'satir' },
        h('button', { type: 'button', class: 'btn ince', id: 'harita-ac', 'aria-expanded': sinav.harita ? 'true' : 'false', onclick: function () { sinav.harita = !sinav.harita; denemeCiz(); } }, 'Soru haritası'),
        h('button', { type: 'button', class: 'btn ince', id: 'sinav-bitir', onclick: function () { sinav.onay = true; denemeCiz(); } }, 'Bitir'))));
    if (sinav.onay) {
      var bos = 80 - cevapli;
      ekle(kok, h('div', { class: 'kutu vurgu' }, h('p', null, bos ? bos + ' soru boş. Yanlış cevap puan götürmez; boşları tahminle doldurman daha iyi olur.' : 'Bütün sorular cevaplandı.'),
        h('p', null, 'Denemeyi bitirmek istiyor musun?'),
        h('div', { class: 'satir' }, h('button', { type: 'button', class: 'btn onay', id: 'sinav-bitir-onay', onclick: function () { sinavBitir(false); } }, 'Evet, bitir'),
          h('button', { type: 'button', class: 'btn', onclick: function () { sinav.onay = false; denemeCiz(); } }, 'Devam et'))));
    }
    if (sinav.harita) {
      var izgara = h('div', { class: 'harita', role: 'group', 'aria-label': 'Soru haritası' });
      sinav.cv.forEach(function (x, i) {
        ekle(izgara, h('button', { type: 'button', class: 'harita-btn' + (x >= 0 ? ' cevapli' : '') + (i === sinav.i ? ' simdi' : ''), 'aria-label': 'Soru ' + (i + 1) + (x >= 0 ? ', cevaplandı' : ', boş'),
          onclick: function () { sinav.harita = false; sinavGit(i); } }, String(i + 1)));
      });
      ekle(kok, h('div', { class: 'kutu' }, izgara));
    }
    var kutu = h('div', { class: 'kutu soru-kutu' }, h('p', { class: 'kucuk ikincil' }, 'Soru ' + q.n + '/80 · ' + BOLUM_AD[q.b]), soruGovdesi(set, q),
      secenekCiz(q, sinav.cv[sinav.i], false, sinavSec),
      h('div', { class: 'satir ara bosluk-ust' },
        h('button', { type: 'button', class: 'btn', id: 'sinav-onceki', disabled: sinav.i === 0, onclick: function () { sinavGit(sinav.i - 1); } }, '← Önceki'),
        h('button', { type: 'button', class: 'btn ana', id: 'sinav-sonraki', disabled: sinav.i === 79, onclick: function () { sinavGit(sinav.i + 1); } }, 'Sonraki →')),
      h('p', { class: 'cok-kucuk' }, 'Klavye: A–E seçer, oklar soru değiştirir. Seçili şıkka yeniden basınca cevap silinir.'));
    ekle(kok, kutu);
  }
  function sonucCiz(kok) {
    var e = sonuc.e, set = DENEMELER[e.id];
    if (!set) { sonuc = null; listeCiz(kok); return; }
    var ok = 0, yanlis = 0, bos = 0, bolumler = {};
    set.sorular.forEach(function (q, i) {
      var c = 'ABCDE'.indexOf(e.cv[i]);
      if (!bolumler[q.b]) bolumler[q.b] = { ok: 0, n: 0 };
      bolumler[q.b].n++;
      if (c < 0) bos++; else if (c === q.c) { ok++; bolumler[q.b].ok++; } else yanlis++;
    });
    ekle(kok, h('div', { class: 'kutu' }, h('h2', null, set.ad + ' sonucu'),
      h('div', { class: 'sayilar' },
        h('div', { class: 'sayi' }, h('b', null, String(ok)), h('span', null, 'doğru')),
        h('div', { class: 'sayi' }, h('b', null, String(yanlis)), h('span', null, 'yanlış')),
        h('div', { class: 'sayi' }, h('b', null, String(bos)), h('span', null, 'boş')),
        h('div', { class: 'sayi' }, h('b', null, puanYaz(ok * 1.25)), h('span', null, 'puan (100 üzerinden)'))),
      h('p', { class: 'kucuk ikincil' }, tarihYaz(e.d, true) + ' · ' + Math.round(e.sn / 60) + ' dakika sürdü. YÖKDİL\'de puan doğru sayısından hesaplanır; yanlışlar düşülmez.')));
    var zayif = BOLUM_SIRA.slice().sort(function (a, b) { return bolumler[a].ok / bolumler[a].n - bolumler[b].ok / bolumler[b].n; })[0];
    var tablo = h('table', { class: 'bolum-tablo' }, h('thead', null, h('tr', null, h('th', { scope: 'col' }, 'Bölüm'), h('th', { scope: 'col' }, 'Doğru'))),
      h('tbody', null, BOLUM_SIRA.map(function (b) { return h('tr', { class: b === zayif ? 'zayif' : '' }, h('td', null, BOLUM_AD[b]), h('td', null, bolumler[b].ok + '/' + bolumler[b].n)); })));
    ekle(kok, h('div', { class: 'kutu' }, h('h2', null, 'Bölümlere göre'), tablo,
      h('p', { class: 'kucuk bosluk-ust' }, 'En zayıf bölüm: ' + BOLUM_AD[zayif] + '.'),
      h('button', { type: 'button', class: 'btn', id: 'zayif-alistir', onclick: function () { sonuc = null; bolumAlistirmaBaslat(zayif, 10, false); } }, 'Bu bölümden alıştırma yap')));
    var inc = h('div', { class: 'kutu' }, h('div', { class: 'satir ara' }, h('h2', null, 'Soruları incele'),
      h('button', { type: 'button', class: 'btn ince', id: 'inceleme-filtre', onclick: function () { sonuc.hepsi = !sonuc.hepsi; denemeCiz(); } }, sonuc.hepsi ? 'Yalnız yanlış ve boşlar' : 'Bütün sorular')));
    var liste = h('div', { class: 'inceleme' }), gosterilen = 0;
    set.sorular.forEach(function (q, i) {
      var c = 'ABCDE'.indexOf(e.cv[i]);
      if (!sonuc.hepsi && c === q.c) return;
      gosterilen++;
      var isaret = c < 0 ? 'boş' : (c === q.c ? '✓ doğru' : '✗ yanlış');
      ekle(liste, h('details', { class: 'inceleme-soru' + (c === q.c ? ' dogru' : '') }, h('summary', null, 'Soru ' + q.n + ' · ' + BOLUM_AD[q.b] + ' · ' + isaret),
        soruGovdesi(set, q), secenekCiz(q, c, true, null), aciklamaKutusu(q, c)));
    });
    if (!gosterilen) ekle(liste, h('p', null, 'Yanlış ya da boş soru yok.'));
    ekle(inc, liste);
    ekle(kok, inc);
    ekle(kok, h('button', { type: 'button', class: 'btn', id: 'denemelere-don', onclick: function () { sonuc = null; denemeCiz(); } }, 'Denemelere dön'));
  }
  function denemeSonucAc(id) {
    var kayitlar = state.exams.filter(function (e) { return e.id === id; });
    sinav = sinav || null; alistirma = null;
    if (kayitlar.length && !sinav) sonuc = { e: kayitlar[kayitlar.length - 1], hepsi: false };
    else if (!kayitlar.length) bildir('Bu deneme henüz çözülmedi.');
    sekmeGit('deneme');
  }
  function denemeAc() { alistirma = null; sonuc = null; sekmeGit('deneme'); }

  // ----- Bölüm alıştırması -----
  function alistirmaHavuzu() {
    var hv = [];
    DENEME_LISTE.forEach(function (s) {
      var cozuldu = state.exams.some(function (e) { return e.id === s.id; });
      if (s.tur !== 'alistirma' && !cozuldu) return; // çözülmemiş denemeler saklı kalır
      s.sorular.forEach(function (q) { hv.push({ set: s, q: q }); });
    });
    return hv;
  }
  function bolumAlistirmaBaslat(bolum, n, gunluk) {
    if (denemeDurum !== 'hazir') { bildir('Sorular henüz yüklenmedi.'); return; }
    var hv = alistirmaHavuzu(), secilen = [];
    if (bolum === 'karma') {
      // Her açık bölümden k.n soru; metne bağlı bölümde (boşluklu metin) tek metnin k.n boşluğu, yanlış yapılan boşluk önce.
      karmaAcik(bugun()).forEach(function (k) {
        var tur = hv.filter(function (x) { return x.q.b === k.b; });
        if (k.ad === 'bağlaç' && tur.some(function (x) { return baglacSorusu(x.q); })) tur = tur.filter(function (x) { return baglacSorusu(x.q); });
        var grup = soruSec(tur, 1);
        grup.sort(function (x, y) { return yanlisVar(y) - yanlisVar(x) || x.q.n - y.q.n; });
        secilen = secilen.concat(grup.slice(0, k.n).sort(function (x, y) { return x.q.n - y.q.n; }));
      });
      if (!secilen.length) { bildir('Önce bir bağlaç, çeviri ya da boşluklu metin dersini bitir.'); return; }
    } else {
      if (bolum === 'yanlis') hv = hv.filter(yanlisVar);
      else if (bolum === 'baglac') hv = hv.filter(function (x) { return baglacSorusu(x.q); });
      else if (BAGLAC_GRUP[bolum]) hv = hv.filter(function (x) { return baglacGrubu(x.q) === bolum; });
      else hv = hv.filter(function (x) { return x.q.b === bolum; });
      if (!hv.length) { bildir('Bu bölümde soru yok.'); return; }
      secilen = soruSec(hv, n);
    }
    alistirma = { sorular: secilen, i: 0, dogru: 0, cevap: null, gunluk: !!gunluk, kayitli: false, bolum: bolum };
    sinav = sinav || null; sonuc = null;
    if (aktif === 'deneme') denemeCiz(); else sekmeGit('deneme');
  }
  function yanlisVar(x) { return state.qw.indexOf(x.set.id + ':' + x.q.n) >= 0 ? 1 : 0; }
  /* Havuzdan en az n soru seçer. Aynı metne bağlı sorular birlikte gelir; daha önce yanlış yapılanlar önce. */
  function soruSec(hv, n) {
    var gruplar = {}, sira = [];
    hv.forEach(function (x) { var a = x.set.id + ':' + (x.q.p || ('s' + x.q.n)); if (!gruplar[a]) { gruplar[a] = []; sira.push(a); } gruplar[a].push(x); });
    var yanlisMi = function (a) { return gruplar[a].some(yanlisVar); };
    var karisik = karistir(sira), once = karisik.filter(yanlisMi), sonra = karisik.filter(function (a) { return !yanlisMi(a); });
    var secilen = [];
    once.concat(sonra).forEach(function (a) { if (secilen.length < n) secilen = secilen.concat(gruplar[a].sort(function (x, y) { return x.q.n - y.q.n; })); });
    return secilen;
  }
  function alistirmaCevapla(i) {
    if (!alistirma || alistirma.cevap !== null) return;
    var x = alistirma.sorular[alistirma.i];
    alistirma.cevap = i;
    if (i === x.q.c) alistirma.dogru++;
    else { alistirma.yanlisB = alistirma.yanlisB || {}; alistirma.yanlisB[x.q.b] = 1; }
    yanlisIsle(x.set.id, x.q.n, i === x.q.c); kaydet();
    denemeCiz();
  }
  function alistirmaCiz(kok) {
    var a = alistirma, x = a.sorular[a.i];
    if (!x) { alistirmaSonu(kok); return; }
    var kutu = h('div', { class: 'kutu soru-kutu' });
    ekle(kutu, h('div', { class: 'satir ara' }, h('span', { class: 'kucuk ikincil' }, 'Soru ' + (a.i + 1) + '/' + a.sorular.length + ' · ' + BOLUM_AD[x.q.b] + ' · doğru ' + a.dogru),
      h('button', { type: 'button', class: 'btn ince', onclick: function () { alistirma = null; denemeCiz(); } }, 'Bırak')));
    ekle(kutu, soruGovdesi(x.set, x.q));
    ekle(kutu, secenekCiz(x.q, a.cevap === null ? -1 : a.cevap, a.cevap !== null, a.cevap === null ? alistirmaCevapla : null));
    if (a.cevap !== null) {
      ekle(kutu, aciklamaKutusu(x.q, a.cevap));
      ekle(kutu, h('button', { type: 'button', class: 'btn ana bosluk-ust', id: 'alistirma-sonraki', onclick: function () { a.i++; a.cevap = null; denemeCiz(); } },
        a.i + 1 < a.sorular.length ? 'Sonraki soru' : 'Sonucu gör'));
    }
    ekle(kok, kutu);
    var odak = a.cevap !== null ? $('#alistirma-sonraki') : null;
    if (odak) odak.focus();
  }
  function alistirmaSonu(kok) {
    var a = alistirma;
    if (!a.kayitli) {
      state.tests.push({ d: bugun(), ty: a.bolum === 'karma' ? 'gunkarma' : 'bolum', n: a.sorular.length, ok: a.dogru });
      if (state.tests.length > 500) state.tests = state.tests.slice(-500);
      a.kayitli = true; kaydet();
    }
    ekle(kok, h('div', { class: 'kutu' }, h('h2', null, 'Sonuç: ' + a.dogru + '/' + a.sorular.length),
      h('p', null, 'Başarı: %' + Math.round(100 * a.dogru / a.sorular.length)),
      h('p', { class: 'kucuk ikincil' }, 'Yanlış yaptığın sorular “Yanlış yaptığım sorular” listesine eklendi; doğru çözünce listeden çıkar.'),
      karmaDersOnerisi(a),
      h('div', { class: 'satir bosluk-ust' },
        h('button', { type: 'button', class: 'btn', id: 'alistirma-bitti', onclick: function () { alistirma = null; denemeCiz(); } }, 'Sorulara dön'),
        a.gunluk ? h('button', { type: 'button', class: 'btn ana', id: 'bugune-don2', onclick: function () { alistirma = null; sekmeGit('bugun'); } }, 'Bugünün adımlarına dön') : null)));
  }

  /* Karışık alıştırmada yanlış yapılan bölümün dersine tek dokunuşla dönüş: yanlış, dersin hangi adımının unutulduğunu gösterir. */
  function karmaDersOnerisi(a) {
    if (a.bolum !== 'karma' || !a.yanlisB) return null;
    var dersler = KARMA.filter(function (k) { return a.yanlisB[k.b]; }).map(function (k) { return DERSLER.filter(function (x) { return x.id === k.ders; })[0]; }).filter(Boolean);
    if (!dersler.length) return null;
    return h('div', { class: 'bosluk-ust karma-ders' }, h('p', { class: 'kucuk' }, 'Yanlış yaptığın türün dersine bir göz at (2 dakika):'),
      h('div', { class: 'satir' }, dersler.map(function (x) { return h('button', { type: 'button', class: 'btn ince', 'data-ders': x.id, onclick: function () { alistirma = null; dersAc(x.id); } }, x.baslik); })));
  }
  /* İlerleme sekmesi için deneme özeti */
  function denemeOzetKutusu() {
    var kayitlar = state.exams.filter(function (e) { return DENEMELER[e.id]; });
    var bolumTest = state.tests.filter(function (t) { return t.ty === 'bolum'; });
    if (!kayitlar.length && !bolumTest.length) return null;
    var kutu = h('div', { class: 'kutu' }, h('h2', null, 'Denemeler ve alıştırmalar'));
    if (kayitlar.length) ekle(kutu, h('ul', { class: 'notlar' }, kayitlar.slice(-10).reverse().map(function (e) {
      return h('li', null, tarihYaz(e.d, true) + ': ' + DENEMELER[e.id].ad + ', ' + denemeDogru(e) + '/80 doğru, puan ' + puanYaz(denemePuani(e)));
    })));
    if (bolumTest.length) {
      var top = bolumTest.reduce(function (t, x) { return t + x.n; }, 0), dg = bolumTest.reduce(function (t, x) { return t + x.ok; }, 0);
      ekle(kutu, h('p', { class: 'kucuk' }, 'Bölüm alıştırması: ' + bolumTest.length + ' kez, ' + top + ' soruda %' + Math.round(100 * dg / top) + ' doğru.'));
    }
    return kutu;
  }

  // ---------- Üst düğmeler: süre, kılavuz, yedek ----------
  var sure = { kalan: 25 * 60, zaman: null };
  function sureGoster() {
    var m = Math.floor(sure.kalan / 60), s = sure.kalan % 60;
    $('#sure-yazi').textContent = (m < 10 ? '0' : '') + m + ':' + (s < 10 ? '0' : '') + s;
  }
  function sureDugmesi() {
    var b = $('#btn-sure');
    if (sure.zaman) { clearInterval(sure.zaman); sure.zaman = null; b.classList.remove('calisiyor'); b.setAttribute('aria-pressed', 'false'); return; }
    b.classList.add('calisiyor'); b.setAttribute('aria-pressed', 'true');
    sure.zaman = setInterval(function () {
      sure.kalan--;
      if (sure.kalan <= 0) {
        clearInterval(sure.zaman); sure.zaman = null; sure.kalan = 25 * 60; b.classList.remove('calisiyor'); b.setAttribute('aria-pressed', 'false');
        bildir('25 dakika doldu. 5 dakika ara ver, sonra devam et.');
      }
      sureGoster();
    }, 1000);
  }
  function kilavuz() {
    modalAc('Nasıl çalışılır?', h('div', { class: 'kilavuz' },
      h('p', null, 'Bu site, kelimeyi uzun süreli belleğe yerleştirmek için araştırmalarda en güçlü bulunan iki yöntemi birleştirir: kendini sınama (cevabı görmeden hatırlamaya çalışmak) ve aralıklı tekrar (tam unutmak üzereyken tekrar etmek).'),
      h('h3', null, 'Her gün'),
      h('ul', null,
        h('li', null, 'Önce “Bugün” bölümündeki tekrarları bitir. Tekrarlar yeni kelimeden önemlidir.'),
        h('li', null, 'Sonra yeni kelimeleri öğren. Yeni kelime önce bir kez tanıtılır, birkaç kart sonra senden hatırlaman istenir.'),
        h('li', null, 'Cevabı görmeden önce anlamını gerçekten aklından söyle. Sadece bakıp geçmek işe yaramaz.'),
        h('li', null, 'Notu dürüst ver: unuttuysan “Tekrar”. Program aralıkları buna göre kurar.')),
      h('h3', null, 'Resim ve ses'),
      h('ul', null,
        h('li', null, 'Resimli kartta önce resme bak ve anlamı resimden çıkarmaya çalış; resim, kelimenin anlattığı olayı veya önce/sonra değişimini gösterir. Resim yalnız yardımcıdır, kelimeyi resimsiz de hatırlamaya çalış.'),
        h('li', null, 'Kartlar > Kelimeler listesinde resimli kelimelerin yanında küçük resmi görünür; dokununca kart büyük resimle açılır. Bugün’de yeni kelime tanıtılırken de resim anlamla birlikte çıkar. Denemenin 20 kelimesi listede resimsiz kalır.'),
        h('li', null, '🔊 ile kelimeyi dinle ve yüksek sesle tekrar et. Söylemek ve yazmak, yalnız tanımaktan daha kalıcıdır.'),
        h('li', null, '“Resimle öğren” (Kartlar > 🖼 Resimle, Bugün’de de düğmesi var) kısa bir turdur: kelimeyi resmi, sesi, Türkçesi ve örnek cümlesiyle tanırsın; sonra resimleri kelimelerle eşleştirir, sesi dinleyip doğru resmi seçersin; en sonda yalnız resme bakıp İngilizcesini yazarsın. Bir tur en çok 8 kelime ve 5 dakikadır. Yalnız son adım kartı etkiler: bilemediğin kelime bugünkü tekrara eklenir, bildiğin yeni kelimenin ilk tekrarı ertesi gün gelir.'),
        h('li', null, 'Gece çalışıyorsan Ayarlar > Görünüm’den “Koyu”yu seç (ya da “Cihaza göre” bırak). Kelime resimleri koyu temada da beyaz zeminde kalır, okunur.')),
      h('h3', null, 'Site bildiğini nasıl ölçer?'),
      h('ul', null,
        h('li', null, 'Bazı tekrarlarda Türkçe anlamı görüp İngilizcesini yazarsın. Burada doğru mu yanlış mı sen değil site karar verir: yanlışsa yalnız “Tekrar”, küçük yazım hatasında en çok “Zor” seçilebilir. Ayarlardan kapatılabilir.'),
        h('li', null, 'Testler sekmesinde “Dinle-yaz” (kelimeyi dinleyip yazarsın; tarayıcında ses varsa görünür) ve “Resimden kelime” (çizime bakıp İngilizcesini yazarsın) türleri var. Tarayıcın konuşmayı tanıyorsa “Sesli telaffuz” da çıkar: kelimeyi dinler, kendin söylersin. Bunlar kartların tekrar zamanını değiştirmez.'),
        h('li', null, 'Aynı yazılıp başka anlama gelen kelimelerde (minute: çok küçük, novel: yeni) kartta sarı bir “Dikkat” notu var. Söylenişi dakika anlamından farklı olan minute, tarayıcının sesi onu yanlış okuyabileceği için Dinle-yaz ve Sesli telaffuza girmez.'),
        h('li', null, 'İlerleme’deki “Ölçülen bilgi” kutusu, sitenin doğru/yanlış kararı verdiği yazılı ve sesli ölçümleri kendi puanınla hatırlama oranının yanında gösterir.'),
        h('li', null, 'Bugün’de bazen “Habersiz yoklama” adımı çıkar: birkaç gün önce öğrendiğin kelimelerden birkaçının İngilizcesini yazarsın. Testler’deki “Kaç kelime biliyorum?” listenin ne kadarını bildiğini tahmin eder.')),
      h('h3', null, 'Plan ve denemeler'),
      h('ul', null,
        h('li', null, '“Bugün” ekranındaki adımları sırayla yap; Plan sekmesi sınava kadar her günü gösterir.'),
        h('li', null, 'İngilizceye yeni başlıyorsan “Okuma” bölümündeki temel dersleri sırayla çalış; hikâyeler A1’den başlar.'),
        h('li', null, 'Okurken önce cümleyi kendin anlamaya çalış, sonra kelimeye dokun; açılan kutudan anlamına ve cümlenin Türkçesine bak. Bir cümleyi ya da birkaç kelimeyi seçersen seçtiğin yerin Türkçesi, listedeki bir kalıpsa anlamı çıkar.'),
        h('li', null, 'Deneme 1’i 24 Ocak, Deneme 2’yi 21 Şubat Pazar günü 180 dakikada, ara vermeden çöz. Ertesi gün yanlışları açıklamalarıyla incele.'),
        h('li', null, 'Bölüm alıştırması her gün başka bir bölümü getirir. Yanlış yaptığın sorular ayrı listede birikir.')),
      h('h3', null, 'Notlar ne demek?'),
      h('ul', null,
        h('li', null, h('b', null, 'Tekrar: '), 'hatırlayamadım. Kart bugün yeniden gelir.'),
        h('li', null, h('b', null, 'Zor: '), 'zorlandım ama hatırladım.'),
        h('li', null, h('b', null, 'İyi: '), 'biraz düşünüp hatırladım. En sık bunu kullan.'),
        h('li', null, h('b', null, 'Kolay: '), 'hemen bildim.')),
      h('h3', null, 'Hafızayı güçlendiren eklemeler'),
      h('ul', null,
        h('li', null, 'Yeni kelimeleri akşam çalışmak: ilk tekrar ertesi gün gelir, arada uyku olur.'),
        h('li', null, 'Kökü veya Türkçe benzeri olan kelimelerde önce anlamı tahmin etmen istenir.'),
        h('li', null, 'Yanlış dostlar kırmızı kutuyla işaretlidir (ör. “fragment” fragman değil, parça).'),
        h('li', null, '4 kez unutulan kelime “zor kelime” olur; ona kendi hafıza notunu yaz.'),
        h('li', null, 'Oturmuş kelimelerde arada bir kendi cümleni yazman istenir.')),
      h('h3', null, 'Kayıt ve yedek'),
      h('p', null, 'İlerleme bu tarayıcıda saklanır, hesap yoktur. Telefon değiştirirken veya tarayıcı verilerini silmeden önce “Yedekle” ile kodunu al. Kodu başka cihazda yüklediğinde iki cihazın ilerlemesi birleşir.'),
      h('p', { class: 'cok-kucuk' }, 'Aralık hesabı FSRS-6 algoritmasıyla yapılır (ts-fsrs, MIT lisansı). Sınav tarihleri ÖSYM 2027 takvimine göredir; ÖSYM\'den kontrol edin.')));
  }
  function yedekModal() {
    var kod = yedekKodu();
    var cikis = h('textarea', { class: 'kod', readonly: true, 'aria-label': 'Yedek kodu', rows: 4 });
    cikis.value = kod;
    var durum = h('p', { class: 'kucuk', role: 'status' });
    var giris = h('textarea', { class: 'kod', 'aria-label': 'Yüklenecek yedek kodu', placeholder: 'YFK1- ile başlayan kodu buraya yapıştır', rows: 4 });
    var dosya = h('input', { type: 'file', accept: '.txt,text/plain', 'aria-label': 'Yedek dosyası seç' });
    dosya.addEventListener('change', function () {
      var f = dosya.files && dosya.files[0]; if (!f) return;
      if (f.size > 8000000) { durum.textContent = 'Dosya çok büyük.'; return; }
      var r = new FileReader();
      r.onload = function () { giris.value = String(r.result || ''); durum.textContent = 'Dosya okundu. Yüklemek için düğmeye bas.'; };
      r.readAsText(f);
    });
    function kopyala() {
      function eski() { cikis.focus(); cikis.select(); try { document.execCommand('copy'); durum.textContent = 'Kod kopyalandı. Güvenli bir yere yapıştır (ör. kendine e-posta).'; yedekAlindi(); } catch (e) { durum.textContent = 'Kopyalanamadı; kodu seçip elle kopyala.'; } }
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(kod).then(function () { durum.textContent = 'Kod kopyalandı. Güvenli bir yere yapıştır (ör. kendine e-posta).'; yedekAlindi(); }, eski);
      else eski();
    }
    function indir() {
      var t = new Date(), ad = 'yokdil-fen-yedek-' + t.getFullYear() + '-' + ('0' + (t.getMonth() + 1)).slice(-2) + '-' + ('0' + t.getDate()).slice(-2) + '.txt';
      var url = URL.createObjectURL(new Blob([kod], { type: 'text/plain' }));
      var a = h('a', { href: url, download: ad }); document.body.appendChild(a); a.click(); a.remove();
      setTimeout(function () { URL.revokeObjectURL(url); }, 1000);
      yedekAlindi(); durum.textContent = 'Dosya indirildi: ' + ad;
    }
    function yukle() {
      if (!giris.value.trim()) { durum.textContent = 'Önce yedek kodunu kutuya yapıştır ya da yedek dosyasını seç.'; durum.className = 'kucuk hata'; giris.focus(); return; }
      var gelen = yedekCoz(giris.value.trim());
      if (!gelen) { durum.textContent = 'Geçersiz yedek kodu.'; durum.className = 'kucuk hata'; return; }
      var r = birlestir(gelen);
      if (!kaydet() && !depoYok) { durum.textContent = 'Birleştirildi ama kaydedilemedi.'; return; }
      durum.className = 'kucuk'; durum.textContent = 'Yedek birleştirildi: ' + r.eklenen + ' yeni kart, ' + r.guncellenen + ' kart güncellendi.';
      giris.value = ''; oturum = null; hepsiniCiz();
    }
    modalAc('Yedekle ve taşı', [
      h('p', { class: 'kucuk' }, 'İlerlemen yalnızca bu tarayıcıda. Bu kodu sakla; başka cihazda yükleyince ilerlemeler birleşir. Ayarlar yedeğe dahil değildir.'),
      h('p', { class: 'kucuk', id: 'yedek-son' }, (function () { var s = sonYedek(); return s ? 'Son yedek: ' + new Date(s).toLocaleDateString('tr-TR', { day: 'numeric', month: 'long', year: 'numeric' }) + '.' : 'Bu cihazda henüz yedek alınmadı.'; })() +
        (kaliciDepo === true ? ' Tarayıcı bu siteye kalıcı kayıt izni verdi.' : kaliciDepo === false ? ' Tarayıcı kalıcı kayıt izni vermedi; düzenli yedek al.' : '')),
      iosTarayici() ? h('p', { class: 'kucuk' }, IOS_NOTU) : null,
      h('h3', null, 'Yedek al (' + Object.keys(state.cards).length + ' kart)'), cikis,
      h('div', { class: 'satir' }, h('button', { type: 'button', class: 'btn ana', id: 'yedek-kopyala', onclick: kopyala }, 'Kodu kopyala'),
        h('button', { type: 'button', class: 'btn', id: 'yedek-indir', onclick: indir }, 'Dosya olarak indir')),
      h('h3', { class: 'bosluk-ust' }, 'Yedek yükle'), giris, dosya,
      h('div', { class: 'satir bosluk-ust' }, h('button', { type: 'button', class: 'btn onay', id: 'yedek-yukle', onclick: yukle }, 'Kodu birleştirerek yükle')),
      durum]);
  }

  // ---------- Okuma parçaları ve temel dersler ----------
  var OKUMA = { parcalar: [], hikayeler: [], haberler: [], sozluk: {} }, DERSLER = [], okumaDurum = 'bekliyor'; // bekliyor | hazir | yok
  var acikParca = null, acikDers = null, acikBolum = null, acikHaber = null, parcaCevap = {}, dersCevap = {}, hikayeCevap = {}, haberCevap = {};
  var SEVIYE_AD = { 1: '1. seviye: kısa hikâyeler', 2: '2. seviye: kısa bilim yazıları', 3: '3. seviye: sınava yaklaşan parçalar' };
  var SOZCUK_AYIR = /([A-Za-z]+(?:['’][A-Za-z]+)?)/;

  function okumaKur(veri, dersler) {
    var tamam = veri && Array.isArray(veri.parcalar) && veri.sozluk && Array.isArray(dersler);
    OKUMA = tamam ? { parcalar: veri.parcalar, hikayeler: veri.hikayeler || [], haberler: veri.haberler || [], sozluk: veri.sozluk } : { parcalar: [], hikayeler: [], haberler: [], sozluk: {} };
    DERSLER = tamam ? dersler : [];
    okumaDurum = tamam && OKUMA.parcalar.length && DERSLER.length ? 'hazir' : 'yok';
  }
  function okumaYukle() {
    function al(yol) { return fetch(yol, { cache: 'no-cache' }).then(function (r) { if (!r.ok) throw new Error(yol); return r.json(); }); }
    return Promise.all([al('data/okuma.json'), al('data/dersler.json')]);
  }
  /* Kimliklerden henüz bitirilmemiş ilkini döndürür. */
  function siradaki(liste) { return liste.filter(function (x) { return !state.done[x.id]; })[0] || null; }
  function bitir(id, alan_) {
    var g = bugun();
    state.done[id] = g;
    gunluk(g)[alan_] = 1;
    kaydet();
  }
  function dinleDugmesi(metin, etiket) {
    if (!('speechSynthesis' in window)) return null;
    return h('button', { type: 'button', class: 'ses', 'aria-label': etiket || 'Cümleyi seslendir', onclick: function () { konus(metin); } }, '🔊');
  }
  /* Uzun metin tek seferde okutulunca bazı tarayıcılar yarıda kesiyor; cümle cümle sıraya konur. */
  function konusSirayla(cumleler) {
    if (!('speechSynthesis' in window) || typeof window.SpeechSynthesisUtterance !== 'function') return;
    try {
      window.speechSynthesis.cancel();
      cumleler.forEach(function (metin) {
        var u = new window.SpeechSynthesisUtterance(metin);
        u.lang = state.settings.voice; u.rate = 0.9;
        window.speechSynthesis.speak(u);
      });
    } catch (e) { /* ses yoksa sessiz geç */ }
  }
  function sesiDurdur() { try { if (window.speechSynthesis) window.speechSynthesis.cancel(); } catch (e) { /* geç */ } }
  function yukleniyorKutusu(kok) {
    ekle(kok, h('p', { class: okumaDurum === 'bekliyor' ? 'yukleniyor' : 'uyari hata' },
      okumaDurum === 'bekliyor' ? 'Yükleniyor…' : 'Okuma parçaları yüklenemedi. İnternet bağlantını kontrol edip sayfayı yenile.'));
  }
  function listeDugmesi(x, sonraki, altYazi, ac) {
    var biten = !!state.done[x.id];
    return h('li', null, h('button', { type: 'button', class: 'okuma-oge' + (x === sonraki ? ' sirada' : ''), 'data-id': x.id, onclick: ac },
      h('span', { class: 'isaret', 'aria-hidden': 'true' }, biten ? '✓' : '○'),
      h('span', null, h('b', null, x.baslik), h('small', null, altYazi + (x === sonraki ? ' · sıradaki' : '') + (biten ? ' · bitti' : '')))));
  }

  function sozcukGoster(metin, panel, cumle, ceviri) {
    var k = metin.toLowerCase().replace('’', "'"), kayit = OKUMA.sozluk[k], w = kayit && kayit[1] ? BY_ID[kayit[1]] : null;
    var cumleTr = h('p', { class: 'sozcuk-cumle', hidden: true }, ceviri);
    bosalt(panel);
    ekle(panel, h('div', { class: 'sozcuk-ic' },
      h('div', null, h('b', null, metin), ' ', dinleDugmesi(metin, metin + ' kelimesini seslendir'), h('div', { class: 'sozcuk-anlam' }, kayit ? kayit[0] : 'Bu kelime sözlükte yok.')),
      h('div', { class: 'sozcuk-dugme' },
        kayit ? bavulDugmesi(k, w, kayit[0], cumle, ceviri) : null,
        h('button', { type: 'button', class: 'btn ince sozcuk-cumle-ac', onclick: function () { cumleTr.hidden = !cumleTr.hidden; } }, 'Cümlenin Türkçesi'),
        w ? h('button', { type: 'button', class: 'btn ince', onclick: function () { kartModal(w); } }, 'Kelime kartı') : null,
        h('button', { type: 'button', class: 'btn ince', 'aria-label': 'Anlam kutusunu kapat', onclick: function () { panel.hidden = true; } }, 'Kapat'))));
    ekle(panel, cumleTr);
    panel.hidden = false;
  }
  /* Seçince çeviri (30 Ara): okuma metninde bir yer seçilince seçilen cümle(ler)in Türkçesi çıkar. İki üç kelimelik
   * seçim listedeki bir kalıpla (carry out, be responsible for, not only ... but also) eşleşirse kalıbın anlamı da çıkar;
   * eşleşmezse kelimeler tek tek verilir. Site internetsiz çalışır, listede olmayan bir parçayı birebir çeviremez. */
  var BE_HALI = { be: 1, am: 1, is: 1, are: 1, was: 1, were: 1, been: 1, being: 1 };
  var DUZENSIZ = { led: 'lead', brought: 'bring', gave: 'give', given: 'give', broke: 'break', broken: 'break', came: 'come', took: 'take', taken: 'take',
    made: 'make', went: 'go', gone: 'go', drew: 'draw', drawn: 'draw', found: 'find', held: 'hold', kept: 'keep', ran: 'run', saw: 'see', seen: 'see',
    got: 'get', gotten: 'get', fell: 'fall', fallen: 'fall', thought: 'think', stood: 'stand', wore: 'wear', worn: 'wear', shook: 'shake', shaken: 'shake',
    left: 'leave', dealt: 'deal', meant: 'mean', sought: 'seek', built: 'build', spent: 'spend', sent: 'send', grew: 'grow', grown: 'grow', knew: 'know',
    known: 'know', threw: 'throw', thrown: 'throw', did: 'do', done: 'do', does: 'do', had: 'have', has: 'have', paid: 'pay', laid: 'lay', told: 'tell', said: 'say',
    caught: 'catch', taught: 'teach', bought: 'buy', fought: 'fight', rose: 'rise', risen: 'rise', wrote: 'write', written: 'write', chose: 'choose', chosen: 'choose' };
  function kelimeUyar(t, w) {
    if (t === w) return true;
    if (w === 'be') return !!BE_HALI[t];
    if (DUZENSIZ[t] === w) return true;
    var e = w.replace(/e$/, ''), y = w.replace(/y$/, 'i'), son = w.slice(-1);
    return [w + 's', w + 'es', w + 'd', w + 'ed', w + 'ing', e + 'ing', y + 'es', y + 'ed', w + son + 'ed', w + son + 'ing'].indexOf(t) >= 0;
  }
  var kalipListesi = null, kalipKaynak = null;
  function kaliplar() {
    if (kalipKaynak !== WORDS) {
      kalipKaynak = WORDS;
      kalipListesi = WORDS.map(function (x) {
        var yazi = x.w.split(' (')[0].toLowerCase();
        if (!/\s|\.\.\./.test(yazi)) return null;
        var parcalar = yazi.split('...').map(function (p) { return p.trim().split(/\s+/).filter(Boolean); }).filter(function (p) { return p.length; });
        return parcalar.length ? { w: x, parcalar: parcalar } : null;
      }).filter(Boolean);
    }
    return kalipListesi;
  }
  function diziBul(t, dizi, bas) { // t içinde bas'tan sonra dizinin başladığı yer, yoksa -1
    for (var i = bas; i + dizi.length <= t.length; i++) {
      if (dizi.every(function (w, j) { return kelimeUyar(t[i + j], w); })) return i;
    }
    return -1;
  }
  function kalipEslesir(t, k) {
    var denenen = [k.parcalar];
    if (k.parcalar[0][0] === 'be' && k.parcalar[0].length > 1) denenen.push([k.parcalar[0].slice(1)].concat(k.parcalar.slice(1))); // "responsible for" de olur
    return denenen.some(function (pp) {
      var yer = 0;
      return pp.every(function (dizi) { var i = diziBul(t, dizi, yer); if (i < 0) return false; yer = i + dizi.length; return true; });
    });
  }
  function secimKelimeleri(metin) { return (metin.match(/[A-Za-z]+(?:['’][A-Za-z]+)?/g) || []).map(function (x) { return x.toLowerCase().replace('’', "'"); }); }
  function kalipBul(metin) {
    var t = secimKelimeleri(metin);
    if (t.length < 2) return [];
    var bulunan = kaliplar().filter(function (k) { return kalipEslesir(t, k); }).map(function (k) { return k.w; });
    // "in contrast to" bulunduysa "in contrast" ayrıca yazılmasın
    return bulunan.filter(function (a) { return !bulunan.some(function (b) { return b !== a && b.w.length > a.w.length && b.w.toLowerCase().indexOf(a.w.toLowerCase()) >= 0; }); });
  }
  function kesisimMetni(r, el) {
    var k = document.createRange();
    k.selectNodeContents(el);
    if (r.compareBoundaryPoints(Range.START_TO_START, k) > 0) k.setStart(r.startContainer, r.startOffset);
    if (r.compareBoundaryPoints(Range.END_TO_END, k) < 0) k.setEnd(r.endContainer, r.endOffset);
    return k.collapsed ? '' : k.toString();
  }
  /* Seçimin dokunduğu metin cümleleri: [{ el, cumle, secilen }]. Metin dışındaki seçimde boş. */
  function secimCumleleri(r) {
    var ata = r.commonAncestorContainer;
    if (ata.nodeType !== 1) ata = ata.parentNode;
    var kok = ata.closest ? (ata.closest('#okuma, #hikaye, #haber') || (ata.querySelector && ata.querySelector('#okuma, #hikaye, #haber') ? ata : null)) : null;
    if (!kok) return [];
    var liste = [];
    Array.prototype.forEach.call(kok.querySelectorAll('.cumle-en'), function (el) {
      if (!r.intersectsNode(el)) return;
      var metin = kesisimMetni(r, el).replace(/\s+/g, ' ').trim();
      if (/[A-Za-z]/.test(metin)) liste.push({ el: el, cumle: el._cumle, secilen: metin });
    });
    return liste;
  }
  function cokluSecimVar() {
    var s = window.getSelection && window.getSelection();
    return !!(s && !s.isCollapsed && secimKelimeleri(s.toString()).length > 1);
  }
  function secimGoster(r) {
    var cumleler = secimCumleleri(r);
    if (!cumleler.length) return false;
    var en = cumleler[0].el.closest('.okuma-en'), panel = en && en._panel;
    if (!panel) return false;
    var secilen = cumleler.map(function (c) { return c.secilen; }).join(' ');
    var t = secimKelimeleri(secilen);
    if (t.length === 1 && cumleler.length === 1) { sozcukGoster(secilen.match(/[A-Za-z]+(?:['’][A-Za-z]+)?/)[0], panel, cumleler[0].cumle[0], cumleler[0].cumle[1]); return true; }
    var kalip = cumleler.length === 1 ? kalipBul(secilen) : [];
    var kisa = secilen.length > 140 ? secilen.slice(0, 137) + '…' : secilen;
    bosalt(panel);
    var ust = h('div', { class: 'sozcuk-ic' },
      h('div', null, h('b', { lang: 'en' }, kisa), ' ', dinleDugmesi(secilen, 'Seçtiğin yeri seslendir')),
      h('div', { class: 'sozcuk-dugme' }, h('button', { type: 'button', class: 'btn ince', 'aria-label': 'Çeviri kutusunu kapat', onclick: function () { panel.hidden = true; } }, 'Kapat')));
    ekle(panel, ust);
    if (kalip.length) {
      ekle(panel, h('div', { class: 'secim-kalip' }, kalip.slice(0, 4).map(function (w) {
        return h('div', { class: 'secim-satir' }, h('b', { lang: 'en' }, w.w.split(' (')[0]), ' ', h('span', { class: 'sozcuk-anlam' }, w.tr), ' ',
          h('button', { type: 'button', class: 'btn ince', onclick: function () { kartModal(w); } }, 'Kelime kartı'));
      })));
    } else if (cumleler.length === 1 && t.length <= 6) {
      ekle(panel, h('div', { class: 'secim-kelimeler' }, h('p', { class: 'cok-kucuk' }, 'Bu kalıp listede yok. Kelimeler tek tek:'),
        h('p', null, t.map(function (k, i) { var kayit = OKUMA.sozluk[k]; return [i ? ' · ' : null, h('b', { lang: 'en' }, k), ' ' + (kayit ? kayit[0] : '?')]; }))));
    }
    ekle(panel, h('div', { class: 'secim-cumle' }, h('p', { class: 'cok-kucuk' }, cumleler.length === 1 ? 'Cümlenin Türkçesi' : 'Seçtiğin ' + cumleler.length + ' cümlenin Türkçesi'),
      cumleler.map(function (c) { return h('p', { class: 'ceviri' }, c.cumle[1]); })));
    panel.hidden = false;
    return true;
  }
  var secimZamani = null, sonSecim = '';
  function secimiIsle() {
    var s = window.getSelection && window.getSelection();
    if (!s || s.isCollapsed || !s.rangeCount) { sonSecim = ''; return; }
    var r = s.getRangeAt(0), anahtar = s.toString();
    if (anahtar === sonSecim) return;
    if (secimGoster(r)) sonSecim = anahtar;
  }
  // Telefonda seçim tutamaçları sürüklenirken olay sık gelir; seçim durunca bir kez işlenir.
  document.addEventListener('selectionchange', function () { clearTimeout(secimZamani); secimZamani = setTimeout(secimiIsle, 450); });

  /* Cümleler tek paragraf içinde akar. Kelimeye bitişik noktalama satır sonunda ayrılmasın diye birlikte tutulur. */
  function okumaParagrafi(cumleler, panel) {
    var en = h('p', { class: 'okuma-en', lang: 'en' });
    en._panel = panel;
    cumleler.forEach(function (cumle, no) {
      if (no) ekle(en, ' ');
      var ce = h('span', { class: 'cumle-en' });
      ce._cumle = cumle; // seçince çeviri bu cümlenin Türkçesini gösterir
      cumle[0].split(/(\s+)/).forEach(function (obek) {
        var parcalar = obek.split(SOZCUK_AYIR);
        if (parcalar.length < 2) { if (obek) ekle(ce, obek); return; }
        ekle(ce, h('span', { class: 'bitisik' }, parcalar.map(function (parca, i) {
          return i % 2 ? h('span', { class: 'sozcuk', role: 'button', tabindex: '0', onclick: function () { if (!cokluSecimVar()) sozcukGoster(parca, panel, cumle[0], cumle[1]); },
            onkeydown: function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); sozcukGoster(parca, panel, cumle[0], cumle[1]); } } }, parca) : parca || null;
        })));
      });
      ekle(en, ce);
    });
    var tr = h('p', { class: 'cumle-tr', hidden: true }, cumleler.map(function (c) { return c[1]; }).join(' '));
    return h('div', { class: 'okuma-paragraf' }, en, tr);
  }

  /* Üç (ya da iki) seçenekli kısa soru. cevaplar[i] = seçilen metin; şık sırası açılışta bir kez karıştırılır. */
  function kisaSoru(q, i, cevaplar, sonra) {
    var secilen = cevaplar[i];
    if (!q.sira) q.sira = karistir([q.d].concat(q.y));
    var liste = h('ul', { class: 'secenekler' });
    q.sira.forEach(function (metin) {
      var sinif = 'secenek';
      if (secilen !== undefined) sinif += metin === q.d ? ' dogru' : metin === secilen ? ' yanlis' : '';
      ekle(liste, h('li', null, h('button', { type: 'button', class: sinif, disabled: secilen !== undefined,
        onclick: function () { cevaplar[i] = metin; sonra(); } }, metin)));
    });
    return h('div', { class: 'kisa-soru' }, h('p', { class: 'soru-kok' }, h('b', null, (i + 1) + '. '), q.s), liste);
  }
  function sonucSatiri(sorular, cevaplar) {
    var ok = sorular.filter(function (q, i) { return cevaplar[i] === q.d; }).length;
    return h('p', { class: 'sonuc-satir', role: 'status' }, h('b', null, 'Sonuç: ' + ok + '/' + sorular.length + '. '), ok === sorular.length ? 'Hepsi doğru.' : 'Yeşil olanlar doğru cevaplar.');
  }

  function parcaAc(id) { acikParca = id; parcaCevap = {}; OKUMA.parcalar.forEach(function (m) { m.sorular.forEach(function (q) { delete q.sira; }); }); sekmeGit('okuma'); window.scrollTo(0, 0); }
  function okumaCiz() {
    var kok = metinEkrani('okuma');
    if (okumaDurum !== 'hazir') { yukleniyorKutusu(kok); return; }
    var m = OKUMA.parcalar.filter(function (x) { return x.id === acikParca; })[0];
    if (m) { parcaCiz(kok, m); return; }
    var sonraki = siradaki(OKUMA.parcalar);
    var biten = OKUMA.parcalar.filter(function (x) { return state.done[x.id]; }).length;
    ekle(kok, h('div', { class: 'kutu' }, h('h2', null, 'Okuma parçaları'),
      h('p', { class: 'kucuk' }, 'Kolaydan zora ' + OKUMA.parcalar.length + ' parça. Bilmediğin kelimeye dokun, anlamı çıksın. Bir cümleyi ya da carry out gibi bir kalıbı seçersen Türkçesi çıkar. Önce kendin anlamaya çalış.'),
      h('p', { class: 'cok-kucuk' }, biten + '/' + OKUMA.parcalar.length + ' parça bitti. Parça, altındaki soruların hepsini cevaplayınca biter.')));
    [1, 2, 3].forEach(function (s) {
      var liste = OKUMA.parcalar.filter(function (x) { return x.seviye === s; });
      if (!liste.length) return;
      ekle(kok, h('div', { class: 'kutu' }, h('h3', { class: 'ilk' }, SEVIYE_AD[s]), h('ul', { class: 'okuma-liste' }, liste.map(function (x) {
        var boy = x.paragraflar.reduce(function (t, p) { return t + p.length; }, 0);
        return listeDugmesi(x, sonraki, boy + ' cümle', function () { parcaAc(x.id); });
      }))));
    });
  }
  /* Okunacak metin: başlık, çeviri ve dinleme düğmeleri, paragraflar. */
  function metinKutusu(m, ust, panel) {
    var kutu = h('div', { class: 'kutu' }, ust);
    var hepsi = h('button', { type: 'button', class: 'btn ince', id: 'tum-tr', onclick: function () {
      var ac = hepsi.getAttribute('aria-pressed') !== 'true';
      hepsi.setAttribute('aria-pressed', ac ? 'true' : 'false');
      hepsi.textContent = ac ? 'Türkçeyi gizle' : 'Türkçesini göster';
      Array.prototype.forEach.call(kutu.querySelectorAll('.cumle-tr'), function (p) { p.hidden = !ac; });
    }, 'aria-pressed': 'false' }, 'Türkçesini göster');
    ekle(kutu, h('div', { class: 'okuma-arac' }, tamEkranDugmesi(), hepsi,
      'speechSynthesis' in window ? h('button', { type: 'button', class: 'btn ince', onclick: function () { konusSirayla([].concat.apply([], m.paragraflar).map(function (c) { return c[0]; })); } }, '🔊 Dinle') : null,
      'speechSynthesis' in window ? h('button', { type: 'button', class: 'btn ince', onclick: sesiDurdur }, 'Sesi durdur') : null));
    m.paragraflar.forEach(function (p) { ekle(kutu, okumaParagrafi(p, panel)); });
    return kutu;
  }
  /* Metnin altındaki sorular. Hepsi cevaplanınca metin bitmiş sayılır; sonrasi() alttaki düğmeleri verir. */
  function metinSorulari(m, cevaplar, sonrasi) {
    var kutu = h('div', { class: 'kutu', id: 'parca-sorular' }), cumleler = [].concat.apply([], m.paragraflar);
    function hepsiMi() { return m.sorular.every(function (x, j) { return cevaplar[j] !== undefined; }); }
    function ciz() {
      bosalt(kutu);
      ekle(kutu, h('h3', { class: 'ilk' }, 'Anladın mı?'));
      m.sorular.forEach(function (q, i) {
        ekle(kutu, kisaSoru(q, i, cevaplar, function () {
          if (hepsiMi()) bitir(m.id, 'o');
          ciz();
        }));
        if (cevaplar[i] !== undefined) {
          var c = cumleler[q.k - 1];
          ekle(kutu, h('div', { class: 'ornek-kutu' }, h('p', { class: 'cok-kucuk' }, 'Cevabın geçtiği cümle'), h('p', { lang: 'en' }, c[0]), h('p', { class: 'ceviri' }, c[1])));
        }
      });
      if (hepsiMi()) ekle(kutu, [sonucSatiri(m.sorular, cevaplar), sonrasi()]);
    }
    ciz();
    return kutu;
  }
  /* Üç metin ekranı aynı kimlikleri (soru kutusu, çeviri düğmesi) kullanır; yalnız açık olan dolu kalır. */
  function metinEkrani(ad) { ['hikaye', 'haber', 'okuma'].forEach(function (k) { bosalt($('#' + k)); }); return $('#' + ad); }
  /* Tam ekran okuma: üst ve alt menüler gizlenir. Tarayıcı izin verirse gerçek tam ekran da açılır (iPhone vermez). */
  function tamEkran(ac) {
    if (document.body.classList.contains('tam-ekran') === ac) return;
    document.body.classList.toggle('tam-ekran', ac);
    Array.prototype.forEach.call(document.querySelectorAll('.tam-ekran-dugme'), function (b) { b.textContent = ac ? '✕ Tam ekrandan çık' : '⛶ Tam ekran'; });
    try {
      var k = document.documentElement;
      if (ac && k.requestFullscreen) { var p = k.requestFullscreen(); if (p && p.catch) p.catch(function () {}); }
      else if (!ac && document.fullscreenElement) document.exitFullscreen();
    } catch (e) { /* desteklenmiyorsa yalnız menüler gizlenir */ }
  }
  function tamEkranDugmesi() {
    var acik = document.body.classList.contains('tam-ekran');
    return h('button', { type: 'button', class: 'btn ince tam-ekran-dugme', onclick: function () { tamEkran(!document.body.classList.contains('tam-ekran')); } }, acik ? '✕ Tam ekrandan çık' : '⛶ Tam ekran');
  }

  // ---------- Kelime bavulu ----------
  var BAVUL_ARA = [1, 2, 4, 8, 16, 32, 64]; // doğru bildikçe bir sonraki soruşa kadar gün
  function bavulAnahtari(k, w) { return w ? w.w.toLowerCase() : k; }
  function bavulVakti() { var g = bugun(); return Object.keys(state.bavul).filter(function (k) { return state.bavul[k].s <= g; }); }
  function bavulDugmesi(k, w, anlam, cumle, ceviri) {
    var ad = bavulAnahtari(k, w);
    var b = h('button', { type: 'button', class: 'btn ince bavula-at' });
    function yazi() { b.textContent = state.bavul[ad] ? '✓ Bavulda' : '🧳 Bavula at'; b.disabled = !!state.bavul[ad]; }
    b.addEventListener('click', function () {
      var g = bugun();
      state.bavul[ad] = { tr: w ? w.tr : anlam, c: cumle, ctr: ceviri, d: g, s: g + 1, k: 0 };
      kaydet(); yazi();
    });
    yazi();
    return b;
  }
  var bavulTest = null; // { sira: [anahtar], i, dogru, secilen, siklar, toplam }
  function bavulBaslat() {
    var liste = bavulVakti();
    if (!liste.length) liste = Object.keys(state.bavul);
    if (!liste.length) return;
    liste = karistir(liste).slice(0, 20);
    bavulTest = { sira: liste, i: 0, dogru: 0, secilen: null, siklar: null, toplam: liste.length, yanlislar: {} };
    sekmeGit('bavul'); window.scrollTo(0, 0);
  }
  function bavulSiklari(k) {
    var dogru = state.bavul[k].tr;
    var havuz = Object.keys(state.bavul).map(function (x) { return state.bavul[x].tr; }).concat(karistir(WORDS).slice(0, 40).map(function (w) { return w.tr; }));
    var diger = [];
    karistir(havuz).forEach(function (t) { if (diger.length < 3 && t !== dogru && diger.indexOf(t) < 0) diger.push(t); });
    return karistir([dogru].concat(diger));
  }
  function bavulCiz() {
    var kok = bosalt($('#bavul')), tumu = Object.keys(state.bavul);
    if (bavulTest) {
      var t = bavulTest;
      while (t.i < t.sira.length && !state.bavul[t.sira[t.i]]) t.i++;
      if (t.i >= t.sira.length) {
        ekle(kok, h('div', { class: 'kutu' }, h('h2', null, 'Bitti'), h('p', { class: 'sonuc-satir' }, t.dogru + '/' + t.toplam + ' kelimeyi ilk seferde bildin.'),
          h('button', { type: 'button', class: 'btn ana', id: 'bavul-don', onclick: function () { bavulTest = null; bavulCiz(); } }, 'Bavula dön')));
        return;
      }
      var k = t.sira[t.i], x = state.bavul[k];
      if (!t.siklar) t.siklar = bavulSiklari(k);
      ekle(kok, h('div', { class: 'kutu', id: 'bavul-soru' }, h('p', { class: 'cok-kucuk' }, 'Kalan: ' + (t.sira.length - t.i)), h('h2', { lang: 'en' }, k, ' ', dinleDugmesi(k, k + ' kelimesini seslendir')),
        h('p', { class: 'ikincil', lang: 'en' }, x.c),
        h('ul', { class: 'secenekler' }, t.siklar.map(function (s) {
          var sinif = 'secenek';
          if (t.secilen !== null) sinif += s === x.tr ? ' dogru' : s === t.secilen ? ' yanlis' : '';
          return h('li', null, h('button', { type: 'button', class: sinif, disabled: t.secilen !== null, onclick: function () {
            var g = bugun(), dogru = s === x.tr;
            t.secilen = s;
            if (dogru) { if (!t.yanlislar[k]) { t.dogru++; x.k = Math.min(6, x.k + 1); } x.s = g + BAVUL_ARA[t.yanlislar[k] ? 0 : x.k]; }
            else { x.k = 0; x.s = g; t.yanlislar[k] = 1; t.sira.push(k); }
            gunluk(g).b = 1; kaydet(); bavulCiz();
          } }, s));
        })),
        t.secilen !== null ? [h('p', { class: 'ceviri' }, x.ctr), h('button', { type: 'button', class: 'btn ana', id: 'bavul-ileri', onclick: function () { t.i++; t.secilen = null; t.siklar = null; bavulCiz(); } }, 'Devam')] : null,
        h('button', { type: 'button', class: 'btn ince', onclick: function () { bavulTest = null; bavulCiz(); } }, 'Bırak')));
      return;
    }
    var vakti = bavulVakti().length;
    ekle(kok, h('div', { class: 'kutu' }, h('h2', null, '🧳 Kelime bavulum'),
      h('p', { class: 'kucuk' }, 'Okurken bir kelimeye dokun ve “Bavula at” de. Buradan istediğin zaman çalış: bildiklerini seyrek, bilemediklerini sık sorarım.'),
      tumu.length ? h('button', { type: 'button', class: 'btn ana', id: 'bavul-basla', onclick: bavulBaslat }, vakti ? 'Bana sor (' + vakti + ' kelimenin vakti geldi)' : 'Bana sor (' + Math.min(20, tumu.length) + ' kelime)') : h('p', { class: 'ikincil' }, 'Bavulun şimdilik boş.')));
    if (tumu.length) ekle(kok, h('div', { class: 'kutu' }, h('h3', { class: 'ilk' }, tumu.length + ' kelime'),
      h('ul', { class: 'bavul-liste' }, tumu.sort(function (p, q) { return state.bavul[q].d - state.bavul[p].d || (p < q ? -1 : 1); }).map(function (k) {
        var x = state.bavul[k];
        return h('li', null, h('div', null, h('b', { lang: 'en' }, k), ' — ' + x.tr, h('small', { lang: 'en' }, x.c)),
          h('button', { type: 'button', class: 'btn ince', 'aria-label': k + ' kelimesini bavuldan çıkar', onclick: function () { delete state.bavul[k]; kaydet(); bavulCiz(); } }, 'Çıkar'));
      }))));
  }

  function geriDugmesi(id, ad, don) {
    return h('button', { type: 'button', class: 'btn ince geri', id: id, onclick: function () { sesiDurdur(); don(); window.scrollTo(0, 0); } }, '← ' + ad);
  }
  function sozcukPaneli() { return h('div', { class: 'sozcuk-panel', hidden: true, role: 'status' }); }
  function sirala(sorulu) { sorulu.forEach(function (m) { m.sorular.forEach(function (q) { delete q.sira; }); }); }
  /* Metinde geçen, 673'lük listedeki kelimeler. */
  function sinavKelimeleri(m) {
    var gorulen = {}, liste = [];
    [].concat.apply([], m.paragraflar).forEach(function (c) {
      c[0].split(SOZCUK_AYIR).forEach(function (parca, i) {
        if (!(i % 2)) return;
        var kayit = OKUMA.sozluk[parca.toLowerCase().replace('’', "'")], w = kayit && kayit[1] ? BY_ID[kayit[1]] : null;
        if (w && !gorulen[w.id]) { gorulen[w.id] = 1; liste.push(w); }
      });
    });
    if (!liste.length) return null;
    return h('div', { class: 'kutu', id: 'metin-kelimeleri' }, h('h3', { class: 'ilk' }, 'Bu metindeki sınav kelimeleri (' + liste.length + ')'),
      h('div', { class: 'kelime-cipleri' }, liste.map(function (w) {
        return h('button', { type: 'button', class: 'kelime-cip', onclick: function () { kartModal(w); } }, h('b', { lang: 'en' }, w.w), ' ' + w.tr.split(',')[0]);
      })));
  }

  function parcaCiz(kok, m) {
    var panel = sozcukPaneli();
    ekle(kok, [geriDugmesi('okuma-geri', 'Parça listesi', function () { acikParca = null; okumaCiz(); }),
      metinKutusu(m, [h('h2', null, m.baslik), h('p', { class: 'cok-kucuk' }, SEVIYE_AD[m.seviye])], panel),
      metinSorulari(m, parcaCevap, function () {
        var s = siradaki(OKUMA.parcalar);
        return s ? h('button', { type: 'button', class: 'btn ana', id: 'parca-sonraki', onclick: function () { parcaAc(s.id); } }, 'Sıradaki parça: ' + s.baslik) : h('p', null, 'Bütün parçaları bitirdin.');
      }), panel]);
  }

  // ---------- Hikâyeler ----------
  var CEFR_AD = { A1: 'A1 · Başlangıç', A2: 'A2 · Temel', B1: 'B1 · Orta', B2: 'B2 · Orta üstü' };
  function bolumler() { return [].concat.apply([], OKUMA.hikayeler.map(function (x) { return x.bolumler; })); }
  function hikayeBul(bolumId) { return OKUMA.hikayeler.filter(function (x) { return x.bolumler.some(function (b) { return b.id === bolumId; }); })[0] || null; }
  function bolumAc(id) { acikBolum = id; hikayeCevap = { ara: {}, son: {}, hikaye: {} }; sirala(bolumler()); sirala(OKUMA.hikayeler.map(function (x) { return { sorular: x.son || [] }; })); sekmeGit('hikaye'); window.scrollTo(0, 0); }
  function okumaSuresi(metinler) {
    var sayi = metinler.reduce(function (t, m) { return t + [].concat.apply([], m.paragraflar).reduce(function (u, c) { return u + c[0].split(/\s+/).length; }, 0); }, 0);
    return Math.max(1, Math.round(sayi / 60)); // öğrenen okur için dakikada yaklaşık 60 kelime
  }
  function hikayeCiz() {
    var kok = metinEkrani('hikaye');
    if (okumaDurum !== 'hazir') { yukleniyorKutusu(kok); return; }
    var hk = acikBolum ? hikayeBul(acikBolum) : null;
    if (hk) { bolumCiz(kok, hk); return; }
    var sonraki = siradaki(bolumler());
    ekle(kok, h('div', { class: 'kutu' }, h('h2', null, 'Hikâyeler'),
      h('p', { class: 'kucuk' }, 'Korku ve gerilim ağırlıklı, kolaydan zora bölümlü hikâyeler. Bilmediğin kelimeye dokun, bir cümleyi seçersen Türkçesi çıkar. Her bölümün ortasında ve sonunda üçer İngilizce soru var; cevaplamadan devam edilmez.')));
    Object.keys(CEFR_AD).forEach(function (sv) {
      var liste = OKUMA.hikayeler.filter(function (x) { return x.seviye === sv; });
      if (!liste.length) return;
      ekle(kok, h('h3', { class: 'seviye-baslik' }, CEFR_AD[sv]));
      liste.forEach(function (x) {
        var biten = x.bolumler.filter(function (b) { return state.done[b.id]; }).length;
        var siradakiB = siradaki(x.bolumler) || x.bolumler[0];
        ekle(kok, h('button', { type: 'button', class: 'hikaye-kart' + (sonraki && hikayeBul(sonraki.id) === x ? ' sirada' : ''), 'data-id': x.id, onclick: function () { bolumAc(siradakiB.id); } },
          x.resim ? h('img', { class: 'kapak', src: x.resim, alt: '' }) : h('span', { class: 'kapak', 'aria-hidden': 'true' }, x.simge),
          h('span', { class: 'bilgi' }, h('b', { lang: 'en' }, x.ad), h('small', null, x.baslik + ' · ' + x.tur), h('span', { class: 'merak' }, x.merak),
            h('small', null, x.bolumler.length + ' bölüm · yaklaşık ' + okumaSuresi(x.bolumler) + ' dk' + (biten === x.bolumler.length ? ' · bitti ✓' : biten ? ' · ' + biten + '/' + x.bolumler.length + ' okundu' : '')))));
      });
    });
  }
  /* Resim varsa gösterilir; yoksa hikâyenin simgesiyle kapak. */
  function hikayeResmi(hk, b) {
    var yol = (b && b.resim) || hk.resim;
    return yol ? h('img', { class: 'hikaye-resim', src: yol, alt: '' }) : h('div', { class: 'hikaye-resim yok', 'aria-hidden': 'true' }, hk.simge);
  }
  /* Paragrafları n'inci cümleden sonra ikiye böler. */
  function bol(paragraflar, n) {
    var ilk = [], son = [], sayi = 0;
    paragraflar.forEach(function (p) {
      var a = p.slice(0, Math.max(0, n - sayi)), b = p.slice(a.length);
      sayi += p.length;
      if (a.length) ilk.push(a);
      if (b.length) son.push(b);
    });
    return [ilk, son];
  }
  /* Zorunlu soru grubu: hepsi cevaplanınca bitince() bir kez çağrılır. */
  function soruGrubu(id, baslik, sorular, cevaplar, cumleler, bitince) {
    var kutu = h('div', { class: 'soru-grubu', id: id }), bitti = false;
    function ciz() {
      bosalt(kutu);
      ekle(kutu, h('h3', { class: 'ilk' }, baslik));
      sorular.forEach(function (q, i) {
        ekle(kutu, kisaSoru(q, i, cevaplar, ciz));
        var c = q.k && cumleler[q.k - 1];
        if (cevaplar[i] !== undefined && c) ekle(kutu, h('div', { class: 'ornek-kutu' }, h('p', { class: 'cok-kucuk' }, 'Cevabın geçtiği cümle'), h('p', { lang: 'en' }, c[0]), h('p', { class: 'ceviri' }, c[1])));
      });
      if (sorular.every(function (x, j) { return cevaplar[j] !== undefined; })) {
        ekle(kutu, sonucSatiri(sorular, cevaplar));
        if (!bitti) { bitti = true; bitince(); }
      }
    }
    ciz();
    return kutu;
  }
  function bolumAcikMi(hk, i) { return i === 0 || !!state.done[hk.bolumler[i].id] || !!state.done[hk.bolumler[i - 1].id]; }
  function bolumCiz(kok, hk) {
    var no = 0;
    hk.bolumler.forEach(function (b, i) { if (b.id === acikBolum) no = i; });
    var m = hk.bolumler[no], panel = sozcukPaneli(), sonBolum = no === hk.bolumler.length - 1;
    var cumleler = [].concat.apply([], m.paragraflar), yari = bol(m.paragraflar, m.ara);
    var secici = h('div', { class: 'bolum-secici', role: 'group', 'aria-label': 'Bölümler' }, hk.bolumler.map(function (b, i) {
      return h('button', { type: 'button', class: b.id === m.id ? 'aktif' : '', disabled: !bolumAcikMi(hk, i), 'aria-label': (i + 1) + '. bölüm', 'aria-current': b.id === m.id ? 'true' : null, onclick: function () { sesiDurdur(); bolumAc(b.id); } }, (i + 1) + (state.done[b.id] ? ' ✓' : ''));
    }));
    var dinlenen = [{ paragraflar: yari[0] }];
    var kutu = metinKutusu(dinlenen[0], [hikayeResmi(hk, m), h('p', { class: 'cok-kucuk' }, hk.simge + ' ' + hk.ad + ' · ' + hk.seviye), h('h2', { lang: 'en' }, m.ad), h('p', { class: 'ikincil' }, m.baslik + ' · ' + (no + 1) + '. bölüm / ' + hk.bolumler.length), secici], panel);
    kutu.classList.add('hikaye-metni');
    var devam = h('div', { class: 'devam' }), sonrasi = h('div', null);
    function ileriDugmesi() {
      var s = hk.bolumler[no + 1];
      if (s) return h('button', { type: 'button', class: 'btn ana', id: 'bolum-sonraki', onclick: function () { bolumAc(s.id); } }, 'Devam et: ' + (no + 2) + '. bölüm');
      var yeni = siradaki(bolumler());
      return yeni ? h('button', { type: 'button', class: 'btn ana', id: 'bolum-sonraki', onclick: function () { bolumAc(yeni.id); } }, 'Sıradaki hikâye: ' + hikayeBul(yeni.id).ad) : h('p', null, 'Bütün hikâyeleri bitirdin.');
    }
    function bolumBitti() {
      if (bittiMi) return;
      bittiMi = true;
      bitir(m.id, 'o');
      ekle(sonrasi, [h('div', { class: 'ileri' }, ileriDugmesi()), sinavKelimeleri(m)]);
      var d = secici.children[no + 1];
      if (d) d.disabled = false;
    }
    function ikinciYari() {
      if (acildi) return;
      acildi = true;
      kilit.hidden = true;
      var acik = kutu.querySelector('#tum-tr').getAttribute('aria-pressed') === 'true';
      dinlenen[0].paragraflar = m.paragraflar;
      yari[1].forEach(function (p) {
        var el = okumaParagrafi(p, panel);
        el.querySelector('.cumle-tr').hidden = !acik;
        ekle(devam, el);
      });
      ekle(devam, soruGrubu('son-sorular', 'Bölüm sonu: 3 soru', m.sorular.slice(3), hikayeCevap.son, cumleler, function () {
        if (!sonBolum) { bolumBitti(); return; }
        ekle(devam, soruGrubu('hikaye-sorulari', 'Hikâyenin sonu: 3 soru', hk.son, hikayeCevap.hikaye, [], bolumBitti));
      }));
    }
    var acildi = false, bittiMi = false;
    var kilit = h('p', { class: 'kilit', id: 'ara-kilit' }, '🔒 Devamını okumak için üç soruyu cevapla.');
    ekle(kutu, soruGrubu('ara-sorular', 'Ara: buraya kadar 3 soru', m.sorular.slice(0, 3), hikayeCevap.ara, cumleler, ikinciYari));
    ekle(kutu, [kilit, devam, sonrasi]);
    if (state.done[m.id]) { ikinciYari(); bolumBitti(); } // daha önce okunan bölümde kilit yok
    ekle(kok, [geriDugmesi('hikaye-geri', 'Hikâyeler', function () { acikBolum = null; tamEkran(false); hikayeCiz(); }), kutu, panel]);
  }

  // ---------- Haberler ----------
  /* Her gün güncellenen sade İngilizce siteler: uygulama kendi haber çekemez, bunlar hep günceldir. */
  var HABER_SITELERI = [
    ['News in Levels', 'https://www.newsinlevels.com/', 'En kolayı. Her haberin 3 seviyesi ve sesi var.'],
    ['Breaking News English', 'https://breakingnewsenglish.com/', 'Seviyeli haberler, alıştırma ve dinleme.'],
    ['BBC Learning English', 'https://www.bbc.co.uk/learningenglish', 'Orta ve üstü için haber anlatımları.'],
    ['Science News Explores', 'https://www.snexplores.org/', 'Sade dille bilim haberleri.']];
  function disBaglanti(ad, adres) { return h('a', { href: adres, target: '_blank', rel: 'noopener noreferrer' }, ad + ' ↗'); }
  function isoGun(t) { return gunNo.apply(null, t.split('-').map(Number)); }
  function haberAc(id) { acikHaber = id; haberCevap = {}; sirala(OKUMA.haberler); sekmeGit('haber'); window.scrollTo(0, 0); }
  function haberCiz() {
    var kok = metinEkrani('haber');
    if (okumaDurum !== 'hazir') { yukleniyorKutusu(kok); return; }
    var m = OKUMA.haberler.filter(function (x) { return x.id === acikHaber; })[0];
    if (m) {
      var panel = sozcukPaneli();
      var sira = OKUMA.haberler.indexOf(m), s = OKUMA.haberler[sira + 1];
      ekle(kok, [geriDugmesi('haber-geri', 'Haber listesi', function () { acikHaber = null; haberCiz(); }),
        metinKutusu(m, [h('p', { class: 'cok-kucuk' }, tarihYaz(isoGun(m.tarih), true) + ' · ' + m.konu + ' · ' + m.seviye), h('h2', { lang: 'en' }, m.ad), h('p', { class: 'ikincil' }, m.baslik),
          h('p', { class: 'cok-kucuk kaynaklar' }, 'Kaynak: ', m.kaynaklar.map(function (k, i) { return [i ? ', ' : null, disBaglanti(k[0], k[1])]; }))], panel),
        metinSorulari(m, haberCevap, function () {
          return s ? h('button', { type: 'button', class: 'btn ana', id: 'haber-sonraki', onclick: function () { haberAc(s.id); } }, 'Sıradaki haber') : null;
        }),
        sinavKelimeleri(m), panel]);
      return;
    }
    ekle(kok, h('div', { class: 'kutu' }, h('h2', null, 'Haberler'),
      h('p', { class: 'kucuk' }, 'Gerçek bilim ve yapay zekâ haberleri, sade İngilizceyle. Her haberin tarihi ve kaynağı yazılı; haber sonradan değişmiş olabilir.'),
      h('ul', { class: 'okuma-liste' }, OKUMA.haberler.map(function (x) {
        return listeDugmesi(x, null, tarihYaz(isoGun(x.tarih), true) + ' · ' + x.konu + ' · ' + x.seviye, function () { haberAc(x.id); });
      }))));
    ekle(kok, h('div', { class: 'kutu', id: 'haber-siteleri' }, h('h3', { class: 'ilk' }, 'Her gün yeni haber'),
      h('p', { class: 'kucuk' }, 'Bu siteler sürekli güncellenir. İnternet ister, yeni sekmede açılır.'),
      h('ul', { class: 'site-liste' }, HABER_SITELERI.map(function (x) { return h('li', null, disBaglanti(x[0], x[1]), h('small', null, x[2])); }))));
  }

  function dersAc(id) { acikDers = id; dersCevap = {}; DERSLER.forEach(function (d) { d.sorular.forEach(function (q) { delete q.sira; }); }); sekmeGit('dersler'); window.scrollTo(0, 0); }
  function derslerCiz() {
    var kok = bosalt($('#dersler'));
    if (okumaDurum !== 'hazir') { yukleniyorKutusu(kok); return; }
    var d = DERSLER.filter(function (x) { return x.id === acikDers; })[0];
    if (d) { dersCiz(kok, d); return; }
    var sonraki = siradaki(DERSLER);
    ekle(kok, h('div', { class: 'kutu' }, h('h2', null, 'Temel dersler'),
      h('p', { class: 'kucuk' }, 'İngilizceyi hiç bilmeyen biri için, sırayla. Her ders birkaç dakika sürer ve birkaç kısa soruyla biter; yanlış yaparsan soruları yeniden çözebilirsin. ' + DERSLER.filter(function (x) { return state.done[x.id]; }).length + '/' + DERSLER.length + ' ders bitti.'),
      h('ul', { class: 'okuma-liste' }, DERSLER.map(function (x, i) { return listeDugmesi(x, sonraki, (i + 1) + '. ders · ' + x.ozet, function () { dersAc(x.id); }); }))));
  }
  function dersCiz(kok, d) {
    var kutu = h('div', { class: 'kutu ders' }, h('h2', null, d.baslik), h('p', { class: 'ikincil' }, d.ozet));
    /* Alıştırma düğmesi kısa sınamanın ardından gelir: önce 3-4 kolay soru, sonra sınav biçiminde 5 şıklı soru (kolaydan zora). */
    var pratik = [];
    d.bloklar.forEach(function (b) {
      if (b[0] === 'b') ekle(kutu, h('h3', null, b[1]));
      else if (b[0] === 'o') ekle(kutu, h('div', { class: 'ornek-kutu' }, h('p', { lang: 'en' }, b[1], ' ', dinleDugmesi(b[1])), h('p', { class: 'ceviri' }, b[2])));
      else if (b[0] === 'u') ekle(kutu, h('p', { class: 'ders-not' }, b[1]));
      else if (b[0] === 'a') { if ((BOLUM_AD[b[1]] || b[1] === 'baglac' || BAGLAC_GRUP[b[1]]) && tamsayi(b[2], 3, 10)) pratik.push(b); }
      else if (b[0] === 'r') { if (/^[a-z0-9_-]+(\/[a-z0-9_-]+)*\.svg$/.test(b[1])) ekle(kutu, h('div', { class: 'resim' }, h('img', { src: 'resimler/' + b[1], alt: b[2], width: 360, height: 180 }))); }
      else ekle(kutu, h('p', null, b[1]));
    });
    ekle(kok, [h('button', { type: 'button', class: 'btn ince geri', id: 'ders-geri', onclick: function () { acikDers = null; derslerCiz(); window.scrollTo(0, 0); } }, '← Ders listesi'), kutu]);
    var sorular = h('div', { class: 'kutu', id: 'ders-sorular' });
    function soruCiz() {
      bosalt(sorular);
      ekle(sorular, h('h3', { class: 'ilk' }, 'Kısa sınama'));
      var hepsiMi = function () { return d.sorular.every(function (x, j) { return dersCevap[j] !== undefined; }); };
      d.sorular.forEach(function (q, i) {
        ekle(sorular, kisaSoru(q, i, dersCevap, function () { if (hepsiMi()) bitir(d.id, 'd'); soruCiz(); }));
        if (dersCevap[i] !== undefined) ekle(sorular, h('p', { class: 'aciklama kucuk' }, q.a));
      });
      var hepsiDogru = d.sorular.every(function (x, j) { return dersCevap[j] === x.d; });
      if (hepsiMi()) {
        ekle(sorular, sonucSatiri(d.sorular, dersCevap));
        /* Yanlış varsa aynı soruları karışık sırayla yeniden sor: açıklamayı okuduktan hemen sonra geri getirme. */
        if (!hepsiDogru) ekle(sorular, [h('p', { class: 'kucuk' }, 'Açıklamaları oku, sonra soruları bir kez daha çöz.'),
          h('button', { type: 'button', class: 'btn', id: 'ders-yeniden', onclick: function () { dersCevap = {}; d.sorular.forEach(function (x) { delete x.sira; }); soruCiz(); } }, 'Soruları yeniden çöz')]);
      }
      if (pratik.length) {
        ekle(sorular, h('h3', null, 'Sınavdaki gibi dene'));
        if (!hepsiMi()) ekle(sorular, h('p', { class: 'kucuk ikincil' }, 'Önce yukarıdaki kısa soruları çöz, sonra 5 şıklı sorulara geç.'));
        pratik.forEach(function (b) { ekle(sorular, h('div', { class: 'adim-btn' }, h('button', { type: 'button', class: (hepsiMi() ? 'btn ana' : 'btn') + ' ders-alistirma', 'data-bolum': b[1], onclick: function () { bolumAlistirmaBaslat(b[1], b[2], false); } }, b[3]))); });
      }
      if (hepsiMi()) {
        var s = siradaki(DERSLER);
        ekle(sorular, [s ? h('button', { type: 'button', class: pratik.length ? 'btn' : 'btn ana', id: 'ders-sonraki', onclick: function () { dersAc(s.id); } }, 'Sıradaki ders: ' + s.baslik) : h('p', null, 'Bütün dersleri bitirdin.'),
          h('button', { type: 'button', class: 'btn ince', id: 'ders-bugune', onclick: function () { acikDers = null; sekmeGit('bugun'); } }, 'Bugünün adımlarına dön')]);
      }
    }
    soruCiz();
    ekle(kok, sorular);
  }

  // ---------- Sekmeler ----------
  var SEKMELER = { bugun: bugunCiz, plan: planCiz, kartlar: kartlarCiz, resimle: resimleCiz, kokler: koklerCiz, testler: testlerCiz, deneme: denemeCiz, ilerleme: ilerlemeCiz, bavul: bavulCiz, hikaye: hikayeCiz, haber: haberCiz, okuma: okumaCiz, dersler: derslerCiz };
  var UST_SEKME = { bavul: 'kartlar', kokler: 'kartlar', resimle: 'kartlar', deneme: 'testler', dersler: 'hikaye', okuma: 'hikaye', haber: 'hikaye' }; // alt görünümün alt çubuktaki karşılığı
  var aktif = 'bugun';
  function sekmeAc(ad, odakla) {
    if (!SEKMELER[ad]) ad = 'bugun';
    if (['hikaye', 'haber', 'okuma'].indexOf(ad) < 0) tamEkran(false);
    if (ad !== aktif) sesiDurdur();
    aktif = ad;
    Object.keys(SEKMELER).forEach(function (k) { $('#' + k).hidden = k !== ad; });
    var ust = UST_SEKME[ad] || ad;
    Array.prototype.forEach.call(document.querySelectorAll('.alt-sekme'), function (d) { d.hidden = d.getAttribute('data-ust') !== ust; });
    Array.prototype.forEach.call(document.querySelectorAll('.alt-sekme button'), function (b) {
      var acik = b.getAttribute('data-sekme') === ad;
      b.classList.toggle('aktif', acik); b.setAttribute('aria-pressed', acik ? 'true' : 'false');
    });
    Array.prototype.forEach.call(document.querySelectorAll('nav.sekmeler button'), function (b) {
      var acik = b.getAttribute('data-sekme') === ust;
      b.classList.toggle('aktif', acik);
      if (acik) b.setAttribute('aria-current', 'page'); else b.removeAttribute('aria-current');
    });
    SEKMELER[ad]();
    if (odakla) $('#ana').focus();
  }
  function hepsiniCiz() { sekmeAc(aktif); }
  function sekmeGit(ad) { if (hashSekme() !== ad) history.replaceState(null, '', '#' + ad); sekmeAc(ad, true); }
  function hashSekme() { return (location.hash || '').replace(/^#/, ''); }

  function klavye(e) {
    if (!$('#modal').hidden) { if (e.key === 'Escape') modalKapat(); return; }
    var hedef = e.target, tag = hedef && hedef.tagName;
    if (tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT' || (hedef && hedef.isContentEditable)) return;
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    if (aktif === 'bugun' && oturum) {
      if (e.key === ' ' || e.key === 'Enter') {
        var b = $('#goster') || $('#tamam');
        if (b && (e.key === ' ' || hedef === document.body)) { e.preventDefault(); b.click(); }
      } else if (/^[1-4]$/.test(e.key) && oturum.cevrildi) { e.preventDefault(); notVer(parseInt(e.key, 10)); }
      else if (e.key === 'u' || e.key === 'U') { if (oturum.geriAl) geriAl(); }
    } else if (aktif === 'deneme' && sinav && !sinav.onay) {
      var j = 'abcde'.indexOf(String(e.key).toLowerCase());
      if (j >= 0 && e.key.length === 1) { e.preventDefault(); sinavSec(j); }
      else if (e.key === 'ArrowRight') { e.preventDefault(); sinavGit(sinav.i + 1); }
      else if (e.key === 'ArrowLeft') { e.preventDefault(); sinavGit(sinav.i - 1); }
    } else if (aktif === 'deneme' && alistirma && alistirma.cevap === null) {
      var m = 'abcde'.indexOf(String(e.key).toLowerCase());
      if (m >= 0 && e.key.length === 1) { e.preventDefault(); alistirmaCevapla(m); }
    } else if (aktif === 'testler' && test) {
      var i = 'abcde'.indexOf(String(e.key).toLowerCase());
      if (i >= 0 && test.cevap === null) { e.preventDefault(); cevapla(i); }
    }
  }

  // ---------- Açılış ----------
  function veriYukle() {
    function al(yol) { return fetch(yol, { cache: 'no-cache' }).then(function (r) { if (!r.ok) throw new Error(yol + ' ' + r.status); return r.json(); }); }
    return Promise.all([al('data/kelimeler.json'), al('data/kokler.json')]);
  }
  function baslat(kelimeler, kokler) {
    veriKur(kelimeler, kokler);
    if (!WORDS.length) { uyariGoster('Kelime verisi okunamadı.', true); return; }
    if (yuklemeRaporu.bozuk) uyariGoster('Kayıtlı ilerleme bozuk olduğu için okunamadı. Ham kopyası tarayıcıda ayrı bir anahtarda saklandı; varsa yedek kodunla geri yükleyebilirsin.', true);
    else if (yuklemeRaporu.atlanan) uyariGoster('Kayıttaki ' + yuklemeRaporu.atlanan + ' bozuk parça atlandı; geri kalan ilerleme yüklendi.');
    sekmeAc(hashSekme());
    var ov = window.YFK_VERI ? Promise.resolve([window.YFK_VERI.okuma, window.YFK_VERI.dersler]) : okumaYukle();
    ov.then(function (v) { okumaKur(v[0], v[1]); }, function () { okumaKur(null, null); }).then(function () {
      if (['hikaye', 'haber', 'okuma', 'dersler', 'plan'].indexOf(aktif) >= 0 || (aktif === 'bugun' && !oturum)) hepsiniCiz();
    });
    var dv = window.YFK_VERI ? Promise.resolve(window.YFK_VERI.denemeler || []) : denemeYukle();
    dv.then(function (setler) { denemeKur(setler); }, function () { denemeKur([]); }).then(function () {
      if (aktif === 'deneme' || aktif === 'ilerleme' || (aktif === 'bugun' && !oturum)) hepsiniCiz();
    });
  }
  function kur() {
    state = kayitOku();
    temaUygula();
    try { var mq = window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)'); if (mq && mq.addEventListener) mq.addEventListener('change', temaUygula); } catch (e) { /* geç */ }
    kaliciDepoIste();
    sinavOku();
    fsrsKur();
    $('#btn-sure').addEventListener('click', sureDugmesi);
    $('#btn-kilavuz').addEventListener('click', kilavuz);
    $('#btn-yedek').addEventListener('click', yedekModal);
    $('#modal-kapat').addEventListener('click', modalKapat);
    $('#modal').addEventListener('click', function (e) { if (e.target === $('#modal')) modalKapat(); });
    Array.prototype.forEach.call(document.querySelectorAll('nav.sekmeler button, .alt-sekme button'), function (b) {
      b.addEventListener('click', function () { sekmeGit(b.getAttribute('data-sekme')); });
    });
    window.addEventListener('hashchange', function () { sekmeAc(hashSekme()); });
    document.addEventListener('keydown', klavye);
    window.addEventListener('storage', function (e) { // başka sekmede değişirse
      if (e.key === ANAHTAR && !oturum && !test && !alistirma && !sinav) { state = kayitOku(); temaUygula(); fsrsKur(); hepsiniCiz(); }
    });
    sureGoster();
    var hazir = window.YFK_VERI ? Promise.resolve([window.YFK_VERI.kelimeler, window.YFK_VERI.kokler]) : veriYukle();
    hazir.then(function (v) { baslat(v[0], v[1]); }, function () {
      bosalt($('#bugun'));
      uyariGoster('Kelime listesi yüklenemedi. İnternet bağlantını kontrol edip sayfayı yenile.', true);
    });
    if ('serviceWorker' in navigator && (location.protocol === 'https:' || location.hostname === 'localhost' || location.hostname === '127.0.0.1')) {
      navigator.serviceWorker.register('sw.js').catch(function () { /* çevrimdışı çalışma olmadan devam */ });
    }
  }

  // Testler için iç işlevler (arayüz bunlara bağlı değildir)
  window.YFK = {
    durum: function () { return state; }, kelimeler: function () { return WORDS; }, kokler: function () { return ROOTS; },
    TESTLER: TESTLER, soruUret: soruUret, kokSorulari: kokSorulari, yeniGrupSec: yeniGrupSec, vadesiGelenler: vadesiGelenler,
    notla: notla, yedekKodu: yedekKodu, yedekCoz: yedekCoz, birlestir: birlestir, okuma: function () { return OKUMA; }, bolumler: bolumler, bavulVakti: bavulVakti, dersler: function () { return DERSLER; }, dersAc: dersAc, durumTemizle: durumTemizle, yakin: yakin, cakisir: cakisir, sonYedek: sonYedek, yedekHatirlatma: yedekHatirlatma, cumleCeldiricileri: cumleCeldiricileri, ekOf: ekOf, tanitimGerekli: tanitimGerekli, yapiTuru: yapiTuru, anaIslev: anaIslev,
    bugun: bugun, gunNo: gunNo, sekmeAc: sekmeAc, gunPlani: gunPlani, gunDurumu: gunDurumu, denemeler: function () { return DENEMELER; },
    sinav: function () { return sinav; }, alistirma: function () { return alistirma; }, setTemizle: setTemizle, denemeDogru: denemeDogru, zamanlayiciDurdur: zamanlayiciDurdur, oturum: function () { return oturum; }, test: function () { return test; }, baglacSorusu: baglacSorusu, baglacGrubu: baglacGrubu, PILOT: PILOT, KONTROL: KONTROL, RESIMLI: RESIMLI, resimAd: resimAd, RESIM_ETIKET: RESIM_ETIKET, resimAlt: resimAlt, soruResimAlt: soruResimAlt, yazimDegerlendir: yazimDegerlendir, yazarakMi: yazarakMi, harfFarki: harfFarki, yazilabilir: yazilabilir, dagarcik: function () { return dagarcik; }, dagarcikHesap: dagarcikHesap, DG_UYDURMA: DG_UYDURMA, yoklamaAdaylari: yoklamaAdaylari, soyleUyar: soyleUyar, tanimaVar: tanimaVar, kalipBul: kalipBul, secimGoster: secimGoster,
    resimleSec: resimleSec, resimleBaslat: resimleBaslat, ESYAZIM: ESYAZIM, sesUygun: sesUygun, kartArka: kartArka, ro: function () { return ro; }, RO_SURE: RO_SURE, roGruplar: roGruplar
  };

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', kur); else kur();
})();
