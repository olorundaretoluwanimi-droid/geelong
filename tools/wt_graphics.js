// ── this episode's motion graphics: Ford Geelong, "eleven days, counted down" ──
// A split-flap countdown (the chapter cards flip it down: 11 → 10 → 8 → 7 → 5 → 3 → 0; a small chip carries it through each chapter),
// a bundy time card punched with the chapter's year, brushed steel instead of Wittenoom's iron. The placard's words typed on a plate,
// Port Phillip maps (Corio Bay; Geelong → Broadmeadows), the letter → a coupe-utility blueprint, prefab houses landing across the road,
// a clock-card rack counting the workforce, the engine that stays when the car leaves, the 2013 cost bars and closures ledger,
// the screen on the last day, and the site sign that flips from FORD to what came next.
const FLAPC = { bg: '#1c1b19', bg2: '#262420', edge: '#0b0a09' };
function flap(X, Y, w, h, ch, prev, k, o = {}) {   // one split-flap cell; flips prev → ch as k goes 0 → 1
  const fs = o.fs || h * .78, col = o.c || C.brass;
  const face = (c, half) => { x.save(); x.beginPath(); half === 't' ? x.rect(X, Y, w, h / 2) : x.rect(X, Y + h / 2, w, h / 2); x.clip();
    const g = x.createLinearGradient(0, Y, 0, Y + h); g.addColorStop(0, FLAPC.bg2); g.addColorStop(.5, FLAPC.bg); g.addColorStop(1, FLAPC.bg2); x.fillStyle = g; x.fillRect(X, Y, w, h);
    x.font = `700 ${fs}px Adv`; x.fillStyle = col; x.textAlign = 'center'; x.textBaseline = 'middle'; if (c && c !== ' ') x.fillText(c, X + w / 2, Y + h / 2 + fs * .05); x.restore(); };
  x.save(); x.shadowColor = 'rgba(0,0,0,.7)'; x.shadowBlur = 18; x.fillStyle = FLAPC.edge; x.fillRect(X - 3, Y - 3, w + 6, h + 6); x.restore();
  if (k >= 1 || prev == null || prev === ch) { face(ch, 't'); face(ch, 'b'); }
  else if (k < .5) {   // the old top folds down over the new top
    face(ch, 't'); face(prev, 'b'); const s = 1 - k * 2; x.save(); x.translate(0, Y + h / 2); x.scale(1, s); x.translate(0, -(Y + h / 2)); face(prev, 't');
    x.globalAlpha = (1 - s) * .5; x.fillStyle = '#000'; x.fillRect(X, Y, w, h / 2); x.restore();
  } else {   // the new bottom swings down over the old bottom
    face(ch, 't'); face(prev, 'b'); const s = (k - .5) * 2; x.save(); x.translate(0, Y + h / 2); x.scale(1, s); x.translate(0, -(Y + h / 2)); face(ch, 'b');
    x.globalAlpha = (1 - s) * .5; x.fillStyle = '#000'; x.fillRect(X, Y + h / 2, w, h / 2); x.restore();
  }
  hair(X, Y + h / 2, X + w, Y + h / 2, 'rgba(0,0,0,.9)', Math.max(2, h * .02));
  for (const yy of [Y + h / 2 - h * .06, Y + h / 2 + h * .06]) { x.fillStyle = '#3a372f'; x.fillRect(X - 5, yy - 2, 5, 4); x.fillRect(X + w, yy - 2, 5, 4); }
}
function flapRow(X, Y, cw, h, str, prevStr, t, t0, o = {}) {   // a row of cells, each flipping a little after the one before (several flips per cell)
  const n = Math.max(str.length, (prevStr || '').length), gap = o.gap ?? cw * .08, AL = ' ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789';
  for (let i = 0; i < n; i++) {
    const a = (prevStr || '').padEnd(n)[i], b = str.padEnd(n)[i], X0 = X + i * (cw + gap), st = t0 + i * (o.st ?? .06);
    if (a === b || prevStr == null) { flap(X0, Y, cw, h, b, null, 1, o); continue; }
    const ia = Math.max(0, AL.indexOf(a)), ib = Math.max(0, AL.indexOf(b)), steps = Math.min(4, ((ib - ia) + AL.length) % AL.length || 1), dur = o.fd ?? .16;
    const l = t - st; if (l <= 0) { flap(X0, Y, cw, h, a, null, 1, o); continue; }
    const j = Math.min(steps, Math.floor(l / dur)), k = (l - j * dur) / dur;
    const seq = [a]; for (let q = 1; q < steps; q++) seq.push(AL[(ia + Math.round(q * (((ib - ia) + AL.length) % AL.length) / steps)) % AL.length]); seq.push(b);
    if (j >= steps) flap(X0, Y, cw, h, b, null, 1, o); else flap(X0, Y, cw, h, seq[j + 1], seq[j], k, o);
  }
  return n * (cw + gap) - gap;
}
function steel(seed = 3) {   // brushed sheet steel, dark
  const g = x.createLinearGradient(0, 0, W, H); g.addColorStop(0, '#26272a'); g.addColorStop(.5, '#1d1e20'); g.addColorStop(1, '#151514'); x.fillStyle = g; x.fillRect(0, 0, W, H);
  const R = rnd(seed); x.save(); x.globalAlpha = .07; for (let i = 0; i < 700; i++) { const y = R() * H, x0 = R() * W, L = 80 + R() * 600; hair(x0, y, x0 + L, y, R() < .5 ? '#fff' : '#000', .8); } x.restore();
  const v = x.createRadialGradient(W / 2, H / 2, 300, W / 2, H / 2, 1150); v.addColorStop(0, 'rgba(20,19,17,0)'); v.addColorStop(1, 'rgba(20,19,17,.8)'); x.fillStyle = v; x.fillRect(0, 0, W, H);
  for (const [a, b] of [[60, 60], [W - 60, 60], [60, H - 60], [W - 60, H - 60]]) nailAt(a, b, 9, .8);
}
function timeCard(X, Y, w, h, k, rot, t) {   // a bundy clock card: printed rules, a punched row of holes
  x.save(); x.translate(X + w / 2, Y + h / 2 + (1 - eo(k)) * 240); x.rotate(rot * Math.PI / 180); x.globalAlpha *= clamp(k * 2);
  x.shadowColor = 'rgba(0,0,0,.75)'; x.shadowBlur = 36; x.shadowOffsetY = 10; x.fillStyle = '#e6dcc3'; x.fillRect(-w / 2, -h / 2, w, h); x.shadowBlur = 0; x.shadowOffsetY = 0;
  x.save(); x.globalAlpha *= .12; x.globalCompositeOperation = 'multiply'; x.fillStyle = GRAIN[3]; x.fillRect(-w / 2, -h / 2, w, h); x.restore();
  x.fillStyle = '#b9a98a'; x.fillRect(-w / 2, -h / 2, w, 54);
  txt('FORD MOTOR COMPANY OF AUSTRALIA · GEELONG', -w / 2 + 26, -h / 2 + 36, { s: 19, f: 'Mono', w: 600, ls: 2, c: C.ink });
  for (let i = 0; i < 6; i++) hair(-w / 2 + 20, -h / 2 + 96 + i * ((h - 120) / 6), w / 2 - 20, -h / 2 + 96 + i * ((h - 120) / 6), 'rgba(90,70,40,.35)', 1.2);
  hair(-w / 2 + 150, -h / 2 + 60, -w / 2 + 150, h / 2 - 16, 'rgba(90,70,40,.35)', 1.2);
  txt('IN', -w / 2 + 40, -h / 2 + 90, { s: 15, f: 'Mono', w: 600, c: C.ink2 }); txt('OUT', -w / 2 + 92, -h / 2 + 90, { s: 15, f: 'Mono', w: 600, c: C.ink2 });
  x.restore();
}
const RAIL = ['BEFORE', '11', '10', '8', '7', '5', '3', '0', 'NOW'];
function sTag(t, s) {   // chapter card: the countdown flips down on the left; a time card is punched with the year on the right
  const l = t - s.t0; steel(s.idx + 5);
  const days = s.days, prev = s.prevDays;
  if (days != null) {
    const str = String(days).padStart(2, ' '), pv = prev == null ? null : String(prev).padStart(2, ' ');
    flapRow(250, 210, 190, 270, str, pv, t, s.t0 + .35, { st: .12, fd: .13 });
    drop(s.label, 250 + 200 - 6, 580, t, s.t0 + .9, { s: 58, al: 'center', ls: 8, c: C.cream, id: 'dl', sh: 'rgba(0,0,0,.9)' });
    if (s.date) txt(s.date, 450, 636, { s: 24, f: 'Mono', w: 600, ls: 4, c: C.dim, al: 'center', a: seg(l, 1.2, 1.6), id: 'dd' });
  } else {
    flapRow(170, 250, 96, 150, s.label, null, t, s.t0, {});
  }
  const k = seg(l, .5, 1.0), cx = 1050, cy = 170, cw = 680, chh = 420; timeCard(cx, cy, cw, chh, k, -2.5, t);
  if (k >= 1) stamp(s.year, cx + cw / 2 + 30, cy + chh / 2 + 40, t, s.t0 + 1.05, { s: s.year.length > 4 ? 110 : 150, rot: -6, c: '#7a2c1e', seed: s.idx + 2, id: 'yr' });
  drop(s.title.toUpperCase(), cx + cw / 2, 700, t, s.t0 + 1.3, { s: 54, al: 'center', ls: 6, id: 'ct', sh: 'rgba(0,0,0,.9)' });
  const x0 = 384, dx = 144, y = 850; hair(x0 - 70, y + 34, x0 + dx * 8 + 70, y + 34, 'rgba(0,0,0,.55)', 4);
  RAIL.forEach((lab, i) => { const X = x0 + i * dx, past = i < s.idx, cur = i === s.idx, kk = cur ? seg(l, 1.6, 2.0) : 1, w = lab.length > 2 ? 110 : 64;
    if (!past && !cur) { x.save(); x.strokeStyle = 'rgba(238,231,216,.18)'; x.setLineDash([4, 5]); x.strokeRect(X - w / 2, y - 16, w, 50); x.restore(); return; }
    x.save(); x.globalAlpha = kk * (past ? .55 : 1); x.fillStyle = cur ? FLAPC.bg : '#2c2a26'; x.fillRect(X - w / 2, y - 16 - (1 - eo(kk)) * 16, w, 50); x.restore();
    txt(lab, X, y + 20, { s: lab.length > 2 ? 22 : 30, f: 'Adv', c: cur ? C.brass : C.dim, al: 'center', a: kk * (past ? .7 : 1) }); });
  txt('DAYS LEFT, 26 SEPTEMBER → 7 OCTOBER 2016', x0 + dx * 4, y + 86, { s: 15, f: 'Mono', w: 600, ls: 3, c: C.faint, al: 'center', a: seg(l, 1.8, 2.2) });
}
function chip(t, s) {   // the countdown chip, top right, for the whole chapter
  if (!s.chip) return; const [d, lab] = s.chip, a = s.chipIn ? seg(t, s.t0 + .4, s.t0 + .9) : 1; if (a <= 0) return;
  x.save(); x.globalAlpha *= a; const X = 1530, Y = 40;
  x.fillStyle = 'rgba(14,13,12,.82)'; x.fillRect(X - 14, Y - 10, 360, 84);
  if (d === '') txt(lab, X + 2, Y + 44, { s: 24, f: 'Adv', ls: 4, c: C.brass });
  else { flapRow(X, Y, 40, 62, String(d).padStart(2, ' '), null, t, 0, { fs: 48 }); txt(lab, X + 104, Y + 28, { s: 20, f: 'Adv', ls: 3, c: C.cream }); txt(s.chipDate || '', X + 104, Y + 56, { s: 15, f: 'Mono', w: 600, ls: 2, c: C.dim }); }
  x.restore();
}
function sPlacard(t, s) {   // the placard's words typed on a plate over a dim engine-line photo (Ford's own photo of the placard is not shown)
  const l = t - s.t0; cover(IM[s.img], 0, 0, W, H, { z: lerp(1.06, 1.14, LK(t, s)), grade: 'b' }); shade(0, 0, W, H, .72);
  const w = 1240, h = 420, X = (W - w) / 2, Y = 250, k = seg(l, .1, .5);
  x.save(); x.globalAlpha *= k; x.shadowColor = 'rgba(0,0,0,.8)'; x.shadowBlur = 40; const g = x.createLinearGradient(0, Y, 0, Y + h); g.addColorStop(0, '#1f3550'); g.addColorStop(1, '#172840');
  x.fillStyle = g; x.fillRect(X, Y, w, h); x.shadowBlur = 0; x.strokeStyle = 'rgba(238,231,216,.5)'; x.lineWidth = 3; x.strokeRect(X + 16, Y + 16, w - 32, h - 32);
  for (const [a, b] of [[X + 34, Y + 34], [X + w - 34, Y + 34], [X + 34, Y + h - 34], [X + w - 34, Y + h - 34]]) nailAt(a, b, 7); x.restore();
  const L = s.q, per = .07; let i0 = .7;
  L.forEach((ln, j) => { const n = Math.floor(clamp((l - i0) / per, 0, ln.length)); if (n > 0) txt(ln.slice(0, n), W / 2, Y + 170 + j * 130, { s: j ? 54 : 84, f: 'Adv', ls: j ? 6 : 4, c: C.cream, al: 'center', id: 'pl' + j }); i0 += ln.length * per + .4; });
  txt('THE PLACARD\'S WORDS, SET IN OUR TYPE', W / 2, Y + h + 70, { s: 20, f: 'Mono', w: 600, ls: 3, c: C.dim, al: 'center', a: seg(l, 2.5, 3) });
  txt((s.src || '').toUpperCase(), W / 2, Y + h + 104, { s: 17, f: 'Mono', w: 600, ls: 2, c: C.faint, al: 'center', a: seg(l, 2.7, 3.2) });
}
// ── maps: Port Phillip (Natural Earth 10 m) ──
function proj(v) { return ([lo, la]) => [lerp(v[4], v[6], (lo - v[0]) / (v[2] - v[0])), lerp(v[7], v[5], (la - v[1]) / (v[3] - v[1]))]; }
function landPath(rings, P) { x.beginPath(); for (const r of rings) { r.forEach((p, i) => { const [a, b] = P(p); i ? x.lineTo(a, b) : x.moveTo(a, b); }); x.closePath(); } }
function pathLen(Q) { let L = [0]; for (let i = 1; i < Q.length; i++) L.push(L[i - 1] + Math.hypot(Q[i][0] - Q[i - 1][0], Q[i][1] - Q[i - 1][1])); return L; }
function partial(Q, L, k) { const tot = L[L.length - 1] * k; x.beginPath(); x.moveTo(Q[0][0], Q[0][1]); for (let i = 1; i < Q.length; i++) { if (L[i] <= tot) x.lineTo(Q[i][0], Q[i][1]); else { const u = (tot - L[i - 1]) / (L[i] - L[i - 1]); const p = [lerp(Q[i - 1][0], Q[i][0], u), lerp(Q[i - 1][1], Q[i][1], u)]; x.lineTo(p[0], p[1]); return p; } } return Q[Q.length - 1]; }
function dot(a, b, k, hl, nm, o = {}) { if (k <= 0) return; x.save(); x.globalAlpha = k; x.fillStyle = hl ? C.brass : C.cream; x.beginPath(); x.arc(a, b, hl ? 11 : 7, 0, 7); x.fill(); x.restore();
  if (nm) txt(nm, a + (o.left ? -20 : 20), b + (o.dy || 9), { s: hl ? 30 : 24, f: 'Adv', ls: 3, c: hl ? C.brass : C.cream, al: o.left ? 'right' : 'left', a: k, sh: 'rgba(0,0,0,.9)', id: 'pl_' + nm }); }
