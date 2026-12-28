// ======================= NATURAL: olhar, escuta, gesto e câmera de conversa =======================
// Cole depois do common.js/pieces.js. Tudo é função pura do tempo t: o render em pedaços sai igual.
// Uso, depois de montar o estado do personagem ({pos, yaw, p, fs}) e ANTES do applyState:
//   vivo(st, t, { seed: 1, olhos: 1.05, plano: [[0, headOf(mae)], [2.4, V(.4, .1, .6)], [3.1, headOf(mae)]], fala: [[1.2, .9]], ouve: [[0, 1.1]] });
// plano = lista [instante, alvo em coordenadas do mundo]. Os olhos chegam primeiro, depois a cabeça, depois o tronco.
const _wrap = a => Math.atan2(Math.sin(a), Math.cos(a));
const _ease = u => { u = Math.max(0, Math.min(1, u)); return u * u * (3 - 2 * u); };
const _rnd = (i, s) => { const x = Math.sin(i * 127.1 + s * 311.7) * 43758.5453; return x - Math.floor(x); };
// ângulo até o alvo no instante t, com atraso e duração próprios (olho rápido, cabeça média, tronco lento)
function _segue(plano, ang, t, atraso, dur) {
  let k = 0; while (k + 1 < plano.length && t >= plano[k + 1][0] + atraso) k++;
  const b = ang(plano[k][1]); if (k === 0) return b;
  const a = ang(plano[k - 1][1]), u = _ease((t - plano[k][0] - atraso) / dur);
  return [a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u];
}
function vivo(st, t, o = {}) {
  const s = o.seed || 0, p = st.p, fs = st.fs || (st.fs = {}), alt = o.olhos || 1.05;
  const falando = (o.fala || []).find(([a, d]) => t >= a && t < a + d), ouvindo = (o.ouve || []).find(([a, d]) => t >= a && t < a + d);
  if (o.plano && o.plano.length) {
    const ang = (v) => { const dx = v.x - st.pos.x, dz = v.z - st.pos.z, r = Math.max(.15, Math.hypot(dx, dz)); return [_wrap(Math.atan2(dx, dz) - st.yaw), Math.atan2(st.pos.y + alt - v.y, r)]; };
    const olho = _segue(o.plano, ang, t, 0, .09), cab = _segue(o.plano, ang, t, .08, .3), tor = _segue(o.plano, ang, t, .16, .45);
    const twist = Math.max(-.35, Math.min(.35, tor[0] * .25)), hy = Math.max(-.95, Math.min(.95, cab[0] * .7 - twist)), hx = Math.max(-.3, Math.min(.2, cab[1] * .5));
    p.twist = (p.twist || 0) + twist; p.hy = (p.hy || 0) + hy; p.hx = (p.hx || 0) + hx;
    let lx = (olho[0] - twist - hy) / .45, ly = (olho[1] - hx) / .45;
    // quem fala desvia o olhar de leve de vez em quando, para pensar
    const n = Math.floor((t + s * .7) / 2.6), f = (t + s * .7) / 2.6 - n; if (falando && f < .12 && _rnd(n, s) > .45) { lx += _rnd(n, s + 3) > .5 ? .7 : -.7; ly -= .35; }
    fs.lx = Math.max(-1, Math.min(1, lx)); fs.ly = Math.max(-.8, Math.min(.8, ly));
  }
  // respiração e troca de peso: nunca duas pessoas no mesmo ritmo
  p.lean = (p.lean || 0) + Math.sin(t * 1.7 + s * 2.1) * .012; p.side = (p.side || 0) + Math.sin(t * .8 + s * 1.3) * .022; p.hz = (p.hz || 0) + Math.sin(t * .95 + s * 1.9) * .025;
  if (falando) { // corpo acompanha a fala: queda de cabeça nas sílabas fortes e inclinação para quem ouve
    const u = t - falando[0], e = _ease(u / .15) * _ease((falando[1] - u) / .2); p.hx += Math.max(0, Math.sin(u * 8.2 + s)) * .07 * e; p.lean += .05 * e;
    if (o.gesto) { const g = Math.sin(Math.min(1, u / .22) * Math.PI / 2) * e, b = Math.sin(u * 6.4 + s) * .12 * e; const m = o.gesto === 'L' ? 'l' : 'r'; p[m + 'sx'] = (p[m + 'sx'] || 0) - .75 * g - b; p[m + 'e'] = (p[m + 'e'] || 0) - .8 * g + b; }
  } else if (ouvindo) { // quem ouve reage: inclina a cabeça e dá um aceno curto
    const u = t - ouvindo[0], c = ouvindo[1] * .55, a = (u - c) / .5; p.hz += .07 * _ease(u / .35) * (_rnd(1, s) > .5 ? 1 : -1); if (a > 0 && a < 1 && !o.semAceno) p.hx += Math.sin(a * Math.PI * 2) * .09;
  }
  return st;
}
// ----- câmeras de conversa -----
// quem fala, visto a uns 35 graus da linha do olhar: ele olha para o outro, fora da lente, e os dois olhos aparecem
function camFala(hp, alvo, o = {}) { const y = Math.atan2(alvo.x - hp.x, alvo.z - hp.z) + (o.ang ?? .7) * (o.lado || 1), d = o.dist || 1.45; return { p: V(hp.x + Math.sin(y) * d, hp.y + (o.dy ?? -.06), hp.z + Math.cos(y) * d), l: V(hp.x, hp.y - (o.desce ?? .14), hp.z), fov: o.fov || 46 }; }
// os dois no quadro, de lado para a lente e virados um para o outro
function camDupla(ha, hb, o = {}) { const m = V((ha.x + hb.x) / 2, (ha.y + hb.y) / 2, (ha.z + hb.z) / 2), y = Math.atan2(hb.x - ha.x, hb.z - ha.z) + Math.PI / 2 * (o.lado || 1) + (o.gira || 0), d = o.dist || 2.1; return { p: V(m.x + Math.sin(y) * d, m.y + (o.dy ?? .1), m.z + Math.cos(y) * d), l: V(m.x, m.y - (o.desce ?? .22), m.z), fov: o.fov || 62 }; }
