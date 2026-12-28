/* Scène réaliste : une suite d'images calculées dans Blender, avancée par le scroll.
   Pour passer à la qualité finale : remplacer les fichiers de img/film/ (1600 px), img/film-m/ (1000 px, téléphones) et img/film-hd/ (2880 px, affichés à l'arrêt), puis augmenter V. */
window.MSHeroScene = (function () {
  var COUNT = 161;
  var V = 1;   // à augmenter quand les images changent, pour ne pas garder les anciennes en mémoire
  var IMG = (document.currentScript && document.currentScript.src || '').replace(/js\/[^/]*$/, '') + 'img/';
  var PHONE = Math.min(screen.width, screen.height) < 600;
  var BASE = IMG + (PHONE ? 'film-m/' : 'film/');   // images plus légères sur téléphone
  // Dès que le scroll s'arrête, l'image affichée est remplacée par sa version haute définition
  var HD = 'film-hd/', HD_WAIT = 130;
  var BG = '7,9,13';
  // Sur téléphone l'image est rognée : [avancement, point horizontal au centre, zoom]
  var FOCUS = [[0, 0.5, 1.3], [0.175, 0.5, 1.3], [0.246, 0.47, 1.5], [0.35, 0.47, 1.5], [0.46, 0.5, 1.5], [0.512, 0.5, 1.5], [0.56, 0.53, 1.3], [0.632, 0.53, 1.3], [0.675, 0.46, 1.55], [0.722, 0.46, 1.55], [0.85, 0.42, 1.35], [1, 0.3, 1.35]];

  function url(i, hd) { return (hd ? IMG + HD : BASE) + ('000' + i).slice(-4) + '.webp?v=' + V; }
  function clamp(x) { return x < 0 ? 0 : x > 1 ? 1 : x; }
  function focusAt(p) {
    for (var i = 1; i < FOCUS.length; i++) if (p <= FOCUS[i][0]) {
      var a = FOCUS[i - 1], b = FOCUS[i], t = (p - a[0]) / (b[0] - a[0]);
      t = t * t * (3 - 2 * t);
      return { x: a[1] + (b[1] - a[1]) * t, zoom: a[2] + (b[2] - a[2]) * t };
    }
    return { x: 0.5, zoom: 1.35 };
  }

  // Silhouettes de la voiture (blender/film-masque.py), seulement pour les images où un texte bouge
  var MASKS = [[0, 42], [120, 140]];
  function hasMask(i) { return MASKS.some(function (m) { return i >= m[0] && i <= m[1]; }); }

  // Voile qui garde les titres lisibles ; dessiné ici pour être identique sur le fond et sur la voiture
  function veil(c, w, h) {
    var g = c.createLinearGradient(0, 0, 0, h);
    g.addColorStop(0, 'rgba(' + BG + ',.72)'); g.addColorStop(0.26, 'rgba(' + BG + ',.35)'); g.addColorStop(0.46, 'rgba(' + BG + ',0)');
    g.addColorStop(0.86, 'rgba(' + BG + ',0)'); g.addColorStop(1, 'rgba(' + BG + ',1)');
    c.fillStyle = g; c.fillRect(0, 0, w, h);
    c.save();
    c.translate(w * 0.15, h * 0.23); c.scale(w * 0.36, h * 0.24);
    g = c.createRadialGradient(0, 0, 0, 0, 0, 1);
    g.addColorStop(0, 'rgba(' + BG + ',.94)'); g.addColorStop(0.45, 'rgba(' + BG + ',.94)'); g.addColorStop(1, 'rgba(' + BG + ',0)');
    c.fillStyle = g; c.fillRect(-1, -1, 2, 2);
    c.restore();
  }

  // Enseigne du garage sur le mur : [x, y, échelle] pour chaque image (0 à 1), suivi de la caméra
  var SIGN = [[0.61531,0.27778,1.0],[0.61531,0.27778,1.0],[0.61531,0.27778,1.0],[0.61531,0.27778,1.0],[0.61531,0.27778,1.0],[0.61531,0.27778,1.0],[0.61531,0.27778,1.0],[0.61531,0.27778,1.0],[0.61531,0.27778,1.0],[0.61531,0.27778,1.0],[0.61531,0.27778,1.0],[0.61531,0.27778,1.0],[0.61531,0.27778,1.0],[0.61531,0.27778,1.0],[0.61531,0.27778,1.0],[0.61531,0.27778,1.0],[0.61531,0.27778,1.0],[0.61531,0.27778,1.0],[0.61531,0.27778,1.0],[0.61531,0.27778,1.0],[0.61531,0.27778,1.0],[0.61531,0.27778,1.0],[0.61531,0.27778,1.0],[0.61531,0.27778,1.0],[0.61531,0.27778,1.0],[0.61531,0.27778,1.0],[0.61531,0.27778,1.0],[0.61515,0.27797,0.9991],[0.61534,0.27783,1.0004],[0.61732,0.27532,1.0104],[0.62258,0.2681,1.0356],[0.63112,0.25649,1.0767],[0.64269,0.24138,1.1301],[0.65679,0.22338,1.1932],[0.67287,0.20283,1.2638],[0.68966,0.18102,1.3425],[0.70638,0.15875,1.4165],[0.72148,0.13778,1.4803],[0.73302,0.1213,1.5284],[0.73892,0.11308,1.5562],[0.74035,0.11156,1.5616],[0.74013,0.11194,1.5616],[0.74023,0.1114,1.5654],[0.74034,0.11102,1.5681],[0.74026,0.11121,1.5674],[0.74047,0.11083,1.5674],[0.74078,0.11029,1.5674],[0.74094,0.11,1.5674],[0.7411,0.10971,1.5674],[0.74137,0.10927,1.5667],[0.7417,0.10851,1.5694],[0.74179,0.10806,1.5732],[0.7419,0.10768,1.5759],[0.74182,0.10787,1.5752],[0.74204,0.10749,1.5752],[0.74229,0.10686,1.5752],[0.74247,0.10648,1.5759],[0.74329,0.1083,1.5739],[0.74599,0.11151,1.5687],[0.75052,0.11687,1.5582],[0.75633,0.12337,1.5452],[0.7631,0.13125,1.5272],[0.77065,0.13949,1.5056],[0.77836,0.14894,1.4849],[0.78596,0.15884,1.4662],[0.79349,0.1681,1.4467],[0.80094,0.17714,1.4244],[0.80768,0.18563,1.4025],[0.81357,0.19357,1.3838],[0.8187,0.2006,1.3658],[0.82315,0.20713,1.3489],[0.82651,0.21222,1.3348],[0.8288,0.21541,1.3258],[0.82987,0.21751,1.3237],[0.83011,0.2186,1.3252],[0.83,0.21903,1.3281],[0.83,0.21889,1.3275],[0.83,0.21889,1.3275],[0.83,0.21889,1.3275],[0.83,0.21889,1.3275],[0.83,0.21894,1.3281],[0.83155,0.21837,1.3275],[0.82879,0.21881,1.3219],[0.81056,0.22297,1.2975],[0.77159,0.23241,1.2497],[0.72063,0.24397,1.1877],[0.66941,0.25524,1.1263],[0.62492,0.265,1.0715],[0.59149,0.27254,1.0276],[0.573,0.27662,1.0052],[0.56743,0.27783,1.0001],[0.5678,0.27787,1.0023],[0.56812,0.27778,1.0023],[0.56812,0.27778,1.0023],[0.56812,0.27778,1.0023],[0.56812,0.27778,1.0023],[0.56812,0.27778,1.0023],[0.56812,0.27778,1.0023],[0.56812,0.27778,1.0023],[0.56812,0.27778,1.0023],[0.56754,0.27821,1.0014],[0.56804,0.27778,1.0014],[0.57594,0.27225,1.0147],[0.59656,0.25759,1.0538],[0.62998,0.23379,1.1144],[0.67162,0.20416,1.1835],[0.71474,0.17389,1.2569],[0.74748,0.1511,1.3181],[0.76222,0.14094,1.3485],[0.76399,0.13975,1.3517],[0.76281,0.14056,1.3494],[0.76281,0.14056,1.3494],[0.76281,0.14056,1.3494],[0.76281,0.14056,1.3494],[0.76281,0.14056,1.3494],[0.76284,0.14013,1.3506],[0.76289,0.14113,1.3477],[0.76226,0.14541,1.337],[0.76079,0.15403,1.3147],[0.75878,0.16537,1.2835],[0.75643,0.17903,1.2445],[0.75362,0.19444,1.2004],[0.75007,0.21092,1.1539],[0.7461,0.22816,1.1058],[0.74193,0.24503,1.0571],[0.7376,0.26144,1.0111],[0.733,0.27727,0.9664],[0.72841,0.29263,0.9219],[0.72396,0.30587,0.8795],[0.71948,0.3177,0.8432],[0.71529,0.32865,0.811],[0.71154,0.33824,0.7809],[0.70813,0.34575,0.7552],[0.70537,0.35143,0.7362],[0.70338,0.35584,0.7233],[0.70227,0.35865,0.7147],[0.70185,0.36,0.7102],[0.70185,0.3601,0.7099],[0.70188,0.36,0.7102],[0.70188,0.36,0.7102],[0.70188,0.36,0.7102],[0.70188,0.36,0.7102],[0.70188,0.36,0.7102],[0.70188,0.36,0.7102],[0.70188,0.36,0.7102],[0.70188,0.36,0.7102],[0.70188,0.36,0.7102],[0.70188,0.36,0.7102],[0.70188,0.36,0.7102],[0.70188,0.36,0.7102],[0.70188,0.36,0.7102],[0.70188,0.36,0.7102],[0.70188,0.36,0.7102],[0.70188,0.36,0.7102],[0.70188,0.36,0.7102],[0.70188,0.36,0.7102],[0.70188,0.36,0.7102],[0.70188,0.36,0.7102],[0.70188,0.36,0.7102],[0.70188,0.36,0.7102],[0.70188,0.36,0.7102]];
  var signImg = new Image(), signSharp = null, signSoft = null, redraws = [];
  signImg.onload = function () {
    // logo ajusté dans 285 x 72 (repère 1600 px), avec un halo bleu
    var k = Math.min(285 / signImg.width, 72 / signImg.height), w = signImg.width * k, h = signImg.height * k, m = 40, q = 3;
    var c = signSharp = document.createElement('canvas'); c.width = (w + 2 * m) * q; c.height = (h + 2 * m) * q; c.w = w + 2 * m; c.h = h + 2 * m; c.m = m;
    var x = c.getContext('2d'); x.scale(q, q);
    x.shadowColor = 'rgba(70,140,255,.95)'; x.shadowBlur = 22 * q; x.globalAlpha = .9; x.drawImage(signImg, m, m, w, h);
    x.shadowBlur = 7 * q; x.drawImage(signImg, m, m, w, h);
    x.shadowBlur = 0; x.globalAlpha = 1; x.drawImage(signImg, m, m, w, h);
    // version floue pour les gros plans, quand la mise au point est sur la voiture
    var f = signSoft = document.createElement('canvas'); f.width = Math.round(c.w / 2.2); f.height = Math.round(c.h / 2.2);
    f.getContext('2d').drawImage(c, 0, 0, f.width, f.height);
    redraws.forEach(function (fn) { fn(); });
  };
  if (window.MSH_SIGN) signImg.src = window.MSH_SIGN;
  function drawSign(c, i, x, y, iw) {
    if (!signSharp || !SIGN[i]) return;
    var p = SIGN[i], k = iw / 1600, s = p[2] * k, ih = iw * 9 / 16;
    var w = signSharp.w * s, h = signSharp.h * s, X = x + p[0] * iw - (184 + signSharp.m) * s, Y = y + p[1] * ih + 18 * s - h + signSharp.m * s;
    var soft = Math.max(0, Math.min(1, (p[2] - 1.1) / .3));
    c.save(); c.globalCompositeOperation = 'lighter';
    if (soft < 1) { c.globalAlpha = .95 * (1 - soft); c.drawImage(signSharp, X, Y, w, h); }
    if (soft > 0) { c.globalAlpha = .7 * soft; c.drawImage(signSoft, X, Y, w, h); }
    c.restore();
  }

  // front : boîte placée devant les textes, où l'on redessine la voiture seule
  function create(box, live, front) {
    var canvas = document.createElement('canvas'), ctx = canvas.getContext('2d');
    var frames = [], ready = [], state = null, w = 0, h = 0, dpr = 1;
    var sharp = [], timer = 0;
    box.appendChild(canvas);
    var over = null, octx = null, masks = [], maskReady = [], overEmpty = true;
    if (front) { over = document.createElement('canvas'); octx = over.getContext('2d'); front.textContent = ''; front.appendChild(over); }

    function loadMask(i) {
      if (!front || masks[i] || !hasMask(i)) return;
      var m = masks[i] = new Image();
      m.onload = function () { maskReady[i] = true; if (state && Math.abs(i - state.p * (COUNT - 1)) < 2) { draw(); settle(); } };
      m.src = IMG + 'masque/' + ('000' + i).slice(-4) + '.webp';
    }

    function load(i, done) {
      if (frames[i]) { if (done) done(); return; }
      var im = frames[i] = new Image();
      loadMask(i);
      im.onload = function () {
        ready[i] = true;
        if (state && Math.abs(i - state.p * (COUNT - 1)) < 9) { draw(); settle(); }
        if (done) done();
      };
      im.onerror = function () { if (done) done(); };
      im.src = url(i);
    }
    // D'abord une image sur 8, puis sur 4, puis tout : le scroll répond vite, puis s'affine
    function preload() {
      var queue = [], seen = {};
      [8, 4, 2, 1].forEach(function (step) {
        for (var i = 0; i < COUNT; i += step) if (!seen[i]) { seen[i] = 1; queue.push(i); }
      });
      function next() { if (queue.length && canvas.isConnected) load(queue.shift(), next); }
      for (var n = 0; n < 6; n++) next();
    }
    function nearest(i) {
      for (var d = 0; d < COUNT; d++) { if (ready[i - d]) return i - d; if (ready[i + d]) return i + d; }
      return -1;
    }

    // Nombre de points du canevas : léger en mouvement, maximal à l'arrêt
    function density(d) {
      if (d === dpr && canvas.width === Math.round(w * d)) return;
      dpr = d;
      canvas.width = Math.round(w * dpr); canvas.height = Math.round(h * dpr);
      if (over) { over.width = canvas.width; over.height = canvas.height; }
    }
    function sharpen() {
      var i = Math.round(clamp(state.p) * (COUNT - 1)), im = new Image();
      function show() { if (state && Math.round(clamp(state.p) * (COUNT - 1)) === i && !timer) draw(im, i); }
      for (var k = 0; k < sharp.length; k++) if (sharp[k].i === i) { im = sharp[k].im; if (im.complete && im.naturalWidth) show(); return; }
      sharp.push({ i: i, im: im }); if (sharp.length > 6) sharp.shift();   // on n'en garde que quelques-unes en mémoire
      im.onload = show;
      im.src = url(i, true);
    }
    function settle() {
      if (!HD || !live) return;
      clearTimeout(timer);
      timer = setTimeout(function () { timer = 0; sharpen(); }, HD_WAIT);
    }

    function draw(hd, at) {
      var i = hd ? at : nearest(Math.round(clamp(state.p) * (COUNT - 1)));
      var normal = Math.min(window.devicePixelRatio || 1, 2);
      // à l'arrêt : toute la finesse de l'image HD, pour rester net quand on zoome avec les doigts (plafond de 8 millions de points)
      density(hd && w ? Math.max(normal, Math.min(hd.width / (w / h < 1.1 ? w * focusAt(state.p).zoom : Math.max(w, h * hd.width / hd.height)), 5, Math.sqrt(8e6 / (w * h)))) : normal);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.fillStyle = 'rgb(' + BG + ')';
      ctx.fillRect(0, 0, w, h);
      if (over && !overEmpty) { octx.setTransform(1, 0, 0, 1, 0, 0); octx.clearRect(0, 0, over.width, over.height); overEmpty = true; }
      if (i < 0 || !w) return;
      var im = hd || frames[i], tall = w / h < 1.1, f = focusAt(state.p);
      // paysage : l'image remplit l'écran ; portrait : bande large, fondue en haut et en bas
      var iw = tall ? w * f.zoom : Math.max(w, h * im.width / im.height), ih = iw * im.height / im.width;
      var x = Math.min(0, Math.max(w - iw, w / 2 - iw * (tall ? f.x : 0.5))), y = tall ? h * 0.5 - ih / 2 : (h - ih) / 2;
      function paintFrame(c) {
        c.drawImage(im, x, y, iw, ih);
        drawSign(c, i, x, y, iw);
        if (tall) [[y - 1, 1], [y + ih + 1, -1]].forEach(function (e) {
          var g = c.createLinearGradient(0, e[0], 0, e[0] + e[1] * ih * 0.3);
          g.addColorStop(0, 'rgba(' + BG + ',1)'); g.addColorStop(1, 'rgba(' + BG + ',0)');
          c.fillStyle = g; c.fillRect(0, e[1] > 0 ? e[0] : e[0] - ih * 0.3, w, ih * 0.3);
        });
        if (live) veil(c, w, h);
      }
      paintFrame(ctx);
      if (over && state.cover && maskReady[i]) {
        octx.setTransform(dpr, 0, 0, dpr, 0, 0);
        paintFrame(octx);
        octx.globalCompositeOperation = 'destination-in';
        octx.drawImage(masks[i], x, y, iw, ih);
        octx.globalCompositeOperation = 'source-over';
        overEmpty = false;
      }
    }
    function resize() {
      w = box.clientWidth; h = box.clientHeight;
      canvas.width = 0;
      if (state) { draw(); settle(); }
    }
    function render(s) {
      state = s;
      if (!live) load(Math.round(s.p * (COUNT - 1)));
      draw();
      settle();
    }
    resize();
    redraws.push(function () { if (state) { draw(); settle(); } });
    if (live) preload();
    // prêt quand la première image et sa silhouette sont affichables
    function isReady() { return !!(ready[0] && (!front || maskReady[0])); }
    return { render: render, resize: resize, ready: isReady };
  }
  return { create: create };
})();