const PL = { geelong: [144.36, -38.148, 'GEELONG'], norlane: [144.352, -38.092, 'NORLANE · THE FORD PLANT'], melb: [144.963, -37.814, 'MELBOURNE'],
  broad: [144.918, -37.68, 'BROADMEADOWS'], youyangs: [144.43, -37.945, 'YOU YANGS'], ptherny: [144.42, -38.13, 'POINT HENRY'] };
function sMap(t, s) {
  const l = t - s.t0, v = [143.95, -38.23, 145.3, -37.63, 0, 0, 1920, 1080], P = proj(v), z = lerp(s.z0 ?? 1, s.z1 ?? 1.04, eio(LK(t, s)));
  x.fillStyle = '#0c1013'; x.fillRect(0, 0, W, H);
  x.save(); x.translate(W / 2, H / 2); x.scale(z, z); x.translate(-W / 2, -H / 2);
  x.fillStyle = '#2f2a22'; landPath(MAP.local, P); x.fill(); x.strokeStyle = '#4a4236'; x.lineWidth = 2; x.stroke();
  txt('PORT PHILLIP', ...P([144.83, -38.1]), { s: 26, f: 'Adv', ls: 10, c: C.faint, al: 'center' });
  txt('CORIO BAY', ...P([144.52, -38.035]), { s: 20, f: 'Adv', ls: 6, c: C.faint, al: 'center', a: seg(l, .3, .8) });
  if (s.mode === 'bay') {
    if (s.wad != null) { const kk = seg(l, AT(s, s.wad) - s.t0, AT(s, s.wad) - s.t0 + 1.2); txt('WADAWURRUNG COUNTRY', ...P([144.42, -37.8]), { s: 50, f: 'Adv', ls: 12, c: C.brass, al: 'center', a: kk, sh: 'rgba(0,0,0,.9)', id: 'wad' }); }
    dot(...P(PL.geelong), seg(l, .5, .9), 0, 'DJILANG · GEELONG', { left: 1 }); dot(...P(PL.youyangs), seg(l, AT(s, s.yy ?? 3) - s.t0, AT(s, s.yy ?? 3) - s.t0 + .5), 0, 'YOU YANGS', { left: 1 });
  } else {
    const g = P(PL.norlane), b = P(PL.broad), kk = eio(seg(l, AT(s, s.on ?? .6) - s.t0, AT(s, s.on ?? .6) - s.t0 + 1.8));
    dot(...g, seg(l, .3, .7), 1, s.mode === 'route' ? 'GEELONG · ENGINES' : 'NORLANE · THE FORD PLANT', { left: 1 });
    if (s.mode === 'route') {
      const Q = [g, P([144.55, -37.95]), P([144.75, -37.8]), b], LQ = pathLen(Q);
      x.save(); x.strokeStyle = C.brass; x.lineWidth = 4; x.setLineDash([12, 9]); const pp = partial(Q, LQ, kk); x.stroke(); x.restore();
      if (kk > 0 && kk < 1) { x.save(); x.fillStyle = C.brass; x.beginPath(); x.arc(pp[0], pp[1], 9, 0, 7); x.fill(); x.restore(); }
      dot(...b, seg(kk, .9, 1), 1, s.bLab || 'BROADMEADOWS · CARS', {}); dot(...P(PL.melb), seg(l, .8, 1.2), 0, 'MELBOURNE', { dy: 30 });
      txt(s.dist || 'ABOUT AN HOUR BY ROAD', ...P([144.62, -37.83]).map((q, i) => q + (i ? -26 : -10)), { s: 24, f: 'Adv', ls: 4, c: C.cream, al: 'right', a: seg(kk, .6, 1), sh: 'rgba(0,0,0,.9)', id: 'dist' });
    } else { dot(...P(PL.geelong), seg(l, .6, 1), 0, 'GEELONG', { left: 1 }); }
  }
  x.restore(); srcTag('MAP: NATURAL EARTH (PUBLIC DOMAIN)' + (s.mode === 'route' ? ' · ROUTE ILLUSTRATIVE' : ''), 80, 1040, .7); items(t, s, s.items);
}
// ── 1932: the letter and the blueprint ──
const UTE = [[40, 290], [40, 232], [72, 200], [330, 178], [388, 96], [520, 88], [560, 118], [560, 200], [960, 200], [960, 300], [846, 300], [840, 270], [812, 238], [760, 226], [708, 238], [680, 270], [674, 300], [306, 300], [300, 270], [272, 238], [220, 226], [168, 238], [140, 270], [134, 300], [40, 300]];
function sLetter(t, s) {
  const l = t - s.t0, bp = AT(s, s.bp ?? 99) - s.t0, kb = eio(seg(l, bp, bp + 1.0)); ground();
  // the letter: paper, ruled lines, a hand that is only marks (the real letter is lost)
  const lx = lerp(W / 2 - 330, 140, kb), ly = 140, lw = 660, lh = 800, kl = seg(l, .1, .6);
  x.save(); x.globalAlpha = kl; x.translate(lx + lw / 2, ly + lh / 2); x.rotate(lerp(-1.5, -4, kb) * Math.PI / 180); x.scale(lerp(1, .82, kb), lerp(1, .82, kb)); x.translate(-lw / 2, -lh / 2);
  x.shadowColor = 'rgba(0,0,0,.7)'; x.shadowBlur = 40; paperCard(0, 0, lw, lh, t); x.shadowBlur = 0;
  for (let i = 0; i < 16; i++) hair(60, 150 + i * 40, lw - 50, 150 + i * 40, 'rgba(120,140,170,.35)', 1.2);
  const R = rnd(11), nW = Math.floor(clamp((l - .5) / 3.2) * 14 * 9); let c = 0; x.strokeStyle = 'rgba(42,33,24,.75)'; x.lineWidth = 2.2; x.lineCap = 'round';
  for (let r = 0; r < 14 && c < nW; r++) { let px = 70 + (r === 0 ? 0 : R() * 20); const py = 142 + r * 40;
    for (let w = 0; w < 9 && c < nW; w++, c++) { const wl = 26 + R() * 46; if (px + wl > lw - 60) break; x.beginPath(); x.moveTo(px, py); for (let q = 0; q <= 8; q++) x.lineTo(px + wl * q / 8, py - 4 - Math.abs(Math.sin(q * 1.9 + w + r)) * 9 * R()); x.stroke(); px += wl + 12 + R() * 10; } }
  x.restore();
  txt('HER LETTER HAS NOT SURVIVED · ILLUSTRATION', lx + lw / 2 * lerp(1, .82, kb), ly + lh + 50, { s: 18, f: 'Mono', w: 600, ls: 2, c: C.dim, al: 'center', a: kl * (1 - kb * .3) });
  // the blueprint
  if (kb > 0) {
    const bx = 760, by = 190, bw = 1060, bh = 640; x.save(); x.globalAlpha = kb; x.fillStyle = '#16283f'; x.fillRect(bx, by, bw, bh);
    x.globalAlpha = kb * .25; for (let gx = bx; gx <= bx + bw; gx += 40) hair(gx, by, gx, by + bh, '#9fb8d6', 1); for (let gy = by; gy <= by + bh; gy += 40) hair(bx, gy, bx + bw, gy, '#9fb8d6', 1);
    x.globalAlpha = kb; x.strokeStyle = 'rgba(220,232,245,.8)'; x.lineWidth = 2; x.strokeRect(bx + 14, by + 14, bw - 28, bh - 28); x.restore();
    const sc = .95, ox = bx + 50, oy = by + 120, Q = UTE.map(([a, b]) => [ox + a * sc, oy + b * sc]), kd = eio(seg(l, bp + .8, bp + 4.2));
    x.save(); x.strokeStyle = '#e8f0fa'; x.lineWidth = 3.5; x.lineJoin = 'round'; partial(Q, pathLen(Q), kd); x.stroke();
    for (const [wx, wy] of [[220, 300], [760, 300]]) { x.beginPath(); x.arc(ox + wx * sc, oy + wy * sc, 62 * sc, -Math.PI / 2, -Math.PI / 2 + 6.283 * seg(kd, .5, 1)); x.stroke(); x.beginPath(); x.arc(ox + wx * sc, oy + wy * sc, 18 * sc, 0, 6.283 * seg(kd, .7, 1)); x.stroke(); }
    hair(ox + 395 * sc, oy + 100 * sc, ox + 395 * sc, oy + 176 * sc, 'rgba(232,240,250,' + seg(kd, .6, 1) * .8 + ')', 2.5);
    x.restore();
    const ka = seg(l, bp + 3.2, bp + 3.8); x.save(); x.globalAlpha = ka; x.setLineDash([8, 6]); x.strokeStyle = C.brass; x.lineWidth = 2;
    x.strokeRect(ox + 30 * sc, oy + 70 * sc, 540 * sc, 250 * sc); x.strokeRect(ox + 566 * sc, oy + 180 * sc, 404 * sc, 140 * sc); x.restore();
    txt('A CAR FOR SUNDAY', ox + 300 * sc, oy + 40 * sc, { s: 30, f: 'Adv', ls: 4, c: C.brass, al: 'center', a: ka, id: 'bs' });
    txt('A TRUCK FOR MONDAY', ox + 770 * sc, oy + 150 * sc, { s: 30, f: 'Adv', ls: 4, c: C.brass, al: 'center', a: seg(l, bp + 3.6, bp + 4.1), id: 'bm' });
    txt('COUPE UTILITY · GEELONG · 1934', bx + 40, by + bh - 40, { s: 22, f: 'Mono', w: 600, ls: 3, c: '#cfe0f2', a: seg(l, bp + 4, bp + 4.5) });
    txt('DRAWING: ILLUSTRATIVE', bx + bw - 40, by + bh - 40, { s: 16, f: 'Mono', w: 600, ls: 2, c: '#8fa6c2', al: 'right', a: seg(l, bp + 4, bp + 4.5) });
  }
  items(t, s, s.items);
}
// ── 1947: the houses across the road ──
function house(X, Y, sz, a) { x.save(); x.globalAlpha *= a; x.fillStyle = C.cream; x.beginPath(); x.moveTo(X - sz / 2, Y); x.lineTo(X - sz / 2, Y - sz * .55); x.lineTo(X, Y - sz); x.lineTo(X + sz / 2, Y - sz * .55); x.lineTo(X + sz / 2, Y); x.closePath(); x.fill();
  x.fillStyle = C.bg; x.fillRect(X - sz * .1, Y - sz * .32, sz * .2, sz * .32); x.restore(); }
