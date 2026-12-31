/* Recipe Book: storage, link reading, recipe text parsing, metric conversion. */
(function () {
  'use strict';
  var KEY = 'recipebook.v1';
  var CATS = ['Breakfast', 'Lunch', 'Dinner', 'Snacks', 'Desserts'];

  // ---------------------------------------------------------------- storage
  var db = { recipes: [], shop: { items: [], done: {} }, current: null };
  try { var saved = JSON.parse(localStorage.getItem(KEY) || 'null'); if (saved && typeof saved === 'object') db = Object.assign(db, saved); }
  catch (e) { try { if (!localStorage.getItem(KEY + '.broken')) localStorage.setItem(KEY + '.broken', localStorage.getItem(KEY)); } catch (e2) {} }
  // never let one damaged recipe break the app
  if (!Array.isArray(db.recipes)) db.recipes = [];
  db.recipes = db.recipes.filter(function (r) { return r && r.id; });
  db.recipes.forEach(function (r) {
    if (typeof r.title !== 'string' || !r.title.trim()) r.title = 'My recipe';
    if (!Array.isArray(r.ingredients)) r.ingredients = [];
    r.ingredients = r.ingredients.filter(function (g) { return g && typeof g.name === 'string'; });
    if (!Array.isArray(r.steps)) r.steps = [];
    r.steps = r.steps.map(function (st) { return typeof st === 'string' ? { text: st, timer: null } : st; }).filter(function (st) { return st && typeof st.text === 'string'; });
    if (!Array.isArray(r.tags)) r.tags = [];
    if (CATS.indexOf(r.cat) < 0) r.cat = 'Dinner';
  });
  if (!db.shop || typeof db.shop !== 'object') db.shop = { items: [], done: {} };
  if (!db.shop.items) {  // older versions kept whole recipes on the list
    var old = db.shop.ids || []; db.shop = { items: [], done: db.shop.done || {} };
    old.forEach(function (id) { var r = db.recipes.filter(function (x) { return x.id === id; })[0]; if (r) r.ingredients.forEach(function (g, i) { db.shop.items.push(shopItem(r, i)); }); });
  }
  delete db.pantry;
  if (!db.shop.done || typeof db.shop.done !== 'object') db.shop.done = {};
  db.shop.items = (db.shop.items || []).filter(function (x) { return x && x.key && db.recipes.some(function (r) { return r.id === x.rid; }); });
  function shopItem(r, i) { var g = r.ingredients[i]; return { rid: r.id, i: i, key: g.key || g.name.toLowerCase(), name: g.name.split(',')[0], amount: g.amount || '', value: g.value, unit: g.unit, from: r.title }; }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(db)); } catch (e) {} }
  function rerender() { if (window.__rerender) window.__rerender(); }

  // ---------------------------------------------------------------- text helpers
  var FRAC = { '½': 0.5, '¼': 0.25, '¾': 0.75, '⅓': 1 / 3, '⅔': 2 / 3, '⅛': 0.125, '⅜': 0.375, '⅝': 0.625, '⅞': 0.875, '⅕': 0.2 };
  function decode(s) { var t = document.createElement('textarea'); t.innerHTML = s; return t.value; }
  function stripEmoji(s) { return s.replace(/[\p{Extended_Pictographic}\u{1F3FB}-\u{1F3FF}\uFE0F\u200D]/gu, ''); }
  function systemDark() {
    try { if (window.Tastique && window.Tastique.systemDark) return !!window.Tastique.systemDark(); } catch (e) {}
    return !!(window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches);
  }
  function applyTheme() {
    var t = 'light'; try { t = localStorage.getItem('tastique.theme') || 'light'; } catch (e) {}
    var dark = t === 'dark' || (t === 'auto' && systemDark());
    if (document.documentElement && document.documentElement.classList) document.documentElement.classList.toggle('dark', dark);
    try { if (window.Tastique && window.Tastique.setDark) window.Tastique.setDark(dark); } catch (e) {}
  }
  // a link shared from another app while Tastique is already open, on any screen
  window.__onShared = function (t) { window.__SHARED__ = t; if (window.__go) window.__go('Share'); };
  window.__applyTheme = applyTheme;
  try { applyTheme(); } catch (e) {}
  function cap(s) { s = s.trim(); return s ? s[0].toUpperCase() + s.slice(1) : s; }
  function num(s) {
    s = String(s).trim().replace(',', '.');
    var m;
    if ((m = s.match(/^(\d+)\s+(\d+)\/(\d+)$/))) return +m[1] + m[2] / m[3];
    if ((m = s.match(/^(\d+)\/(\d+)$/))) return m[1] / m[2];
    if ((m = s.match(/^(\d+(?:\.\d+)?)\s*([½¼¾⅓⅔⅛⅜⅝⅞⅕])$/))) return +m[1] + FRAC[m[2]];
    if (FRAC[s] != null) return FRAC[s];
    return parseFloat(s);
  }
  var QS = '(?:\\d+\\s+\\d+\\/\\d+|\\d+\\/\\d+|\\d+(?:[.,]\\d+)?\\s*[½¼¾⅓⅔⅛⅜⅝⅞⅕]?|[½¼¾⅓⅔⅛⅜⅝⅞⅕])';
  var QTY = '(' + QS + ')(?:\\s*(?:-|–|to|до)\\s*(' + QS + '))?';
  var UNITS = [
    ['fluid ounces?|fl\\.? ?oz', 'floz'], ['tablespoons?|tbsps?|tbls?|tbs|с\\.?\\s?л\\.?|(?:супен[аи] )?лажиц[аи]', 'tbsp'],
    ['teaspoons?|tsps?|ч\\.?\\s?л\\.?|(?:кафен[аи] )?лажичк[аи]', 'tsp'], ['cups?|чаш[аи]|шолј[аи]', 'cup'],
    ['ounces?|oz', 'oz'], ['pounds?|lbs?', 'lb'], ['kilograms?|kilos?|kg|кг', 'kg'], ['grams?|gr?|гр?', 'g'],
    ['millilit(?:er|re)s?|ml|мл', 'ml'], ['decilit(?:er|re)s?|dl|дл', 'dl'], ['lit(?:er|re)s?|l|л', 'l'],
    ['pints?', 'pint'], ['quarts?', 'quart'], ['gallons?', 'gallon'], ['sticks?', 'stick'],
    ['pinch(?:es)?|прстофат', 'pinch'], ['dash(?:es)?', 'dash'], ['cloves?|чешн?и?ња?', 'clove'],
    ['cans?|tins?|конзерв[аи]', 'can'], ['packages?|packs?|packets?|pkgs?|sachets?|envelopes?|кесичк[аи]|пакет(?:и|че)?', 'pack'],
    ['slices?', 'slice'], ['handfuls?', 'handful'], ['bunch(?:es)?', 'bunch'], ['sprigs?', 'sprig'], ['pieces?|pcs|парчиња', 'piece']
  ];
  var UNIT_RE = UNITS.map(function (u) { return u[0]; }).join('|');
  function unitKey(word) {
    if (!word) return null;
    for (var i = 0; i < UNITS.length; i++) if (new RegExp('^(?:' + UNITS[i][0] + ')$', 'i').test(word.replace(/\.$/, ''))) return UNITS[i][1];
    return null;
  }
  var ML = { cup: 240, tbsp: 15, tsp: 5, floz: 30, pint: 473, quart: 946, gallon: 3785, ml: 1, dl: 100, l: 1000 };
  var GR = { oz: 28.35, lb: 453.6, g: 1, kg: 1000, stick: 113 };
  // grams per US cup
  var DENS = [
    ['almond flour|ground almonds', 96], ['coconut flour', 112], ['bread flour', 127], ['whole wheat flour|wholemeal', 120], ['cake flour', 114], ['flour|брашно', 125],
    ['brown sugar', 213], ['powdered sugar|icing sugar|confectioner', 120], ['coconut sugar', 160], ['sugar|шеќер', 200],
    ['butter|путер', 227], ['cocoa|какао', 85], ['cornstarch|corn starch|cornflour|скроб', 120], ['rolled oats|oats|овесни', 90],
    ['rice|ориз', 185], ['quinoa', 170], ['lentil', 192], ['chocolate chip', 170], ['chocolate', 170],
    ['walnut|pecan|chopped nuts|hazelnut', 115], ['almond', 140], ['peanut butter', 258], ['honey|мед', 340], ['maple syrup', 315], ['molasses', 330], ['jam', 320],
    ['parmesan|пармезан', 100], ['feta|сирење', 150], ['cream cheese', 232], ['ricotta|урда', 246], ['mascarpone', 240], ['cottage cheese', 225],
    ['cheese|кашкавал', 113], ['greek yogurt|yogurt|yoghurt|јогурт', 245], ['sour cream|павлака', 230], ['mayonnaise|mayo|мајонез', 220],
    ['breadcrumbs|bread crumbs|презла', 108], ['panko', 50], ['shredded coconut|coconut flakes|desiccated', 85], ['raisin', 145], ['cranberr', 120],
    ['blueberr|raspberr', 145], ['strawberr', 160], ['spinach|спанаќ', 30], ['onion|кромид', 160], ['tomato paste|curry paste|tahini|miso|harissa|pesto', 260], ['tomato|домат', 180],
    ['corn', 165], ['peas|грашок', 145], ['beans|chickpea|грав', 180], ['mushroom|печурк', 70], ['carrot|морков', 110], ['parsley|cilantro|coriander|basil|dill|herbs|магдонос', 30],
    ['banana|банан', 225], ['pumpkin', 245], ['flax|chia', 165], ['sesame', 144], ['salt|сол', 288], ['baking powder|прашок за пециво', 192],
    ['baking soda|bicarbonate|сода бикарбона', 240], ['yeast|квасец', 144],
    ['garam masala|curry powder|masala|chili flakes|chilli flakes|red pepper flakes|cinnamon|paprika|cumin|turmeric|nutmeg|ginger powder|ground ginger|garlic powder|onion powder|chili|oregano|thyme|pepper|spice|seasoning|cimet|цимет|пипер|бибер', 120]
  ];
  var LIQUID = /water|milk|cream|buttermilk|kefir|stock|broth|juice|oil|vinegar|wine|soy sauce|sauce|extract|syrup|coffee|espresso|beer|rum|liqueur|вода|млеко|масло|сок|оцет|вино|кефир/i;
  function density(name) { if (/buttermilk|млеко|milk\b/i.test(name)) return null; for (var i = 0; i < DENS.length; i++) if (new RegExp(DENS[i][0], 'i').test(name)) return DENS[i][1]; return null; }
  function round(v, unit) {
    if (unit === 'pcs') return Math.round(v * 4) / 4;
    if (v < 3) return Math.round(v * 2) / 2;
    if (v < 20) return Math.round(v);
    if (v < 500) return Math.round(v / 5) * 5;
    return Math.round(v / 10) * 10;
  }
  function fmt(v) {
    var w = Math.floor(v), f = v - w, fr = { 0.25: '¼', 0.5: '½', 0.75: '¾' }[Math.round(f * 4) / 4];
    if (Math.abs(f) < 0.01) return String(w);
    if (fr && Math.abs(f - Math.round(f * 4) / 4) < 0.02) return (w ? w : '') + fr;
    return String(Math.round(v * 10) / 10);
  }

  /* Convert a quantity + unit for ingredient `name` to metric. */
  function toMetric(q, q2, unit, name) {
    var val = q2 != null && !isNaN(q2) ? (q + q2) / 2 : q, origUnit = unit;
    if (isNaN(val)) return null;
    if (unit && ML[unit] != null && unit !== 'ml' && unit !== 'l' && unit !== 'dl') {
      var ml = val * ML[unit], d = density(name);
      if (d && !(LIQUID.test(name) && !/\bbutter\b|honey|peanut|mayo|yogurt|cream cheese|sour cream/i.test(name)))
        return { value: round(ml / 240 * d), unit: 'g', converted: true };
      return ml >= 1000 ? { value: Math.round(ml / 10) / 100, unit: 'l', converted: true } : { value: round(ml), unit: 'ml', converted: true };
    }
    if (unit === 'l' || unit === 'dl' || unit === 'ml') { var m2 = val * ML[unit]; return { value: m2 >= 1000 ? Math.round(m2 / 10) / 100 : round(m2), unit: m2 >= 1000 ? 'l' : 'ml', converted: false }; }
    if (unit && GR[unit] != null) {
      var g = val * GR[unit];
      return { value: g >= 1000 ? Math.round(g / 10) / 100 : round(g), unit: g >= 1000 ? 'kg' : 'g', converted: unit !== 'g' && unit !== 'kg' };
    }
    return { value: round(val, 'pcs'), unit: unit || 'pcs', converted: false, origUnit: origUnit };
  }
  var UNIT_LABEL = { clove: ['clove', 'cloves'], can: ['can', 'cans'], pack: ['pack', 'packs'], slice: ['slice', 'slices'], pinch: ['pinch', 'pinches'],
    dash: ['dash', 'dashes'], handful: ['handful', 'handfuls'], bunch: ['bunch', 'bunches'], sprig: ['sprig', 'sprigs'], piece: ['piece', 'pieces'] };
  function amountText(m) {
    if (!m) return '';
    if (m.unit === 'pcs') return fmt(m.value);
    if (/^(g|ml|kg|l)$/.test(m.unit)) return String(m.value).replace(/\.0+$/, '') + ' ' + m.unit;
    if (UNIT_LABEL[m.unit]) return fmt(m.value) + ' ' + UNIT_LABEL[m.unit][m.value > 1 ? 1 : 0];
    return fmt(m.value) + ' ' + m.unit;
  }

  /* Parse one ingredient line. */
  function parseIngredient(line) {
    var s = stripEmoji(line).replace(/^[\s\-–•▪◦·*✓✔►▶>]+/, '').replace(/\s+/g, ' ').trim();
    if (!s) return null;
    var pm = s.match(/^(?:a\s+)?(pinch|dash|handful|splash|knob|drizzle)\s+(?:of\s+)?(.+)$/i);
    if (pm) return { name: cap(pm[2].replace(/[,:]$/, '')), amount: 'a ' + pm[1].toLowerCase(), orig: '', key: coreName(pm[2]) };
    var re = new RegExp('^(?:about |approx\\.? |~)?' + QTY + '\\s*(' + UNIT_RE + ')?\\.?(?=\\s|$|\\()\\s*(?:of\\s+)?(.*)$', 'i');
    var m = s.match(re), q, q2, unit, name, origTxt = '';
    if (m) {
      q = num(m[1]); q2 = m[2] ? num(m[2]) : null; unit = unitKey(m[3]); name = m[4];
      origTxt = s.slice(0, s.length - m[4].length).trim();
    } else {
      var re2 = new RegExp('^(.*?)\\s*[-–:]?\\s*' + QTY + '\\s*(' + UNIT_RE + ')\\.?\\s*$', 'i');
      var m2 = s.match(re2);
      if (m2 && m2[1]) { name = m2[1]; q = num(m2[2]); q2 = m2[3] ? num(m2[3]) : null; unit = unitKey(m2[4]); origTxt = s.slice(m2[1].length).replace(/^[\s\-–:]+/, ''); }
      else if ((m2 = s.match(new RegExp('^(.*?\\p{L})\\s*[-–:]\\s*' + QTY + '\\s*$', 'iu')))) { name = m2[1]; q = num(m2[2]); q2 = m2[3] ? num(m2[3]) : null; unit = null; origTxt = ''; }
      else {
        var tt = s.match(/^(.*?)[\s,(]*(to taste|as needed|as required|optional|по вкус|по желба)\)?\.?$/i);
        if (tt && tt[1]) return { name: cap(tt[1].replace(/[,:]$/, '')), amount: tt[2].toLowerCase(), orig: '', key: coreName(tt[1]) };
        return { name: cap(s.replace(/[,:]$/, '')), amount: '', orig: '', key: coreName(s) };
      }
    }
    // "1 (14 oz) can tomatoes": the size in brackets is the real amount
    var lead = name.match(/^\(([^)]*)\)\s*(?:(cans?|tins?|packages?|packets?|jars?|bags?|boxes|box|bottles?|cartons?|containers?|blocks?)\s+)?(.*)$/i);
    if (lead) {
      var lm = lead[1].match(new RegExp('^(?:about )?' + QTY + '\\s*(' + UNIT_RE + ')\\.?(?:\\s.*)?$', 'i'));
      var lu = lm && unitKey(lm[3]);
      if (lm && lu && (ML[lu] != null || GR[lu] != null) && (!unit || unit === 'can' || unit === 'pack' || lead[2])) {
        var mult = q || 1, lq = num(lm[1]) * mult, lq2 = lm[2] ? num(lm[2]) * mult : null;
        var lc = toMetric(lq, lq2, lu, lead[3]);
        if (lc) { name = lead[3]; origTxt = (origTxt + ' (' + lead[1] + ')' + (lead[2] ? ' ' + lead[2] : '')).trim(); q = lq; q2 = lq2; unit = lu; }
      } else name = lead[3] ? (lead[2] ? lead[2] + ' ' : '') + lead[3] : name; // "1 cup (2 sticks) butter"
    }
    // a metric amount given in brackets wins: "2 cups (250 g) flour"
    var br = name.match(/^\(([^)]*)\)\s*(.*)$/) || name.match(/^(.*?)\s*\(([^)]*\d[^)]*)\)\s*$/);
    var metric = null;
    if (br) {
      var inner = br[1].indexOf('(') < 0 && /\d/.test(br[1]) && /^\(/.test(name) ? br[1] : br[2];
      var mm = inner && inner.match(new RegExp(QTY + '\\s*(g|grams?|ml|kg|l|гр?|мл|кг|л)(?![\\p{L}])', 'iu'));
      if (mm) { metric = toMetric(num(mm[1]), mm[2] ? num(mm[2]) : null, unitKey(mm[3]), name); name = name.replace('(' + inner + ')', '').trim(); }
    }
    name = name.replace(/^of\s+/i, '').replace(/\s+/g, ' ').replace(/[,;:.]\s*$/, '').trim();
    var conv = metric || toMetric(q, q2, unit, name), rangeTxt = '';
    if (!metric && q2 != null && !isNaN(q2) && q2 !== q) {
      var c1 = toMetric(q, null, unit, name), c2 = toMetric(q2, null, unit, name);
      if (c1 && c2 && c1.unit === c2.unit && c1.value !== c2.value) { conv = c2; rangeTxt = amountText(c1).replace(/\s*(g|ml|kg|l)$/, '') + '–' + amountText(c2); }
    }
    var unitWord = unit && UNIT_LABEL[unit] == null && unit !== 'g' && unit !== 'ml' && unit !== 'kg' && unit !== 'l' && unit !== 'dl';
    return {
      name: cap(name || s), amount: rangeTxt || amountText(conv),
      orig: conv && conv.converted ? origTxt.replace(/\s+/g, ' ') : '',
      value: conv ? conv.value : null, unit: conv ? conv.unit : null,
      key: coreName(name || s), imperial: !!unitWord
    };
  }

  /* Convert measures inside free text (steps). */
  function convertText(t) {
    function toC(f) { return Math.round((f - 32) * 5 / 9 / 10) * 10 + ' °C'; }
    // both given: keep the Celsius one
    t = t.replace(/(\d{3})\s*(?:°|º)?\s*F\b\s*\(\s*(?:about\s*)?(\d{2,3})\s*(?:°|º)?\s*C\s*\)/gi, '$2 °C')
         .replace(/(\d{2,3}\s*(?:°|º)\s*C)\s*\(\s*\d{3}\s*(?:°|º)?\s*F\s*\)/gi, '$1')
         .replace(/(\d{2,3}\s*(?:°|º)\s*C)\s*\/\s*\d{3}\s*(?:°|º)?\s*F\b/gi, '$1')
         .replace(/\d{3}\s*(?:°|º)?\s*F\s*\/\s*(\d{2,3})\s*(?:°|º)?\s*C\b/gi, '$1 °C');
    t = t.replace(/(\d{3})\s*(?:°|º|degrees?)?\s*F(?:ahrenheit)?\b/g, function (m, f) { return toC(f); });
    // "400 degrees" and "bake at 350" in an oven step: these are Fahrenheit
    t = t.replace(/(\d{3})\s*(?:°|º)?\s*degrees?(?!\s*(?:C|celsius|Ц))/gi, function (m, f) { return +f >= 250 && +f <= 550 ? toC(f) : m; });
    if (/oven|bake|baking|roast|broil/i.test(t)) t = t.replace(/\b(at|to)\s+(\d{3})(?!\s*(?:°|º|degrees?|C\b|F\b|g\b|ml\b|\d|[.,]\d))/gi, function (m, w, f) { return +f >= 275 && +f <= 525 ? w + ' ' + toC(f) : m; });
    function cm(v) { v = v * 2.54; return v < 1 ? String(Math.round(v * 10) / 10).replace(/^0\./, '0.') : String(Math.round(v)); }
    t = t.replace(/(\d+(?:\.\d+)?)\s*[x×]\s*(\d+(?:\.\d+)?)\s*(?:-|\s)?(?:inch(?:es)?|in\.|")/gi, function (m, a, b) { return Math.round(a * 2.54) + ' × ' + Math.round(b * 2.54) + ' cm'; });
    t = t.replace(new RegExp('(' + QS + ')\\s*(?:-|\\s)?(?:inch(?:es)?|")(?=\\W|$)', 'gi'), function (m, a) { return cm(num(a)) + ' cm'; });
    t = t.replace(/\ban (\d)/g, function (m, d) { return /^8/.test(d) ? m : 'a ' + d; }).replace(/\ba (8\d* )/g, 'an $1');
    var re = new RegExp(QTY + '\\s*(cups?|tablespoons?|tbsps?|tbs|teaspoons?|tsps?|ounces?|oz|pounds?|lbs?|sticks?|fl\\.? ?oz)\\b\\.?(\\s+(?:of\\s+)?[a-zA-Z][a-zA-Z\\- ]{0,25})?', 'gi');
    return t.replace(re, function (all, a, b, u, rest) {
      var c = toMetric(num(a), b ? num(b) : null, unitKey(u), rest || '');
      return c ? amountText(c) + (rest || '') : all;
    });
  }

  var DESCR = /\b(fresh(?:ly)?|chopped|minced|diced|sliced|large|small|medium|finely|roughly|thinly|ground|grated|shredded|melted|softened|unsalted|salted|room temperature|cold|warm|hot|extra|virgin|all[- ]purpose|plain|white|granulated|optional|to taste|for serving|for garnish|organic|boneless|skinless|ripe|peeled|crushed|dried|frozen|cooked|uncooked|raw|whole|low[- ]fat|full[- ]fat|packed|lightly|beaten|halved|cubed|of|the|a|an|and|or|about|some|few|ситно|сецкан[аио]?|свеж[аио]?)\b/gi;
  function singular(w) { return w.replace(/(ies)$/, 'y').replace(/(oes)$/, 'o').replace(/(ches|shes|sses)$/, function (m) { return m.slice(0, -2); }).replace(/([^s])s$/, '$1'); }
  function coreName(name) {
    var s = String(name).toLowerCase().replace(/\(.*?\)/g, ' ').split(/,| - /)[0].replace(DESCR, ' ').replace(/[^\p{L}\s-]/gu, ' ').replace(/\s+/g, ' ').trim();
    var w = s.split(' ').filter(Boolean);
    if (!w.length) return String(name).toLowerCase().trim();
    w[w.length - 1] = singular(w[w.length - 1]);
    return w.slice(-3).join(' ');
  }

  // ---------------------------------------------------------------- recipe text parsing
  var ING_H = /^(?:ingredients?|you(?:'|’)?ll need|what you(?:'|’)?ll need|what you need|shopping list|состојки|потребни состојки|потребно)(?:(?![\p{L}])[^.!?]{0,34})?$/iu;
  var STEP_H = /^(?:instructions?|method|directions?|steps?|how to(?: make)?(?: it)?|preparation|prep|making it|to make|подготовка|начин на подготовка|постапка|упатство)(?:(?![\p{L}])[^.!?]{0,30})?$/iu;
  var SUB_H = /^(?:for (?:the )?[\p{L} ]{2,28}|(?:optional )?toppings?|to serve|for serving|garnish|(?:the )?(?:sauce|dough|filling|glaze|frosting|icing|dressing|marinade|base|crust|batter|topping|cream|syrup)|за [\p{L} ]{2,28}|фил|тесто|прелив)$/iu;
  var STOP = /^(?:#|follow\b|save (?:this|for)|tag (?:a|someone)|share with|recipe (?:by|credit)|credit|link in bio|комент|следи)/i;
  // the first word of a cooking step
  var VERBS = /^(?:then|next|finally|meanwhile|now|once|when|after|while|first|lastly|preheat|pre-heat|mix|add|bake|cook|place|put|pour|whisk|stir|heat|combine|serve|rinse|wash|soak|drain|chop|cut|slice|dice|peel|grate|mince|crush|mash|blend|beat|fold|knead|roll|spread|fill|layer|shape|form|divide|bring|boil|simmer|reduce|cover|uncover|remove|take|transfer|top|garnish|sprinkle|season|let|leave|allow|set|keep|fry|saute|sauté|roast|grill|toast|brown|sear|melt|warm|cool|chill|refrigerate|freeze|grease|line|brush|dust|coat|dip|toss|squeeze|zest|pat|dry|wrap|enjoy|start|make|prepare|in a|in the|using|use|repeat|flip|turn|check|insert|press|sift|whip|cream|marinate|steam|microwave|pulse|process|scoop|stuff|arrange|return|continue|wait|измешајте|додадете|додајте|ставете|печете|варете|пржете|исечете|сечете|наредете|оставете|истурете|загрејте|измијте|посолете|послужете|мешајте|матете)(?![\p{L}])/iu;
  function cleanLine(l) { return stripEmoji(decode(l).replace(/(\d)\uFE0F?\u20E3/g, '$1. ')).replace(/\s+/g, ' ').trim(); }
  function words(l) { return l.split(/\s+/).filter(Boolean).length; }
  var QTY_START = function () { return new RegExp('^[\\-–•▪*✓✔]?\\s*(?:\\d+\\s*[.)]\\s+)?(?:about |approx\\.? |~)?' + QTY + '\\s*(?:' + UNIT_RE + ')?(?![\\p{L}])', 'iu'); };
  var QTY_UNIT_START = function () { return new RegExp('^[\\-–•▪*✓✔]?\\s*(?:\\d+\\s*[.)]\\s+)?(?:about |approx\\.? |~)?' + QTY + '\\s*(?:' + UNIT_RE + ')\\.?(?![\\p{L}])', 'iu'); };
  var ING_HINT = /(?:to taste|for serving|for garnish|for (?:the )?(?:pan|frying|brushing|greasing|dusting|topping|decorat\w*)|optional|a pinch|pinch of|handful|by taste|по вкус|за служење)/i;
  function numbered(l) { return /^(?:step\s*)?\d+\s*[.):\-]\s+\S/i.test(l) && !QTY_START().test(l.replace(/^(?:step\s*)?\d+\s*[.):\-]\s+/i, '')); }
  // a line that can only be a step
  function stepLine(l) {
    var bare = l.replace(/^(?:step\s*)?\d+\s*[.):\-]\s*/i, '').replace(/^[\-–•▪*✓✔]\s*/, '');
    if (QTY_UNIT_START().test(l) && words(l) <= 9 && !/[.!]$/.test(l)) return false;
    if (ING_HINT.test(l) && !/[.!]$/.test(l) && words(l) <= 12) return false;
    if (new RegExp(QTY + '\\s*(?:' + UNIT_RE + ')\\.?\\s*$', 'i').test(l) && words(l) <= 7) return false;
    if (VERBS.test(bare)) {
      // words that are also ingredients ("warm water", "cream cheese", "brown sugar") need a longer line
      var amb = /^(?:warm|cream|brown|dry|top|line|set|cool|process|steam|zest|dust|cut|whip|roast|toast|wrap|press|dip|season|keep|now|first)(?![\p{L}])/iu.test(bare);
      if (amb && /^\S+\s+(?:cheese|sugar|water|milk|yeast|rice|bread|butter|cream|flour|onions?|beans|lentils|fruit|sauce|stock|broth|chocolate|ham|beef|chicken|turkey|nuts|almonds|peppers?|tomatoes|mushrooms|vegetables)(?![\p{L}])/iu.test(bare) && !/[.!]$/.test(bare)) return false;
      if (words(bare) >= (amb ? 4 : 2) || (/[.!]$/.test(bare) && words(bare) >= 2)) return true;
    }
    if (numbered(l) && words(bare) >= 3) return true;
    if (/[.!]$/.test(l) && words(l) >= 7 && !ING_HINT.test(l)) return true;
    return l.length >= 95;
  }
  function looksIngredient(l) {
    if (stepLine(l)) return false;
    if (QTY_START().test(l) && l.length < 90) return true;
    if (new RegExp(QTY + '\\s*(?:' + UNIT_RE + ')\\.?\\s*$', 'i').test(l) && l.length < 60) return true;
    if (new RegExp('^[\\p{L}][\\p{L} \'’]{1,30}\\s*[-–:]\\s*' + QTY + '\\s*(?:' + UNIT_RE + ')?\\.?\\s*$', 'iu').test(l)) return true;
    if (/^[\-–•▪*✓✔]\s*\S/.test(l) && l.length < 80) return true;
    if (ING_HINT.test(l) && l.length < 90) return true;
    return false;
  }
  function stripNum(l) { return l.replace(/^(?:step\s*)?\d+\s*[.):\-]\s*/i, '').replace(/^[\-–•▪*✓✔]\s*/, '').trim(); }

  // a whole recipe in one paragraph, with the ingredients as a comma list
  function oneParagraph(text) {
    var t = String(text || '').trim();
    if (/\n\s*\S[\s\S]*\n/.test(t)) return null;
    if (/(?:ingredients?|состојки)\s*:/i.test(t)) return null;
    var listRe = new RegExp('(?:^|[:,;]\\s*|\\band\\s+)' + QTY + '\\s*(?:' + UNIT_RE + ')?\\.?\\s+[\\p{L}]', 'giu');
    var hits = t.match(listRe); if (!hits || hits.length < 3) return null;
    var colon = t.search(/:\s*/), title = '';
    var start = 0;
    if (colon > 0 && colon < 60 && !/\d/.test(t.slice(0, colon))) { title = t.slice(0, colon).trim(); start = colon + 1; }
    var rest = t.slice(start), end = rest.search(/\.\s+(?=[A-ZА-Ш])/u);
    var list = end > 0 ? rest.slice(0, end) : rest, after = end > 0 ? rest.slice(end + 1).trim() : '';
    var items = list.split(/\s*[,;]\s*|\s+and\s+(?=[\d½¼¾⅓⅔])/).map(function (x) { return x.trim(); }).filter(Boolean);
    if (items.length < 3) return null;
    return (title ? title + '\n' : '') + 'Ingredients\n' + items.join('\n') + (after ? '\nInstructions\n' + after.split(/(?<=[.!?])\s+(?=[A-ZА-Ш])/u).join('\n') : '');
  }

  function parseText(text) {
    var op = oneParagraph(text); if (op) text = op;
    var raw = String(text || '').replace(/\r/g, '').split('\n');
    var lines = [];
    for (var i = 0; i < raw.length; i++) {
      var l = cleanLine(raw[i]);
      if (!l) { if (lines.length && lines[lines.length - 1] !== '') lines.push(''); continue; }
      if (STOP.test(l) && lines.length > 3) break;
      l = l.replace(/(?:\s#[\p{L}\d_]+)+\s*$/u, '').trim();
      if (!l || /^(?:#[\p{L}\d_]+\s*)+$/u.test(l)) continue;
      // "Ingredients: 2 eggs, 1 cup milk" on one line
      var pre = l.match(/^(.{3,70}?)\s+((?:ingredients?|состојки)\s*:.*)$/iu);
      if (pre && !lines.filter(Boolean).length) { lines.push(pre[1]); l = pre[2]; }
      var inl = l.match(/^(ingredients?|instructions?|method|directions?|preparation|состојки|подготовка)\s*:\s*(.+)$/iu);
      if (inl) {
        var body = inl[2], rest = '', cut = body.search(/[.!]\s+(?=[A-ZА-Ш])/u);
        if (/^ingredient|^состојки/i.test(inl[1]) && cut > 0) { rest = body.slice(cut + 1).trim(); body = body.slice(0, cut); }
        lines.push(inl[1]);
        if (/^ingredient|^состојки/i.test(inl[1])) body.split(/\s*;\s*|\s*,\s*(?=\d|[½¼¾⅓⅔])|\s*,\s+(?=(?:a |an |some )?[a-zа-ш-]+(?:\s[a-zа-ш-]+)?\s*(?:,|$))/u).forEach(function (p) { if (p.trim()) lines.push(p.trim()); });
        else body.split(/(?<=[.!?])\s+(?=[A-ZА-Ш])/u).forEach(function (p) { lines.push(p); });
        if (rest) { lines.push('Instructions'); rest.split(/(?<=[.!?])\s+(?=[A-ZА-Ш])/u).forEach(function (p) { lines.push(p); }); }
        continue;
      }
      lines.push(l);
    }
    var title = '', ings = [], steps = [], mode = 'top', intro = [], hadIngH = false, hadStepH = false;
    for (var k = 0; k < lines.length; k++) {
      var l = lines[k];
      if (l === '') continue;
      var bare = l.replace(/[:\-–]+\s*$/, '').trim();
      if (ING_H.test(bare)) { mode = 'ing'; hadIngH = true; continue; }
      if (STEP_H.test(bare)) { mode = 'step'; hadStepH = true; continue; }
      // sub-headers like "For the filling:" — they also say ingredients follow
      if (SUB_H.test(bare) || (/:$/.test(l) && l.length < 40 && words(l) <= 5)) {
        if (mode !== 'top' || title) {
          var nx = lines.slice(k + 1).filter(Boolean)[0] || '';
          if (mode === 'step' && nx && !stepLine(nx) && (looksIngredient(nx) || words(nx) <= 5)) mode = 'ing';
          if (mode === 'top' && nx && !stepLine(nx)) mode = 'ing';
          continue;
        }
      }
      if (mode === 'top') {
        if (!title && l.length < 80 && !looksIngredient(l) && !(VERBS.test(stripNum(l)) && stepLine(l))) { title = l.replace(/[:.!]+$/, ''); continue; }
        if (looksIngredient(l)) { ings.push(l); mode = 'ing'; continue; }
        if (stepLine(l) && VERBS.test(stripNum(l))) { steps.push(l); mode = 'step'; continue; }
        if (numbered(l)) { steps.push(l); mode = 'step'; continue; }
        // short plain lines after the name are ingredients ("salt", "warm water")
        if (title && words(l) <= 6 && !/[.!?]$/.test(l)) { ings.push(l); mode = 'ing'; continue; }
        intro.push(l); continue;
      }
      if (mode === 'ing') {
        if (stepLine(l)) { mode = 'step'; steps.push(l); } else ings.push(l);
        continue;
      }
      // steps: a clear ingredient line here means a second list started without a header
      if (!hadStepH && QTY_UNIT_START().test(l) && words(l) <= 7 && !/[.!]$/.test(l)) { ings.push(l); continue; }
      var prev = steps[steps.length - 1];
      if (prev && !/^(?:step\s*)?\d+\s*[.)]/i.test(l) && /^(?:step\s*)?\d+\s*[.)]/i.test(prev) && !/[.!?:]$/.test(prev) && !VERBS.test(l)) steps[steps.length - 1] += ' ' + l;
      else if (l.length < 14 && prev && !/^\d/.test(l) && !VERBS.test(l)) steps[steps.length - 1] += ' ' + l; else steps.push(l);
    }
    if (!steps.length && intro.length) steps = intro.filter(function (p) { return p.length > 40; });
    if (steps.length <= 2) { var sp = []; steps.forEach(function (p) { sp = sp.concat(p.length > 80 ? p.split(/(?<=[.!?])\s+(?=[A-ZА-Ш0-9])/u) : [p]); }); steps = sp; }
    return { title: title, ingredients: ings, steps: steps.map(stripNum).filter(function (s) { return s.length > 3; }), intro: intro.join(' ') };
  }

  // ---------------------------------------------------------------- classification
  var CAT_WORDS = {
    Desserts: /\b(?:cakes?|cupcakes?|cheesecake)\b|cookie|brownie|dessert|\bpies?\b|\btarts?\b|\bsweets?\b|chocolate|ice cream|pudding|muffin|banana bread|cheesecake|cupcake|frosting|tiramisu|mousse|biscuit|caramel|donut|doughnut|fudge|baklava|торта|колач|слатко|кекс|чоколад/i,
    Breakfast: /pancake|waffle|omelet|omelette|granola|oatmeal|porridge|smoothie|french toast|shakshuka|breakfast|crepe|overnight oats|scrambled|frittata|egg muffin|bagel|појадок|палачинк|омлет|кајгана/i,
    Snacks: /snack|\bdips?\b|hummus|chips|crisps|crackers|popcorn|energy balls|protein balls|\bbites\b|granola bars?|\bbars\b|nachos|appeti[sz]er|finger food|salsa|guacamole|spring rolls|\bwings\b|\bfries\b|bruschetta|crostini|pretzels?|trail mix|roasted nuts|мезе|грицки/i,
    Lunch: /salad|sandwich|wrap|soup|burger|lunch|taco|quesadilla|toastie|panini|poke|bowl|ручек|салата|супа|чорба/i,
    Dinner: /pasta|steak|curry|roast|stew|salmon|risotto|lasagna|lasagne|dinner|casserole|chicken|beef|pork|lamb|fish|shrimp|meatball|noodle|вечера|мусака|сарма|тавче/i
  };
  function category(title, all, hint) {
    var h = String(hint || '').toLowerCase();
    if (/dessert|cake|cookie|sweet|baking/.test(h)) return 'Desserts';
    if (/breakfast|brunch/.test(h)) return 'Breakfast';
    if (/snack|appetizer|starter|side/.test(h)) return 'Snacks';
    if (/lunch|salad|soup|sandwich/.test(h)) return 'Lunch';
    if (/dinner|main|entree/.test(h)) return 'Dinner';
    var order = ['Desserts', 'Breakfast', 'Snacks', 'Lunch', 'Dinner'], tOrder = ['Breakfast', 'Desserts', 'Snacks', 'Lunch', 'Dinner'];
    for (var i = 0; i < tOrder.length; i++) if (CAT_WORDS[tOrder[i]].test(title)) return tOrder[i];
    var score = {}, best = 'Dinner', bs = 0;
    order.forEach(function (c) { var m = all.match(new RegExp(CAT_WORDS[c].source, 'gi')); score[c] = m ? m.length : 0; if (score[c] > bs) { bs = score[c]; best = c; } });
    if (/sugar|шеќер/i.test(all) && /bake|oven|рерна/i.test(all) && !/chicken|beef|pork|fish|salmon/i.test(all) && bs < 2) return 'Desserts';
    return best;
  }
  function kindOf(title, cat, all) {
    var s = (title + ' ' + all).toLowerCase();
    if (/pancake|crepe|waffle|палачинк/.test(title.toLowerCase())) return 'pancakes';
    if (/shakshuka|omelet|frittata|egg|јајц/.test(title.toLowerCase())) return 'shakshuka';
    if (/pasta|spaghetti|noodle|lasagn|penne|tagliatelle|макарон|шпагети/.test(s)) return 'pasta';
    if (/salmon|fish|steak|chicken|beef|pork|lamb|риба|пилешк|месо/.test(title.toLowerCase())) return 'salmon';
    if (cat === 'Desserts') return 'bread';
    if (cat === 'Breakfast') return 'pancakes';
    if (cat === 'Lunch' || cat === 'Snacks') return 'bowl';
    return /bowl|salad|soup|rice/.test(s) ? 'bowl' : 'salmon';
  }
  var ACTIONS = [
    ['oven', new RegExp('(?<!\\p{L})(?:bake|oven|roast|broil|preheat|рерна|печете во)(?!\\p{L})', 'iu'), 'in the oven'],
    ['pour', new RegExp('(?<!\\p{L})(?:pour|drizzle|ladle|истурете|прелијте)(?!\\p{L})', 'iu'), 'pouring'],
    ['rest', new RegExp('(?<!\\p{L})(?:rest|chill|refrigerate|fridge|set aside|let (?:it )?(?:sit|stand|cool|rise)|cool|marinate|proof|soak|оставете|ладилник)(?!\\p{L})', 'iu'), 'resting'],
    ['heat', new RegExp('(?<!\\p{L})(?:heat|fry|sauté|saute|boil|simmer|sear|brown|melt|cook|grill|toast|загрејте|пржете|варете|динстајте)(?!\\p{L})', 'iu'), 'on the stove'],
    ['whisk', new RegExp('(?<!\\p{L})(?:whisk|mix|stir|beat|combine|blend|fold|knead|toss|измешајте|матете|изматете|мешајте)(?!\\p{L})', 'iu'), 'mixing']
  ];
  function actionOf(t) { for (var i = 0; i < ACTIONS.length; i++) if (ACTIONS[i][1].test(t)) return { a: ACTIONS[i][0], label: ACTIONS[i][2] }; return null; }
  function timerOf(t) {
    var m = t.match(/(\d+(?:[.,]\d+)?)(?:\s*(?:-|–|to|до)\s*(\d+(?:[.,]\d+)?))?\s*(hours?|hrs?|h\b|minutes?|mins?|m\b|seconds?|secs?|часа?|минути?|мин)/i);
    if (!m) return null;
    var v = parseFloat((m[2] || m[1]).replace(',', '.')), u = m[3].toLowerCase();
    var sec = /^h|^ч/.test(u) ? v * 3600 : /^s/.test(u) ? v : v * 60;
    return sec >= 30 && sec <= 6 * 3600 ? Math.round(sec) : null;
  }

  // things that are hard to buy in North Macedonia, with local substitutes
  var HARD = [
    [/buttermilk/i, 'Buttermilk', ['Kefir, the same amount', 'Plain yogurt and milk, half each', 'Milk with lemon juice (15 ml per 240 ml), rest 10 min']],
    [/half[- ]and[- ]half|half & half/i, 'Half-and-half', ['Milk and cooking cream, half each', 'Whole milk with a little butter']],
    [/graham cracker/i, 'Graham crackers', ['Plain Petit Beurre biscuits, crushed', 'Digestive biscuits, crushed']],
    [/maple syrup/i, 'Maple syrup', ['Honey', 'Date or agave syrup', 'Sugar syrup with a little vanilla']],
    [/molasses/i, 'Molasses', ['Dark honey', 'Brown sugar dissolved in a little water', 'Date syrup']],
    [/corn syrup/i, 'Corn syrup', ['Glucose syrup', 'Honey', 'Thick sugar syrup']],
    [/shortening|crisco/i, 'Vegetable shortening', ['Butter', 'Lard (маст)', 'Baking margarine']],
    [/self[- ]ris(?:ing|en)|self[- ]raising/i, 'Self-raising flour', ['Plain flour with 8 g baking powder and a pinch of salt per 125 g']],
    [/cake flour/i, 'Cake flour', ['Plain flour (тип 400) with 16 g cornstarch per 125 g']],
    [/kosher salt/i, 'Kosher salt', ['Fine salt, about half the amount', 'Coarse sea salt']],
    [/old bay|cajun/i, 'Cajun / Old Bay seasoning', ['Paprika, garlic powder, black pepper and thyme mixed']],
    [/chipotle/i, 'Chipotle', ['Smoked paprika with chili flakes']],
    [/gochujang/i, 'Gochujang', ['Chili paste with a little honey and soy sauce']],
    [/\bmiso\b/i, 'Miso paste', ['Soy sauce, a little less']],
    [/fish sauce/i, 'Fish sauce', ['Soy sauce with a squeeze of lime']],
    [/monterey jack|pepper jack|colby|american cheese|cheddar/i, 'This cheese', ['Kashkaval (кашкавал)', 'Gouda or Edam']],
    [/ranch/i, 'Ranch dressing', ['Yogurt with garlic, dill and parsley']],
    [/evaporated milk/i, 'Evaporated milk', ['Milk simmered down to half', 'Cooking cream thinned with milk']],
    [/pumpkin pur[eé]e|canned pumpkin/i, 'Pumpkin purée', ['Roasted, mashed pumpkin (тиква)']],
    [/bisquick/i, 'Bisquick', ['Plain flour with baking powder, salt and butter']],
    [/vanilla extract/i, 'Vanilla extract', ['Vanilla sugar, one 10 g sachet per 5 ml', 'Vanilla essence, a few drops']],
    [/sriracha/i, 'Sriracha', ['Chili sauce with a little garlic']],
    [/jalape[nñ]o/i, 'Jalapeño', ['Fresh hot green pepper (лута пиперка)']],
    [/cilantro/i, 'Cilantro', ['Fresh parsley', 'Leave it out']],
    [/panko/i, 'Panko', ['Plain breadcrumbs (презла)']],
    [/ricotta/i, 'Ricotta', ['Urda (урда)', 'Cottage cheese, drained']]
  ];
  function flagsFor(ings) {
    var out = [];
    ings.forEach(function (g, i) {
      for (var j = 0; j < HARD.length; j++) if (HARD[j][0].test(g.name)) { out.push({ i: i, label: HARD[j][1], options: HARD[j][2] }); break; }
    });
    return out;
  }

  // ---------------------------------------------------------------- short recipe names
  var DISH = 'potato wedges|wedges|roast potatoes|potatoes|energy balls|protein balls|pancakes?|crepes?|crêpes?|waffles?|french toast|omelett?es?|frittata|shakshuka|granola|porridge|oatmeal|overnight oats|smoothie bowl|smoothie|cookies?|brownies?|blondies?|cheesecake|cupcakes?|muffins?|cakes?|tarts?|pies?|pudding|mousse|tiramisu|ice cream|donuts?|doughnuts?|cinnamon rolls?|rolls|buns|bread|loaf|focaccia|pizza|pasta|spaghetti|penne|fettuccine|tagliatelle|lasagn[ae]|risotto|noodles|ramen|curry|stew|soup|chili|salad|sandwich(?:es)?|wraps?|burritos?|tacos?|quesadillas?|burgers?|meatballs|dumplings|gyoza|fried rice|rice|bowl|skewers|kebabs?|wings|nuggets|fries|hummus|dip|salsa|guacamole|dressing|sauce|pesto|chicken|salmon|steak|shrimp|prawns|tofu|bites|bars|balls|toast|bagels?|scones?|biscuits?|pita|burek|gibanica|sarma|moussaka|fritters|galette|quiche|gnocchi|casserole|tray ?bake|traybake|empanadas?|croissants?|brioche|flatbread|tortillas?|chips|cutlets?|schnitzel|roast|pilaf|couscous|tabbouleh|falafel|shawarma|gyros?|souvlaki|jam|compote|lemonade|latte|cocktail';
  var FILLER = /\b(?:the\s+)?(?:very\s+)?(?:best(?:\s+ever)?|easiest|easy|quick(?:est)?|simple|super|so|really|healthy|homemade|home-made|delicious|amazing|perfect|ultimate|viral|famous|incredible|insanely|literally|tasty|yummy|my\s+favou?rite|favou?rite|you(?:'|’)?(?:ll)?\s+(?:need|have|want)\s+to\s+(?:try|make)|must[- ]try|recipe|how\s+to\s+make|let(?:'|’)?s\s+make|making|i\s+made|we\s+made|today|tonight|this\s+week|with\s+me|like\s+this|this\s+is|these\s+are|here(?:'|’)?s|try\s+this|so\s+good|oh\s+my|omg|wow|tiktok|instagram|reels?|video|in\s+\d+\s*(?:min\w*|minutes)|ready\s+in\s+.*$|only\s+\d+\s+ingredients?|\d+\s+ingredients?|high[- ]protein|low[- ]carb|gluten[- ]free|vegan|keto|budget|cheap|lazy|weeknight|meal\s+prep)\b/gi;
  var STOPW = /^(?:a|an|the|this|these|those|that|my|our|your|their|of|for|to|and|or|but|with|in|on|at|is|are|was|be|i|we|you|it|so|some|any|every|only|more|most|very|really|ever|life|make|made|making|bake|baked|cook|cooked|eat|ate|try|tried|need|needs|want|wants|have|has|had|get|got|love|loved|best|better|new|easy|quick|recipe|how|let's|lets|pov|when|if|what|why|who|all|just|ultimate|perfect)$/i;
  function titleCase(s) { return s.toLowerCase().replace(/(^|[\s(\-])(\p{L})/gu, function (m, a, b) { return a + b.toUpperCase(); }).replace(/\b(And|Or|With|Of|In|On|A|An|The)\b(?!$)/g, function (w, x, i) { return i ? w.toLowerCase() : w; }); }
  var JUNK = /^(?:pov|save|comment|follow|link|send|dm|part\s*\d|tag|share|recipe below|full recipe|ingredients?|instructions?|method|story ?time|wait for it|watch|this|here)\b/i;
  function cleanSeg(t) {
    return stripEmoji(String(t || '')).replace(/#[\p{L}\d_]+/gu, '').replace(/@[\w.]+/g, '').replace(/["“”«»*_~]/g, '')
      .replace(/\([^)]*\)/g, '').replace(FILLER, ' ').replace(/\b(?:honestly|actually|seriously|literally|truly|just|idea|ideas)\b/gi, ' ').replace(/(?<!\p{L})(?:рецепт\p{L}*|најдобр\p{L}*|лесн\p{L}*|брз\p{L}*|супер|вкусн\p{L}*)(?!\p{L})/giu, ' ')
      .replace(/[,;]+/g, ' ').replace(/\s+/g, ' ').trim();
  }
  function segments(t) { return String(t || '').split(/\s*(?:[|•–—:!?\n]|\.(?:\s|$))\s*/).map(function (x) { return x.trim(); }).filter(Boolean); }
  function dishPhrase(text) {
    var re = new RegExp("((?:[\\p{L}'’&-]+\\s+){0,3})(" + DISH + ")(?![\\p{L}])", 'iu'), m = String(text).match(re);
    if (!m) return '';
    var words = m[1].trim().split(/\s+/).filter(Boolean), keep = [];
    for (var i = words.length - 1; i >= 0; i--) { if (STOPW.test(words[i]) || /^\d/.test(words[i])) break; keep.unshift(words[i]); }
    var tail = String(text).slice(m.index + m[0].length).trim().split(/\s+/), dish = m[2];
    for (var j = 0; j < 2 && tail[j]; j++) { if (new RegExp('^(?:' + DISH + ')$', 'i').test(tail[j])) dish += ' ' + tail[j]; else break; }
    return (keep.join(' ') + ' ' + dish).trim();
  }
  function shortTitle(raw, text, ings) {
    var segs = segments(stripEmoji(raw)).concat(segments(String(text || '').split('\n').slice(0, 8).join('\n')));
    var t = '';
    for (var i = 0; i < segs.length && !t; i++) { var d = dishPhrase(cleanSeg(segs[i])); if (d) t = d; }
    if (!t) for (var j = 0; j < segs.length && !t; j++) { var c = cleanSeg(segs[j]); if (c && !JUNK.test(c) && c.split(' ').length <= 6 && !looksIngredient(segs[j])) t = c; }
    if (!t) {
      var keys = (ings || []).map(function (g) { return g.key; }).filter(function (k) { return k && !/salt|pepper|water|\boil|sugar|flour|\bbutter\b|egg|milk|baking/.test(k); });
      if (!keys.length) keys = (ings || []).map(function (g) { return g.key; }).filter(function (k) { return k && !/salt|pepper|water|\boil\b/.test(k); });
      t = keys.length ? keys.slice(0, 2).join(' and ') + ' ' + ({ Desserts: 'cake', Breakfast: 'breakfast', Snacks: 'bites' }[arguments[3]] || 'dish') : 'My recipe';
    }
    if (/[\u0400-\u04FF]/.test(t)) return cap(t.split(' ').slice(0, 5).join(' '));
    return titleCase(t.split(' ').slice(0, 6).join(' ')).replace(/\s+/g, ' ').trim();
  }

  // ---------------------------------------------------------------- building a recipe
  function buildRecipe(p) {
    var ings = (p.ingredients || []).map(parseIngredient).filter(function (x) { return x && x.name; });
    var steps = (p.steps || []).map(function (s) {
      var t = convertText(cleanLine(s)), act = actionOf(t);
      return { text: t, timer: timerOf(t), act: act ? act.a : null, actLabel: act ? act.label : '' };
    });
    var all = (p.title || '') + ' ' + ings.map(function (g) { return g.name; }).join(' ') + ' ' + steps.map(function (s) { return s.text; }).join(' ');
    var cat = CATS.indexOf(p.cat) >= 0 ? p.cat : category(p.title || '', all, p.catHint);
    var tm = String(p.title || '').match(/(\d+)\s*(?:min|minutes|мин)/i) || String(p.intro || '').match(/(?:ready in|takes|total(?: time)?:?)\s*(\d+)\s*min/i);
    var mins = p.minutes || (tm ? +tm[1] : null);
    var title = p.keepTitle ? cap(String(p.title).trim()) : shortTitle(p.title, p.fullText || p.intro || '', ings, category(p.title || '', (p.fullText || '') + ' ' + ings.map(function (g) { return g.name; }).join(' '), p.catHint));
    var tags = [];
    if (mins && mins <= 30) tags.push('Quick');
    if (!/chicken|beef|pork|lamb|fish|salmon|tuna|shrimp|bacon|ham|turkey|sausage|meat|месо|пилешк|риба/i.test(all)) tags.push('Vegetarian');
    if (/\b(bake|oven|roast|рерна)\b/i.test(all)) tags.push('Oven'); else if (/\b(pan|skillet|fry|sauté|stove|тава)\b/i.test(all)) tags.push('Stovetop');
    var converted = ings.filter(function (g) { return g.orig; }).length + steps.filter(function (s, i) { return s.text !== cleanLine(p.steps[i]); }).length;
    return {
      id: 'r' + Date.now().toString(36) + Math.random().toString(36).slice(2, 6),
      title: title.length > 48 ? title.slice(0, 46) + '…' : title, cat: cat, kind: kindOf(title, cat, all),
      minutes: mins || null, servings: p.servings || null, src: p.src || 'pasted text', url: p.url || '',
      image: p.image || null, tags: tags, ingredients: ings, steps: steps, notes: '', created: Date.now(), _converted: converted
    };
  }

  // ---------------------------------------------------------------- fetching
  var NATIVE = typeof window.Tastique !== 'undefined';
  var waits = {}, seq = 0;
  window.__nativeDone = function (id, status, body) { var w = waits[id]; if (w) { delete waits[id]; w(status, body); } };
  window.__readerDone = function (id, json) { var w = waits[id]; if (w) { delete waits[id]; w(json); } };
  function b64blob(b64, type) { var bin = atob(b64), a = new Uint8Array(bin.length); for (var i = 0; i < bin.length; i++) a[i] = bin.charCodeAt(i); return new Blob([a], { type: type || 'application/octet-stream' }); }
  function nget(url, type, headers) {
    return new Promise(function (res, rej) {
      var id = 'f' + (++seq);
      waits[id] = function (st, body) {
        if (st >= 200 && st < 400) res(type === 'blob' ? b64blob(body, 'image/jpeg') : body);
        else rej(new Error(st ? 'HTTP ' + st : 'network'));
      };
      window.Tastique.fetch(id, url, JSON.stringify(Object.assign({}, headers || {}, type === 'blob' ? { _binary: '1' } : {})));
    });
  }
  function readDom(url) {
    if (!NATIVE) return Promise.resolve(null);
    return new Promise(function (res) {
      var id = 'r' + (++seq);
      waits[id] = function (json) { try { res(json ? JSON.parse(json) : null); } catch (e) { res(null); } };
      window.Tastique.readPage(id, url);
    });
  }
  function get(url, type, headers) {
    if (NATIVE && !/^data:/.test(url)) return nget(url, type, headers);
    return new Promise(function (res, rej) {
      var x = new XMLHttpRequest();
      x.open('GET', url, true);
      if (type) x.responseType = type;
      x.timeout = 20000;
      x.onload = function () { if (x.status >= 200 && x.status < 400) res(type ? x.response : x.responseText); else rej(new Error('HTTP ' + x.status)); };
      x.onerror = function () { rej(new Error('network')); };
      x.ontimeout = function () { rej(new Error('timeout')); };
      x.send();
    });
  }
  function html(s) { return new DOMParser().parseFromString(s, 'text/html'); }
  function meta(doc, prop) { var m = doc.querySelector('meta[property="' + prop + '"],meta[name="' + prop + '"]'); return m ? m.getAttribute('content') || '' : ''; }
  function textWithBreaks(el) {
    el.querySelectorAll('br').forEach(function (b) { b.replaceWith('\n'); });
    el.querySelectorAll('p,div,li').forEach(function (b) { b.append('\n'); });
    return el.textContent;
  }
  function isoMin(s) { var m = String(s || '').match(/P(?:\d+D)?T?(?:(\d+)H)?(?:(\d+)M)?/); return m ? (+(m[1] || 0)) * 60 + (+(m[2] || 0)) : null; }
  function host(u) { try { return new URL(u).hostname.replace(/^www\.|^m\./, ''); } catch (e) { return ''; } }

  function fromJsonLd(doc) {
    var found = null;
    function visit(o) {
      if (!o || found) return;
      if (Array.isArray(o)) { o.forEach(visit); return; }
      if (typeof o !== 'object') return;
      var t = o['@type']; if (t === 'Recipe' || (Array.isArray(t) && t.indexOf('Recipe') >= 0)) { found = o; return; }
      if (o['@graph']) visit(o['@graph']);
      if (o.mainEntity) visit(o.mainEntity);
    }
    doc.querySelectorAll('script[type="application/ld+json"]').forEach(function (s) { try { visit(JSON.parse(s.textContent)); } catch (e) {} });
    if (!found) return null;
    var steps = [];
    (function walk(x) {
      if (!x) return;
      if (typeof x === 'string') { decode(x).split(/\n+/).forEach(function (p) { if (p.trim()) steps.push(p.trim()); }); return; }
      if (Array.isArray(x)) { x.forEach(walk); return; }
      if (x.itemListElement) { walk(x.itemListElement); return; }
      if (x.text) steps.push(decode(String(x.text)).replace(/<[^>]+>/g, '').trim());
    })(found.recipeInstructions);
    var img = found.image; if (Array.isArray(img)) img = img[0]; if (img && typeof img === 'object') img = img.url;
    var yieldv = Array.isArray(found.recipeYield) ? found.recipeYield[0] : found.recipeYield;
    return {
      title: decode(String(found.name || '')), ingredients: (found.recipeIngredient || found.ingredients || []).map(function (s) { return decode(String(s)).replace(/<[^>]+>/g, ''); }),
      steps: steps, catHint: [].concat(found.recipeCategory || []).join(' '), minutes: isoMin(found.totalTime) || isoMin(found.cookTime),
      servings: yieldv ? String(yieldv).match(/\d+/) && +String(yieldv).match(/\d+/)[0] : null, image: img || null
    };
  }
  function fromPageLists(doc) {
    var ings = [], steps = [], cur = null;
    doc.querySelectorAll('h1,h2,h3,h4,h5,strong,b,p,li').forEach(function (el) {
      var t = el.textContent.replace(/\s+/g, ' ').trim();
      if (/^(h\d|strong|b|p)$/i.test(el.tagName) && t.length < 40) {
        if (/ingredient|состојки/i.test(t)) { cur = 'i'; return; }
        if (/instruction|method|direction|preparation|steps|подготовка/i.test(t)) { cur = 's'; return; }
      }
      if (el.tagName === 'LI' && cur === 'i' && t.length < 120) ings.push(t);
      if (el.tagName === 'LI' && cur === 's') steps.push(t);
    });
    return ings.length >= 2 ? { ingredients: ings, steps: steps } : null;
  }

  function readInstagram(url) {
    var m = url.match(/instagram\.com\/(?:[^/]+\/)?(p|reel|reels|tv)\/([\w-]+)/i);
    if (!m) return Promise.reject(new Error('Not an Instagram post link'));
    var code = m[2];
    function api() {
      if (!NATIVE || !connected('Instagram')) return Promise.reject(new Error('x'));
      var A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_', mid = 0n;
      code.slice(0, 11).split('').forEach(function (c) { mid = mid * 64n + BigInt(A.indexOf(c)); });
      return get('https://www.instagram.com/api/v1/media/' + mid.toString() + '/info/', null,
        { 'X-IG-App-ID': '936619743392459', 'X-Requested-With': 'XMLHttpRequest', 'Referer': 'https://www.instagram.com/' }).then(function (s) {
        var it = JSON.parse(s).items[0], c = it.caption && it.caption.text;
        if (!c) throw new Error('x');
        var first = it.carousel_media ? it.carousel_media[it.carousel_media.length - 1] : it;
        var iv = first.image_versions2 || it.image_versions2, vv = first.video_versions || it.video_versions;
        return { text: c, image: iv && iv.candidates[0] && iv.candidates[0].url, video: vv && vv[0] && vv[0].url, src: 'Instagram', url: url, part: 'post caption' };
      });
    }
    return api().catch(function () { return get('https://www.instagram.com/p/' + code + '/embed/captioned/').then(function (s) {
      var d = html(s), cap = d.querySelector('.Caption'), text = '';
      if (cap) {
        cap.querySelectorAll('.CaptionUsername,.CaptionComments').forEach(function (e) { e.remove(); });
        text = textWithBreaks(cap);
      }
      if (!text) {
        var j = s.match(/"caption"\s*:\s*\{[^{}]*?"text"\s*:\s*"((?:[^"\\]|\\.)*)"/) || s.match(/edge_media_to_caption[^\]]*?"text"\s*:\s*"((?:[^"\\]|\\.)*)"/);
        if (j) try { text = JSON.parse('"' + j[1] + '"'); } catch (e) {}
      }
      var imgEl = d.querySelector('img.EmbeddedMediaImage');
      var img = imgEl ? imgEl.getAttribute('src') : null;
      var vm = s.match(/"video_url"\s*:\s*"((?:[^"\\]|\\.)*)"/), video = null;
      if (vm) try { video = JSON.parse('"' + vm[1] + '"'); } catch (e) {}
      if (!text) throw new Error('caption');
      return { text: text, image: img, video: video, src: 'Instagram', url: url, part: 'post caption' };
    }); }).catch(function () {
      return readDom('https://www.instagram.com/p/' + code + '/').then(function (d) {
        var t = bestBlock(d), raw = { text: t, image: d && d.image || null, video: d && /^https?:/.test(d.video || '') ? d.video : null, src: 'Instagram', url: url, part: 'post caption' };
        if (!t || !finishable(raw)) {
          if (!connected('Instagram')) { var e = new Error('login'); e.login = 'Instagram'; throw e; }
          if (!t) throw new Error('x');
        }
        return raw;
      });
    });
  }
  function readTikTok(url) {
    return get('https://www.tiktok.com/oembed?url=' + encodeURIComponent(url)).then(function (s) {
      var j = JSON.parse(s);
      var raw = { text: j.title || '', image: j.thumbnail_url || null, src: 'TikTok', url: url, part: 'video description' };
      return readDom(url).then(function (d) { if (d && /^https?:/.test(d.video || '')) raw.video = d.video; return raw; }, function () { return raw; });
    });
  }
  function readYouTube(url) {
    return get(url).then(function (s) {
      var d = html(s), m = s.match(/"shortDescription":"((?:[^"\\]|\\.)*)"/), text = '';
      if (m) try { text = JSON.parse('"' + m[1] + '"'); } catch (e) {}
      var title = meta(d, 'og:title') || (d.title || '').replace(/ - YouTube$/, '');
      var vid = (url.match(/(?:v=|youtu\.be\/|shorts\/)([\w-]{11})/) || [])[1];
      return { text: (title ? title + '\n' : '') + (text || meta(d, 'og:description')), image: vid ? 'https://i.ytimg.com/vi/' + vid + '/maxresdefault.jpg' : meta(d, 'og:image') || null, fallbackImage: meta(d, 'og:image'), src: 'YouTube', url: url, part: 'video description', titleHint: title };
    });
  }
  function readPage(url) {
    return get(url).then(function (s) {
      var d = html(s), site = meta(d, 'og:site_name') || host(url);
      var ld = fromJsonLd(d);
      if (ld && ld.ingredients.length) return Object.assign(ld, { src: site, url: url, part: 'recipe page', structured: true, image: ld.image || meta(d, 'og:image') });
      var lists = fromPageLists(d);
      var title = meta(d, 'og:title') || d.title || '';
      if (lists) return { title: title, ingredients: lists.ingredients, steps: lists.steps, src: site, url: url, part: 'recipe page', structured: true, image: meta(d, 'og:image') || null };
      var desc = meta(d, 'og:description') || meta(d, 'description');
      return { text: title + '\n' + desc, image: meta(d, 'og:image') || null, src: site, url: url, part: 'page' };
    });
  }
  function readSeen(url, src) {
    return readDom(url).then(function (d) {
      if (!d) throw new Error('x');
      var site = src || d.site || host(url);
      if (d.ld && d.ld.length) {
        var doc = html('<html><head>' + d.ld.map(function (j) { return '<script type="application/ld+json">' + j.replace(/</g, '\\u003c') + '<\/script>'; }).join('') + '</head></html>');
        var ld = fromJsonLd(doc);
        if (ld && ld.ingredients.length) return Object.assign(ld, { src: site, url: url, part: 'recipe page', structured: true, image: ld.image || d.image });
      }
      var t = bestBlock(d);
      if (!t) throw new Error('x');
      return { text: (d.ogTitle && t.indexOf(d.ogTitle) < 0 && d.ogTitle.length < 80 ? d.ogTitle + '\n' : '') + t, image: d.image || null, src: site, url: url, part: /facebook/.test(url) ? 'post' : 'page' };
    });
  }

  /* Find a video "play" button in the middle of a cover picture (a bright ring or triangle) and paint it out
     with the colours around it. */
  function removePlayButton(cv) {
    var W = cv.width, H = cv.height, x = cv.getContext('2d'), img = x.getImageData(0, 0, W, H), d = img.data;
    var cx = W / 2, cy = H / 2, R = Math.min(W, H) * 0.17, inW = 0, inN = 0, ouW = 0, ouN = 0, px, py, k;
    function white(k) { var mx = Math.max(d[k], d[k + 1], d[k + 2]), mn = Math.min(d[k], d[k + 1], d[k + 2]); return mn > 205 && mx - mn < 34; }
    for (py = Math.floor(cy - R * 1.7); py < cy + R * 1.7; py++) for (px = Math.floor(cx - R * 1.7); px < cx + R * 1.7; px++) {
      if (px < 0 || py < 0 || px >= W || py >= H) continue;
      var r = Math.hypot(px - cx, py - cy); k = (py * W + px) * 4;
      if (r < R) { inN++; if (white(k)) inW++; } else if (r < R * 1.7) { ouN++; if (white(k)) ouW++; }
    }
    var fin = inW / Math.max(1, inN), fout = ouW / Math.max(1, ouN);
    if (!(fin > 0.05 && fin > fout * 3 + 0.02)) return false;
    // hole: the whole button disc, a little bigger than the white marks
    var Rm = R * 1.08, x0 = Math.max(0, Math.floor(cx - Rm - 2)), x1 = Math.min(W - 1, Math.ceil(cx + Rm + 2)), y0 = Math.max(0, Math.floor(cy - Rm - 2)), y1 = Math.min(H - 1, Math.ceil(cy + Rm + 2));
    var bw = x1 - x0 + 1, bh = y1 - y0 + 1, known = new Uint8Array(bw * bh), col = new Float32Array(bw * bh * 3);
    for (py = y0; py <= y1; py++) for (px = x0; px <= x1; px++) {
      var j = (py - y0) * bw + (px - x0); k = (py * W + px) * 4;
      col[j * 3] = d[k]; col[j * 3 + 1] = d[k + 1]; col[j * 3 + 2] = d[k + 2];
      known[j] = Math.hypot(px - cx, py - cy) >= Rm ? 1 : 0;
    }
    // fill from the edge inwards, then smooth
    for (var pass = 0; pass < bw; pass++) {
      var changed = 0, next = known.slice();
      for (py = 1; py < bh - 1; py++) for (px = 1; px < bw - 1; px++) {
        var j2 = py * bw + px; if (known[j2]) continue;
        var sr = 0, sg = 0, sb = 0, n = 0;
        for (var dy = -1; dy <= 1; dy++) for (var dx = -1; dx <= 1; dx++) { var q = j2 + dy * bw + dx; if (known[q]) { sr += col[q * 3]; sg += col[q * 3 + 1]; sb += col[q * 3 + 2]; n++; } }
        if (n) { col[j2 * 3] = sr / n; col[j2 * 3 + 1] = sg / n; col[j2 * 3 + 2] = sb / n; next[j2] = 1; changed++; }
      }
      known = next; if (!changed) break;
    }
    for (var it = 0; it < 90; it++) for (py = 1; py < bh - 1; py++) for (px = 1; px < bw - 1; px++) {
      var gx = px + x0, gy = py + y0; if (Math.hypot(gx - cx, gy - cy) >= Rm) continue;
      var j3 = py * bw + px;
      for (var c = 0; c < 3; c++) col[j3 * 3 + c] = (col[(j3 - 1) * 3 + c] + col[(j3 + 1) * 3 + c] + col[(j3 - bw) * 3 + c] + col[(j3 + bw) * 3 + c]) / 4;
    }
    var seed = 11; function rnd() { seed = (seed * 16807) % 2147483647; return seed / 2147483647; }
    for (py = y0; py <= y1; py++) for (px = x0; px <= x1; px++) {
      var rr = Math.hypot(px - cx, py - cy); if (rr >= Rm + 1) continue;
      var j4 = (py - y0) * bw + (px - x0), a = Math.min(1, (Rm + 1 - rr) / 3), nz = (rnd() - 0.5) * 8; k = (py * W + px) * 4;
      for (var c2 = 0; c2 < 3; c2++) d[k + c2] = d[k + c2] * (1 - a) + (col[j4 * 3 + c2] + nz) * a;
    }
    x.putImageData(img, 0, 0);
    return true;
  }
  function blobOf(src) { return /^data:/.test(src) ? fetch(src).then(function (r) { return r.blob(); }) : get(src, 'blob'); }
  function smallImage(src) {
    if (!src) return Promise.resolve(null);
    return blobOf(src).then(function (b) { return createImageBitmap(b); }).then(function (bmp) {
      var w = Math.min(640, bmp.width), h = Math.round(bmp.height * w / bmp.width);
      var c = document.createElement('canvas'); c.width = w; c.height = h;
      c.getContext('2d').drawImage(bmp, 0, 0, w, h);
      try { removePlayButton(c); } catch (e) {}
      return c.toDataURL('image/jpeg', 0.8);
    }).catch(function () { return null; });
  }
  /* A frame near the end of a video, where the finished dish usually is. Needs the phone app. */
  function videoFrame(url) {
    if (!NATIVE || !url || !window.Tastique.videoFrame) return Promise.resolve(null);
    return new Promise(function (res) {
      var id = 'v' + (++seq);
      waits[id] = function (st, body) { res(st === 200 && body ? 'data:image/jpeg;base64,' + body : null); };
      window.Tastique.videoFrame(id, url);
    });
  }
  function pictureFor(raw) {
    return videoFrame(raw.video).then(function (frame) { return smallImage(frame || raw.image); });
  }

  function findUrl(s) { var m = String(s || '').match(/https?:\/\/[^\s"'<>]+/); return m ? m[0].replace(/[).,]+$/, '') : null; }
  function srcName(url) {
    var h = host(url);
    if (/instagram/.test(h)) return 'Instagram'; if (/tiktok/.test(h)) return 'TikTok'; if (/youtu/.test(h)) return 'YouTube';
    if (/facebook|fb\.watch/.test(h)) return 'Facebook'; if (/pinterest|pin\.it/.test(h)) return 'Pinterest';
    return h || 'website';
  }

  function finishable(raw) {
    if (!raw) return false;
    if (raw.structured) return raw.ingredients && raw.ingredients.length >= 2;
    return parseText(raw.text || '').ingredients.length >= 2;
  }
  function finish(raw) {
    var p;
    if (raw.structured) p = raw;
    else {
      var t = parseText(raw.text || '');
      p = { title: t.title || raw.titleHint || '', ingredients: t.ingredients, steps: t.steps, intro: t.intro, fullText: raw.text };
    }
    if (!p.ingredients || p.ingredients.length < 2) {
      var e = new Error('noRecipe'); e.src = raw.src; throw e;
    }
    p.src = raw.src; p.url = raw.url; p.catHint = p.catHint || ''; p.minutes = p.minutes || null;
    return Promise.resolve(null).then(function (img) {
      p.image = img;
      var r = buildRecipe(p);
      return { recipe: r, flags: flagsFor(r.ingredients), part: raw.part || 'text' };
    });
  }

  var ACCOUNTS = [
    { id: 'Instagram', login: 'https://www.instagram.com/accounts/login/', check: 'https://www.instagram.com/', cookie: 'sessionid=', domain: '.instagram.com', note: 'Read posts and reels from accounts you can see' },
    { id: 'Facebook', login: 'https://m.facebook.com/login/', check: 'https://www.facebook.com/', cookie: 'c_user=', domain: '.facebook.com', note: 'Read posts and videos shared on Facebook' },
    { id: 'TikTok', login: 'https://www.tiktok.com/login', check: 'https://www.tiktok.com/', cookie: 'sessionid=', domain: '.tiktok.com', note: 'Most TikToks work without logging in' }
  ];
  function account(id) { return ACCOUNTS.filter(function (a) { return a.id === id; })[0]; }
  function connected(id) { var a = account(id); try { return NATIVE && a && window.Tastique.cookies(a.check).indexOf(a.cookie) >= 0; } catch (e) { return false; } }
  window.__loginClosed = function (svc) { if (RB.onLogin) { var f = RB.onLogin; RB.onLogin = null; f(svc); } rerender(); };

  // best text block from a page a person would see: the one that looks most like a recipe
  function bestBlock(d) {
    if (!d) return '';
    var cands = (d.blocks || []).slice();
    var q = (d.ogTitle || '').match(/["“](.+)["”]/s); if (q) cands.push(q[1]);
    q = (d.ogDesc || '').match(/:\s*["“](.+)["”]/s); if (q) cands.push(q[1]); else if (d.ogDesc) cands.push(d.ogDesc);
    var best = '', bs = -1;
    cands.forEach(function (t) {
      var lines = t.split('\n'), sc = 0;
      lines.forEach(function (l) { l = l.trim(); if (looksIngredient(l)) sc += 2; else if (/^(?:step\s*)?\d+[.)]\s/i.test(l)) sc += 1; if (ING_H.test(l.replace(/[:\-–]+$/, ''))) sc += 3; });
      sc += Math.min(t.length, 3000) / 3000;
      if (sc > bs) { bs = sc; best = t; }
    });
    return best;
  }

  var RB = window.RB = {
    NATIVE: NATIVE, ACCOUNTS: ACCOUNTS, connected: connected,
    connect: function (id, after) { var a = account(id); if (!a || !NATIVE) return; RB.onLogin = after || null; window.Tastique.openLogin(a.id, a.login); },
    disconnect: function (id) { var a = account(id); if (a && NATIVE) window.Tastique.logout(a.check, a.domain); rerender(); },
    CATS: CATS,
    db: db, save: save,
    recipes: function () { return db.recipes; },
    get: function (id) { return db.recipes.filter(function (r) { return r.id === id; })[0] || null; },
    current: function () { return RB.get(db.current) || null; },
    open: function (id) { db.current = id; save(); },
    pending: null,
    importUrl: function (input) {
      var url = findUrl(input);
      if (!url) return Promise.reject(new Error('notLink'));
      var src = srcName(url), h = host(url), job;
      if (/instagram/.test(h)) job = readInstagram(url);
      else if (/tiktok/.test(h)) job = readTikTok(url).catch(function () { return readPage(url); }).catch(function () { return readSeen(url, 'TikTok'); });
      else if (/youtu/.test(h)) job = readYouTube(url);
      else if (/facebook|fb\.watch/.test(h)) job = readSeen(url, 'Facebook').then(function (r) { if (!finishable(r)) throw new Error('x'); return r; })
        .catch(function () { var e = new Error('login'); e.login = connected('Facebook') ? null : 'Facebook'; if (!e.login) e.message = 'Facebook didn’t show this post.'; throw e; });
      else job = readPage(url).then(function (r) { if (!finishable(r)) throw new Error('x'); return r; }).catch(function () { return readSeen(url); });
      return job.catch(function (e) {
        if (e && e.login) { var l = new Error('login'); l.login = e.login; l.src = src; throw l; }
        var err = new Error('Couldn’t open this ' + (src === h ? 'page' : src + ' link') + '.');
        err.src = src; throw err;
      }).then(finish).then(function (res) { RB.pending = res; return res; });
    },
    importManual: function (f) {
      var ingL = f.ingredients.split('\n').map(function (l) { return l.trim(); }).filter(Boolean);
      var stepL = f.steps.split('\n').map(function (l) { return stripNum(l.trim()); }).filter(Boolean);
      // a whole recipe pasted into the ingredients box: split it here
      if (!stepL.length || ingL.some(function (l) { return ING_H.test(l.replace(/[:\-–]+\s*$/, '')) || STEP_H.test(l.replace(/[:\-–]+\s*$/, '')); })) {
        var sp = parseText('Recipe\n' + f.ingredients);
        if (sp.ingredients.length && sp.steps.length) { ingL = sp.ingredients; stepL = stepL.concat(sp.steps); }
      }
      var raw = { structured: true, keepTitle: true, title: f.title, cat: f.cat || null, minutes: f.minutes || null,
        ingredients: ingL, steps: stepL,
        src: 'my own recipe', url: '', image: f.image || null, part: 'your own recipe' };
      if (!raw.ingredients.length) return Promise.reject(new Error('Add at least one ingredient.'));
      return Promise.resolve().then(function () {
        var p = Object.assign({}, raw);
        return smallImage(raw.image).then(function (img) {
          p.image = img; var r = buildRecipe(p);
          if (!p.cat) r.cat = r.cat; else r.cat = p.cat;
          return { recipe: r, flags: flagsFor(r.ingredients), part: 'your own recipe' };
        });
      }).then(function (res) { RB.pending = res; return res; });
    },
    theme: function () { try { return localStorage.getItem('tastique.theme') || 'light'; } catch (e) { return 'light'; } },
    setTheme: function (v) { try { localStorage.setItem('tastique.theme', v); } catch (e) {} applyTheme(); },
    // ---- updates: the newest version is described in version.json on GitHub
    UPDATE_URL: 'https://raw.githubusercontent.com/naumovskimm-stack/Tastique/main/version.json',
    appVersion: function () { try { return NATIVE && window.Tastique.version ? window.Tastique.version() : ''; } catch (e) { return ''; } },
    appVersionCode: function () { try { return NATIVE && window.Tastique.versionCode ? window.Tastique.versionCode() : 0; } catch (e) { return 0; } },
    checkUpdate: function () {
      var url = RB.UPDATE_URL + '?t=' + Date.now();
      var get = NATIVE ? nget(url) : fetch(url, { cache: 'no-store' }).then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.text(); });
      return get.then(function (txt) {
        var v = JSON.parse(txt);
        return { newer: +v.versionCode > RB.appVersionCode(), name: String(v.versionName || ''), code: +v.versionCode, apk: String(v.apk || ''), notes: String(v.notes || '') };
      });
    },
    installUpdate: function (apkUrl, onProgress) {
      return new Promise(function (res, rej) {
        if (!NATIVE || !window.Tastique.installUpdate) { rej(new Error('Updates install only in the phone app.')); return; }
        var id = 'u' + (++seq);
        window.__updateProgress = function (i, pct) { if (i === id && onProgress) onProgress(pct); };
        var done = function (st, body) {
          if (st === 202) { if (onProgress) onProgress('permission'); waits[id] = done; return; }
          if (st >= 200 && st < 300) res(body); else rej(new Error(body || 'Download failed.'));
        };
        waits[id] = done;
        window.Tastique.installUpdate(id, apkUrl);
      });
    },
    shareText: function (t) { if (NATIVE) window.Tastique.shareText(t); else if (navigator.share) navigator.share({ text: t }); },
    importText: function (text, name) {
      return Promise.resolve().then(function () { return finish({ text: text, src: 'pasted text', url: '', part: 'pasted text' }); })
        .then(function (res) { if (name && String(name).trim()) res.recipe.title = cap(String(name).trim()); RB.pending = res; return res; });
    },
    // split a whole pasted recipe into name, ingredients and steps (for the Write screen)
    splitRecipe: function (text) {
      var p = parseText(text);
      return { title: p.title, ingredients: p.ingredients.map(stripNum), steps: p.steps };
    },
    rename: function (r, name) { name = String(name || '').trim(); if (!name) return false; r.title = cap(name); save(); return true; },
    applySub: function (flagIndex, choice) {
      var p = RB.pending; if (!p || !p.flags[flagIndex]) return;
      var f = p.flags[flagIndex], g = p.recipe.ingredients[f.i];
      if (choice) {
        var oldKey = g.key, newName = String(choice).trim();
        g.subNote = 'in place of ' + g.name.toLowerCase(); g.name = cap(newName); g.key = coreName(newName.split(/,| with /)[0]);
        // the steps should talk about what you're really using
        var word = (oldKey || '').trim();
        if (word && word.length > 2 && p.recipe.steps) {
          var re = new RegExp('(^|[^\\p{L}])(' + word.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')(?![\\p{L}])', 'giu');
          var lower = g.key.toLowerCase();
          p.recipe.steps.forEach(function (st) { if (st && st.text) st.text = st.text.replace(re, function (m, pre) { return pre + lower; }); });
        }
      }
    },
    commit: function () {
      if (!RB.pending) return RB.current();  // a second tap on Save
      var r = RB.pending.recipe; delete r._converted;
      if (!db.recipes.some(function (x) { return x.id === r.id; })) db.recipes.unshift(r); db.current = r.id; RB.pending = null; save(); return r;
    },
    update: function (r) { save(); rerender(); },
    remove: function (id) {
      db.recipes = db.recipes.filter(function (r) { return r.id !== id; });
      db.shop.items = db.shop.items.filter(function (x) { return x.rid !== id; });
      if (db.current === id) db.current = null; save();
    },
    // shopping list: single ingredients
    onList: function (r, i) { return db.shop.items.some(function (x) { return x.rid === r.id && x.i === i; }); },
    toggleItem: function (r, i) {
      var at = -1; db.shop.items.forEach(function (x, k) { if (x.rid === r.id && x.i === i) at = k; });
      if (at >= 0) db.shop.items.splice(at, 1); else db.shop.items.push(shopItem(r, i));
      save();
    },
    addAll: function (r, on) {
      db.shop.items = db.shop.items.filter(function (x) { return x.rid !== r.id; });
      if (on) r.ingredients.forEach(function (g, i) { db.shop.items.push(shopItem(r, i)); });
      save();
    },
    removeItems: function (key) { db.shop.items = db.shop.items.filter(function (x) { return x.key !== key; }); delete db.shop.done[key]; save(); },
    coreName: coreName, parseText: parseText, parseIngredient: parseIngredient, convertText: convertText, buildRecipe: buildRecipe, finish: finish,
    exportJson: function () { return JSON.stringify({ recipes: db.recipes }); },
    importJson: function (s) {
      var j = JSON.parse(s); if (!j || !Array.isArray(j.recipes)) throw new Error('bad');
      var ids = {}; db.recipes.forEach(function (r) { ids[r.id] = 1; });
      var good = j.recipes.filter(function (r) { return r && r.id && typeof r.title === 'string' && Array.isArray(r.ingredients) && Array.isArray(r.steps); });
      if (j.recipes.length && !good.length) throw new Error('bad');
      var added = 0;
      good.forEach(function (r) { if (!ids[r.id]) { if (RB.CATS.indexOf(r.cat) < 0) r.cat = 'Dinner'; if (!Array.isArray(r.tags)) r.tags = []; db.recipes.push(r); ids[r.id] = 1; added++; } });
      save(); rerender(); return added;
    }
  };
})();