function factory(X, Y, w, h, a) { x.save(); x.globalAlpha *= a; x.fillStyle = '#3a3630'; x.fillRect(X, Y, w, h); x.fillStyle = '#4b463e'; const n = 7, tw = w / n;
  for (let i = 0; i < n; i++) { x.beginPath(); x.moveTo(X + i * tw, Y); x.lineTo(X + i * tw + tw * .75, Y - 46); x.lineTo(X + (i + 1) * tw, Y); x.closePath(); x.fill(); }
  x.fillStyle = '#8a4a32'; x.fillRect(X, Y + h - 70, w, 70); x.restore(); }
function sHouses(t, s) {
  const l = t - s.t0; steel(21); shade(0, 0, W, H, .3);
  factory(150, 380, 520, 420, seg(l, .1, .6)); txt('FORD · GEELONG', 410, 870, { s: 34, f: 'Adv', ls: 6, c: C.cream, al: 'center', a: seg(l, .3, .8), id: 'fg' });
  const kr = seg(l, .5, 1.1); x.save(); x.globalAlpha = kr; x.fillStyle = '#0d0d0c'; x.fillRect(760, 120, 130, 820);
  x.setLineDash([30, 26]); x.strokeStyle = 'rgba(227,182,83,.7)'; x.lineWidth = 4; x.beginPath(); x.moveTo(825, 120); x.lineTo(825, 940); x.stroke(); x.restore();
  txt('THE ROAD', 825, 100, { s: 22, f: 'Adv', ls: 6, c: C.dim, al: 'center', a: kr });
  const cols = 12, rows = 10, gx = 980, gy = 200, sp = 70, k0 = AT(s, s.hs ?? .9) - s.t0;
  for (let i = 0; i < cols * rows; i++) { const c = i % cols, r = Math.floor(i / cols), a0 = k0 + (i / (cols * rows)) * 3.2, kk = seg(l, a0, a0 + .45); if (kk <= 0) continue;
    const fromL = (c + r) % 2 === 0, X = gx + c * sp, Y = gy + r * sp + (1 - eo(kk)) * (fromL ? -300 : -300), XX = X + (1 - eo(kk)) * (fromL ? -120 : 220); house(XX, Y, 40, kk); }
  const nH = Math.round(lerp(0, 1200, eo(seg(l, k0, k0 + 3.4)))); if (l > k0) {
    txt(num(nH) + (nH >= 1200 ? '+' : ''), 1400, 910, { s: 76, f: 'Adv', c: C.brass, al: 'center', sh: 'rgba(0,0,0,.95)', id: 'hn' });
    txt('PREFABRICATED HOUSES · FROM HOLLAND AND FRANCE', 1400, 955, { s: 20, f: 'Adv', ls: 3, c: C.cream, al: 'center', a: seg(l, k0 + .4, k0 + .9), id: 'hl' });
    house(1720, 150, 26, seg(l, k0, k0 + .5)); txt('= 10 HOUSES', 1742, 146, { s: 18, f: 'Mono', w: 600, c: C.dim, a: seg(l, k0, k0 + .5) }); }
  txt('NORLANE · 1947 →', 1400, 150, { s: 30, f: 'Adv', ls: 6, c: C.cream, al: 'center', a: seg(l, k0 - .3, k0 + .2), id: 'nn' });
  if (s.fam != null) {   // people walking across the road to the factory, and where the families came from
    const f0 = AT(s, s.fam) - s.t0, R = rnd(5); for (let i = 0; i < 40; i++) { const st = f0 + R() * 4, sp2 = .16 + R() * .1, ph = ((l - st) * sp2) % 1; if (l < st) continue;
      const yy = 250 + R() * 620, px = lerp(960, 640, ph); x.save(); x.globalAlpha = .85 * Math.sin(ph * Math.PI); x.fillStyle = i % 3 ? C.cream : C.brass; x.beginPath(); x.arc(px, yy, 6, 0, 7); x.fill(); x.restore(); }
    ['BRITAIN', 'THE NETHERLANDS', 'ITALY', 'YUGOSLAVIA'].forEach((c, i) => stamp(c, i % 2 ? 560 : 290, i > 1 ? 255 : 165, t, s.t0 + f0 + .4 + i * .45, { s: 28, rot: [-3, 2, -2, 3][i], seed: i + 3, id: 'co' + i }));
  }
  srcTag('DIAGRAM: OURS · HOUSE COUNT: VICTORIAN PLACES (NORLANE)', 80, 1040, .7); items(t, s, s.items);
}
// ── 1953: the clock-card rack (1 card = 50 workers) ──
function sClock(t, s) {
  const l = t - s.t0; steel(31); shade(0, 0, W, H, .25);
  const cols = 20, rows = 5, cw = 62, ch = 100, gx = (W - cols * (cw + 14)) / 2, gy = 300, n = 100, k0 = .5;
  x.save(); x.fillStyle = '#2b2925'; x.fillRect(gx - 30, gy - 40, cols * (cw + 14) + 46, rows * (ch + 26) + 50); x.restore();
  for (let i = 0; i < cols * rows; i++) { const c = i % cols, r = Math.floor(i / cols), X = gx + c * (cw + 14), Y = gy + r * (ch + 26);
    x.fillStyle = '#151412'; x.fillRect(X - 4, Y + ch * .45, cw + 8, ch * .55);
    const a0 = k0 + i * .035, kk = seg(l, a0, a0 + .25); if (kk <= 0 || i >= n) continue;
    x.save(); x.translate(0, -(1 - eo(kk)) * 80); x.globalAlpha = kk; x.fillStyle = '#e6dcc3'; x.fillRect(X, Y, cw, ch); x.fillStyle = '#b9a98a'; x.fillRect(X, Y, cw, 16);
    for (let q = 0; q < 4; q++) hair(X + 6, Y + 34 + q * 16, X + cw - 6, Y + 34 + q * 16, 'rgba(90,70,40,.35)', 1); x.restore();
    x.fillStyle = '#151412'; x.fillRect(X - 4, Y + ch * .78, cw + 8, ch * .22); }
  const v = Math.min(5000, Math.round(clamp((l - k0) / (n * .035 + .25)) * 5000)); if (l > k0) {
    txt((v >= 5000 ? 'MORE THAN ' : '') + num(v), W / 2, 150, { s: 80, f: 'Adv', c: C.brass, al: 'center', sh: 'rgba(0,0,0,.95)', id: 'wn' });
    txt('WORKERS AT FORD GEELONG · 1953 · GEELONG\'S BIGGEST EMPLOYER', W / 2, 205, { s: 24, f: 'Adv', ls: 4, c: C.cream, al: 'center', a: seg(l, 1, 1.5), id: 'wl' });
    txt('1 CARD = 50 WORKERS', W / 2, 245, { s: 17, f: 'Mono', w: 600, ls: 2, c: C.dim, al: 'center', a: seg(l, 1.2, 1.7) }); }
  srcTag('FIGURE: VICTORIAN HERITAGE DATABASE', 80, 60, .7); items(t, s, s.items);
}
// ── 1959: the heart stays ──
const SEDAN = [[60, 300], [60, 240], [110, 214], [420, 196], [520, 120], [800, 116], [920, 196], [1080, 214], [1120, 250], [1120, 300]];
function engine(X, Y, sc, a, glow) {   // an inline six, seen from the side: block, head, six bores
  x.save(); x.globalAlpha *= a; x.translate(X, Y); x.scale(sc, sc);
  x.fillStyle = '#2d2b27'; x.strokeStyle = glow ? C.brass : C.cream; x.lineWidth = 3 / sc;
  x.fillRect(-210, -70, 420, 140); x.strokeRect(-210, -70, 420, 140); x.fillRect(-196, -112, 392, 42); x.strokeRect(-196, -112, 392, 42);
  for (let i = 0; i < 6; i++) { const cx = -175 + i * 70; x.beginPath(); x.arc(cx, -6, 27, 0, 7); x.stroke(); if (glow) { x.save(); x.globalAlpha *= glow * .55; x.fillStyle = C.brass; x.fill(); x.restore(); } }
  x.beginPath(); x.moveTo(-210, 70); x.lineTo(-170, 110); x.lineTo(170, 110); x.lineTo(210, 70); x.stroke(); x.restore();
}
function sHeart(t, s) {
  const l = t - s.t0; steel(41); shade(0, 0, W, H, .35); const sp = AT(s, s.split ?? 99) - s.t0, ks = eio(seg(l, sp, sp + 2.2));
  const ox = 300 + ks * 1500, oy = 330; x.save(); x.globalAlpha = seg(l, .1, .6) * (1 - seg(ks, .7, 1)); x.strokeStyle = C.cream; x.lineWidth = 4; x.lineJoin = 'round';
  x.beginPath(); SEDAN.forEach(([a, b], i) => i ? x.lineTo(ox + a, oy + b) : x.moveTo(ox + a, oy + b)); x.stroke(); hair(ox + 60, oy + 300, ox + 1120, oy + 300, C.cream, 4);
  for (const wx of [250, 900]) { x.beginPath(); x.arc(ox + wx, oy + 300, 70, 0, 7); x.fillStyle = C.bg; x.fill(); x.stroke(); }
  txt('THE CAR', ox + 640, oy + 70, { s: 30, f: 'Adv', ls: 6, c: C.cream, al: 'center' }); x.restore();
  if (ks > .3) txt('→ BROADMEADOWS · 1959', W - 80, 200, { s: 40, f: 'Adv', ls: 4, c: C.cream, al: 'right', a: seg(ks, .3, .7), sh: 'rgba(0,0,0,.9)', id: 'bm' });
  const eX = lerp(300 + 270, W / 2, ks), eY = lerp(oy + 220, 560, ks), eS = lerp(.42, 1.35, ks), g1 = AT(s, s.v8 ?? 99) - s.t0, g2 = AT(s, s.barra ?? 99) - s.t0;
  engine(eX, eY, eS, seg(l, .3, .8), seg(l, g2, g2 + 1) * (.6 + .4 * Math.sin(l * 3)));
  if (ks > .5) txt('THE HEART STAYS IN GEELONG', W / 2, 860, { s: 44, f: 'Adv', ls: 6, c: C.brass, al: 'center', a: seg(ks, .5, .9), sh: 'rgba(0,0,0,.9)', id: 'hs' });
  if (ks > .5) txt('ENGINES · CAST AND MACHINED AT GEELONG', W / 2, 910, { s: 20, f: 'Mono', w: 600, ls: 3, c: C.dim, al: 'center', a: seg(ks, .7, 1) });
  if (s.v8 != null) stamp('1970 · V8', 520, 420, t, s.t0 + g1, { s: 54, rot: -4, seed: 2, id: 'v8' });
  if (s.barra != null) stamp('2002 · BARRA', 1400, 420, t, s.t0 + g2, { s: 64, rot: 3, seed: 4, id: 'ba' });
  srcTag('DRAWING: ILLUSTRATIVE', 80, 1040, .6); items(t, s, s.items);
}
// ── 2013: the cost bars, then the closures ──
function sCost(t, s) {
  const l = t - s.t0; steel(51); shade(0, 0, W, H, .3);
  if (s.mode === 'ends') {
    txt('WHO STOPPED BUILDING CARS IN AUSTRALIA', W / 2, 200, { s: 36, f: 'Adv', ls: 5, c: C.cream, al: 'center', a: seg(l, .1, .5), id: 'eh' });
    const R = [['FORD', 'OCTOBER 2016', 0], ['TOYOTA', '3 OCTOBER 2017', AT(s, s.r2 ?? .45) - s.t0], ['HOLDEN', '20 OCTOBER 2017', AT(s, s.r3 ?? .55) - s.t0]];
    R.forEach(([co, d, a0], i) => { const y = 380 + i * 170, kk = seg(l, a0, a0 + .4); if (kk <= 0) return; x.save(); x.globalAlpha = kk; paperCard(460, y - 80, 1000, 130, t); x.restore();
      txt(co, 520, y + 14, { s: 64, f: 'Adv', ls: 6, c: C.ink, a: kk, id: 'e' + i }); stamp(d, 1180, y - 14, t, s.t0 + a0 + .3, { s: 44, rot: -3, c: '#7a2c1e', seed: i + 1, id: 'ed' + i }); });
    srcTag('DATES: FORD, TOYOTA AND HOLDEN ANNOUNCEMENTS, AS REPORTED', 80, 1040, .7); items(t, s, s.items); return;
  }
  txt('WHAT IT COST FORD TO BUILD, 2013', W / 2, 190, { s: 36, f: 'Adv', ls: 5, c: C.cream, al: 'center', a: seg(l, .1, .5), id: 'ch' });
  txt('RELATIVE · FROM FORD\'S OWN FIGURES', W / 2, 236, { s: 19, f: 'Mono', w: 600, ls: 3, c: C.dim, al: 'center', a: seg(l, .3, .7) });
  const B = [['FORD IN ASIA', 1, '×1'], ['FORD IN EUROPE', 2, '×2'], ['FORD IN AUSTRALIA', 4, 'NEARLY ×4']], u = 250;
  B.forEach(([lab, v, tag], i) => { const y = 380 + i * 190, a0 = .5 + i * .9, kk = eio(seg(l, a0, a0 + 1.0)); if (l < a0) return;
    txt(lab, 540, y + 10, { s: 32, f: 'Adv', ls: 3, c: i === 2 ? C.brass : C.cream, al: 'right', a: seg(l, a0, a0 + .3), id: 'cl' + i });
    x.fillStyle = i === 2 ? C.brass : '#8d8574'; x.fillRect(580, y - 40, u * v * kk, 70);
    txt(tag, 580 + u * v * kk + 24, y + 12, { s: 34, f: 'Adv', c: i === 2 ? C.brass : C.cream, a: seg(kk, .8, 1), id: 'ct' + i }); });
  srcTag('FORD AUSTRALIA, 23 MAY 2013: COSTS "DOUBLE THAT OF EUROPE AND NEARLY FOUR TIMES FORD IN ASIA" (GOAUTO)', 80, 1040, .7); items(t, s, s.items);
}
// ── 2016: the screen ──
function sScreen(t, s) {
  const l = t - s.t0, z = lerp(1.0, s.z1 ?? .86, eio(LK(t, s))); x.fillStyle = '#080807'; x.fillRect(0, 0, W, H);
  const sw = 1120, sh = 630, X = (W - sw) / 2, Y = 170; x.save(); x.translate(W / 2, Y + sh / 2); x.scale(z, z); x.translate(-W / 2, -(Y + sh / 2));
  const gl = x.createRadialGradient(W / 2, Y + sh / 2, 100, W / 2, Y + sh / 2, 1100); gl.addColorStop(0, 'rgba(120,150,190,.18)'); gl.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = gl; x.fillRect(-400, -400, W + 800, H + 800);
  x.fillStyle = '#111'; x.fillRect(X - 26, Y - 26, sw + 52, sh + 52);
  cover(IM[s.img], X, Y, sw, sh, { z: lerp(1.02, 1.1, LK(t, s)), grade: 'm', fx: s.fx, fy: s.fy }); x.save(); x.globalAlpha = .16; for (let yy = Y; yy < Y + sh; yy += 4) hair(X, yy, X + sw, yy, '#000', 1.5); x.restore();
  x.save(); x.globalAlpha = .9; x.fillStyle = 'rgba(14,13,12,.8)'; x.fillRect(X + 24, Y + 24, 540, 52); x.fillStyle = '#c0533c'; x.beginPath(); x.arc(X + 50, Y + 50, 9, 0, 7); x.fill(); x.restore();
  txt('BROADMEADOWS · 7 OCTOBER 2016', X + 70, Y + 59, { s: 22, f: 'Adv', ls: 3, c: C.cream, id: 'sc' });
  x.fillStyle = '#1a1917'; x.fillRect(W / 2 - 40, Y + sh + 26, 80, 120); x.restore();
  for (let i = 0; i < 9; i++) { const hx = 200 + i * 190 + (i % 2) * 40, hy = 1000 + (i % 3) * 18, a = seg(l, AT(s, s.heads ?? 99) - s.t0 + i * .12, AT(s, s.heads ?? 99) - s.t0 + i * .12 + .6);
    if (a <= 0) continue; x.save(); x.globalAlpha = a; x.fillStyle = '#020202'; x.beginPath(); x.arc(hx, hy, 58, 0, 7); x.fill(); x.fillRect(hx - 110, hy + 40, 220, 120); x.restore(); }
  txt('THE SCREEN INSIDE THE GEELONG PLANT · RECONSTRUCTION', W / 2, 1058, { s: 15, f: 'Mono', w: 600, ls: 2, c: C.faint, al: 'center' });
  srcTag(s.tag, 60, 58, .8); items(t, s, s.items);
}
// ── now: the site sign flips ──
function sSign(t, s) {
  const l = t - s.t0; cover(IM[s.img], 0, 0, W, H, { z: lerp(1.04, 1.12, LK(t, s)), grade: s.grade || 'm', fx: s.fx, fy: s.fy }); shade(0, 0, W, H, .5);
  const steps = s.steps || [], cur = steps.filter(p => l >= AT(s, p.at) - s.t0), i = cur.length - 1; if (i < 0) return;
  const p = steps[i], pv = i > 0 ? steps[i - 1].v : null, n = Math.max(...steps.map(q => q.v.length)), cw = Math.min(96, 1500 / n - 8);
  x.save(); x.fillStyle = 'rgba(14,13,12,.85)'; x.fillRect((W - n * (cw + 8)) / 2 - 30, 330, n * (cw + 8) + 52, 210); x.restore();
  flapRow((W - n * (cw + 8)) / 2, 350, cw, 170, p.v.padEnd(n), pv && pv.padEnd(n), t, s.t0 + AT(s, p.at) - s.t0, { st: .04, fd: .09, gap: 8 });
  stamp(p.y, W / 2, 640, t, AT(s, p.at) + .5, { s: 64, rot: -3, seed: i + 1, id: 'sy' + i });
  if (p.sub) txt(p.sub, W / 2, 740, { s: 26, f: 'Adv', ls: 4, c: C.cream, al: 'center', a: seg(t, AT(s, p.at) + .7, AT(s, p.at) + 1.1), sh: 'rgba(0,0,0,.9)', id: 'ss' + i });
  srcTag(s.tag, 60, 58, .8); items(t, s, s.items);
}
