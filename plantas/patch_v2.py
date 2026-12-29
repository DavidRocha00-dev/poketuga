"""Versao 2 da app das plantas: varias localidades (troca sem recarregar), regras do jogo (mata em blocos 2x2, porta na coluna certa),
predios novos (castelo, paco, igreja, centro, loja) e objetos novos (muro, estatua, padrao, oliveira, cancela)."""
s = open('motor_v1.js', encoding='utf-8').read()
def troca(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)

# --- montar(VILA): tudo passa a viver dentro de uma funcao que se pode desmontar ---
troca('const W = VILA.W, H = VILA.H;', 'function montar(VILA){\nconst AC = new AbortController(), SIG = {signal: AC.signal}, fins = []; let vivo = true;\nconst W = VILA.W, H = VILA.H;')
troca('p.foco = [p.x + Math.floor(p.w / 2), p.y + p.h];', 'p.foco = [p.x + (p.px != null ? p.px : Math.floor(p.w / 2)), p.y + p.h];')
troca('G.forEach(c => { if (c.tipo === "agua" || c.tipo === "vinha") c.bloq = true; });',
      '(VILA.arv2 || []).forEach(([x0, y0, x1, y1]) => { for (let by = y0; by < y1; by += 2) for (let bx = x0; bx < x1; bx += 2){ const cs = [cel(bx, by), cel(bx + 1, by), cel(bx, by + 1), cel(bx + 1, by + 1)];\n'
      '  if (cs.every(c => c && c.tipo === "erva" && !c.bloq && !c.porta)){ cs.forEach(c => { c.arv = true; c.bloq = true; }); cs[0].arvG = true; } } });\n'
      'G.forEach(c => { if (c.tipo === "agua" || c.tipo === "vinha") c.bloq = true; });')
troca('let selecionado = 1;', 'let selecionado = ITENS[0].n;')
troca('`<option value="${id}"${id === VILA.id ? "" : " disabled"}>${i + 1}. ${nome}${id === VILA.id ? "" : " (por desenhar)"}</option>`', '`<option value="${id}"${VILAS[id] ? "" : " disabled"}>${i + 1}. ${nome}${VILAS[id] ? "" : " (por desenhar)"}</option>`')
troca('$("sel-vila").value = VILA.id;', '$("sel-vila").value = VILA.id;\n$("sel-vila").addEventListener("change", e => { const id = e.target.value; if (VILAS[id] && id !== VILA.id) setTimeout(() => abrir(id), 0); });')
troca('$("t-nome").textContent = VILA.nome;', '$("t-nome").textContent = VILA.nome; $("v-nota").textContent = VILA.nota || "";')
troca('const render = new THREE.WebGLRenderer({canvas: tela, antialias: false});', 'const render = new THREE.WebGLRenderer({canvas: tela, antialias: false});\n  fins.push(() => { render.dispose(); if (render.forceContextLoss) render.forceContextLoss(); });')

# --- texturas de telhado por tipo ---
troca('  /* calçada portuguesa: um losango de basalto', '  const telhaCor = (base, esc, cla) => tex(base, g => { g.fillStyle = esc; for (let y = 3; y < 16; y += 4) g.fillRect(0, y, 16, 1); for (let y = 0; y < 16; y += 4) for (let x = (y / 4 % 2) * 2; x < 16; x += 4) g.fillRect(x, y, 1, 3); pontos(g, cla, 8, 61, 2, 1); });\n  TEX.telhaVerm = telhaCor("#d8433a", "#b02e2a", "#ee6a5c"); TEX.telhaAzul = telhaCor("#3d7be0", "#2a5cb4", "#6b9df0");\n  /* calçada portuguesa: um losango de basalto')

# --- fora da planta: generico, a partir do que esta na borda ---
i = s.index('  plano(-B, 22, 0, 28, -.32, TEX.agua);'); j = s.index("  { const fora = [], rua = [];")
s = s[:i] + '''  const borda = (x, y) => { const fx = x < 0 || x >= W, fy = y < 0 || y >= H; return fx && fy ? null : cel(Math.min(W - 1, Math.max(0, x)), Math.min(H - 1, Math.max(0, y))); };
  const foraRio = (x, y) => { const b = borda(x, y); return !!b && (b.tipo === "agua" || b.tipo === "areia"); };
  const foraRua = (x, y) => { const b = borda(x, y); return !!b && !!b.saida; };
  { const rios = []; for (let y = -B; y < H + B; y++) for (let x = -B; x < W + B; x++){ if (x >= 0 && y >= 0 && x < W && y < H) continue; const b = borda(x, y); if (b && b.tipo === "agua") rios.push([x, y]); }
    if (rios.length){ const m = new THREE.InstancedMesh(caixa, new THREE.MeshLambertMaterial({map: TEX.agua}), rios.length); rios.forEach(([x, y], k) => { M4.makeTranslation(x + .5, -.32, y + .5); m.setMatrixAt(k, M4); }); cena.add(m); } }
''' + s[j:]
troca("  { const fora = [], rua = [];", "  { const fora = [], rua = [], terra = [];")
troca("(foraRua(x, y) ? rua : fora).push([x, y]);", '(foraRua(x, y) ? (borda(x, y).tipo === "caminho" ? terra : rua) : fora).push([x, y]);')
troca("    VILA._fora = fora;", "    if (terra.length){ const m = new THREE.InstancedMesh(caixa, new THREE.MeshLambertMaterial({map: TEX.caminho}), terra.length); terra.forEach(([x, y], k) => { M4.makeTranslation(x + .5, 0, y + .5); m.setMatrixAt(k, M4); }); cena.add(m); }\n    VILA._fora = fora;")

# --- arvores: uma por mosaico (versao 1) ou uma grande por bloco de 2x2 (regras do jogo) ---
troca("{ const dentro = G.filter(c => c.arv).map(c => [c.x, c.y]), todas = dentro.concat(VILA._fora.filter(([x, y]) => acaso(x, y, 3) < .8));",
      "{ const grande = !!VILA.arv2, todas = grande\n      ? G.filter(c => c.arvG).map(c => [c.x + .5, c.y + .5, 1.85]).concat(VILA._fora.filter(([x, y]) => !(x & 1) && !(y & 1)).map(([x, y]) => [x + .5, y + .5, 1.85]))\n      : G.filter(c => c.arv).map(c => [c.x, c.y, 1]).concat(VILA._fora.filter(([x, y]) => acaso(x, y, 3) < .8).map(([x, y]) => [x, y, 1]));")
troca("todas.forEach(([x, y], i) => { const s = .9 + acaso(x, y, 5) * .3; P.set(x + .5 + (acaso(x, y, 1) - .5) * .2, 0, y + .5 + (acaso(x, y, 2) - .5) * .2); E.set(s, s + acaso(x, y, 9) * .25, s);",
      "todas.forEach(([x, y, k], i) => { const ax = Math.floor(x), ay = Math.floor(y), s = (.9 + acaso(ax, ay, 5) * .3) * k; P.set(x + .5 + (acaso(ax, ay, 1) - .5) * .2, 0, y + .5 + (acaso(ax, ay, 2) - .5) * .2); E.set(s, (s + acaso(ax, ay, 9) * .25) * (k > 1 ? .82 : 1), s);")

# --- paredes: marcas por cima da porta ---
troca("    return textura(c, false);\n  }\n  function telhado(grupo, x0, x1, z0, z1, y0, rh, mEmpena){",
      '''    if (o.bola){ const x = Math.round(o.portaX * 16), y = ch - 27;        // bola vermelha e branca: a marca do Centro
      g.fillStyle = "#20202a"; g.fillRect(x - 4, y - 4, 8, 8); g.fillStyle = "#d8433a"; g.fillRect(x - 3, y - 3, 6, 3); g.fillStyle = "#f4f0e6"; g.fillRect(x - 3, y + 1, 6, 2); g.fillRect(x - 1, y - 1, 2, 2); }
    if (o.tabuleta){ const x = Math.round(o.portaX * 16), y = ch - 28; g.fillStyle = "#2a5cb4"; g.fillRect(x - 8, y - 3, 16, 6); g.fillStyle = "#f4f0e6"; g.fillRect(x - 6, y - 1, 12, 2); }
    if (o.escudo){ const x = Math.round(o.portaX * 16), y = ch - 26; g.fillStyle = "#f4f0e6"; g.fillRect(x - 3, y - 3, 6, 6); g.fillStyle = "#3d6fd0"; [[0, -2], [-2, 0], [0, 0], [2, 0], [0, 2]].forEach(([dx, dy]) => g.fillRect(x + dx - 1, y + dy, 1, 1)); }
    return textura(c, false);
  }
  function telhado(grupo, x0, x1, z0, z1, y0, rh, mEmpena, tx){''')
troca("new THREE.MeshLambertMaterial({map: TEX.telha, side: THREE.DoubleSide})", "new THREE.MeshLambertMaterial({map: tx || TEX.telha, side: THREE.DoubleSide})")

# --- predios ---
i = s.index("  function erguer(p){"); j = s.index("  VILA.predios.forEach(erguer);")
s = s[:i] + '''  function castelo(p){
    const g = new THREE.Group(), x0 = p.x + .35, x1 = p.x + p.w - .35, z0 = p.y + .6, z1 = p.y + p.h - .25, hM = 2, cor = 0xa8a49b, esc = 0x8d897f;
    const cx = (w, h, d, c, x, y, z) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat(c)); m.position.set(x, y, z); g.add(m); return m; };
    cx(x1 - x0 - 1, .05, z1 - z0 - 1, 0xc2a468, (x0 + x1) / 2, .03, (z0 + z1) / 2);                               // patio de terra
    [[(x0 + x1) / 2, z0, x1 - x0, .6], [(x0 + x1) / 2, z1, x1 - x0, .6], [x0, (z0 + z1) / 2, .6, z1 - z0], [x1, (z0 + z1) / 2, .6, z1 - z0]].forEach(([x, z, w, d]) => {
      cx(w, hM, d, cor, x, hM / 2, z);
      const n = Math.floor(Math.max(w, d)); for (let k = 0; k < n; k++){ const t = (k + .5) / n - .5; cx(w > d ? .45 : .62, .3, w > d ? .62 : .45, esc, x + (w > d ? t * w : 0), hM + .15, z + (w > d ? 0 : t * d)); } });
    const dX = p.x + (p.px != null ? p.px : p.w / 2) + .5;
    const torre = (x, z, l, h) => { cx(l, h, l, cor, x, h / 2, z); cx(l + .2, .14, l + .2, esc, x, h - .25, z); [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(([a, b]) => cx(.42, .34, .42, esc, x + a * (l / 2 - .21), h + .17, z + b * (l / 2 - .21))); };
    [[x0, z0], [x1, z0], [x0, z1], [x1, z1], [x0, (z0 + z1) / 2], [x1, (z0 + z1) / 2], [dX - 1.6, z1], [dX + 1.6, z1]].forEach(([x, z]) => torre(x, z, 1.6, 3.1));   // oito torres
    torre((x0 + x1) / 2, z0 + (z1 - z0) * .42, 3, 5.4);                                                              // torre de menagem
    cx(1.25, 1.55, .2, 0x3a2a1a, dX, .78, z1 + .28); cx(1.5, .2, .24, esc, dX, 1.65, z1 + .28);                     // porta
    cx(.07, 1.5, .07, 0x6e6a60, (x0 + x1) / 2, 6.3, z0 + (z1 - z0) * .42); cx(.8, .5, .04, 0xf4f0e6, (x0 + x1) / 2 + .44, 6.75, z0 + (z1 - z0) * .42);
    cx(.1, .34, .05, 0xc84030, (x0 + x1) / 2 + .44, 6.75, z0 + (z1 - z0) * .42 + .01); cx(.34, .1, .05, 0xc84030, (x0 + x1) / 2 + .44, 6.75, z0 + (z1 - z0) * .42 + .01);   // bandeira da Ordem
    g.traverse(o => { if (o.isMesh){ o.userData.n = p.n; alvos.push(o); } });
    cena.add(g); p.topo = 7.4;
  }
  function erguer(p){
    if (p.tipo === "castelo") return castelo(p);
    const g = new THREE.Group(), lab = p.tipo === "lab", igr = p.tipo === "igreja", cap = p.tipo === "capela" || igr, paco = p.tipo === "paco", pc = p.tipo === "centro", loja = p.tipo === "loja";
    const gran = lab || !!p.granito, fundo = p.fundo || p.h;
    const alt = lab ? 2.3 : igr ? 3.1 : cap ? 2.4 : paco ? 2.9 : pc || loja ? 2.05 : 1.7, lw = p.w - .3, lz = fundo - .55, cx = p.x + p.w / 2, cz = p.y + p.h - fundo / 2 + .12;
    const dX = p.px != null ? p.px + .35 : lw / 2, longe = l => l.filter(jx => Math.abs(jx - dX) > 1);
    const jan = lab ? [.8, 1.9, lw - 1.9, lw - .8] : cap ? [] : paco ? longe([.9, 2.5, lw - 2.5, lw - .9]) : p.w >= 5 ? longe([.9, lw / 2, lw - .9]) : [lw - .9];
    const frente = new THREE.MeshLambertMaterial({map: texParede(lw, alt, {granito: gran, barra: p.barra, porta: p.porta, portaX: dX, janelas: jan, arco: cap || paco, emblema: lab, bola: pc, tabuleta: loja, escudo: !!p.escudo})});
    const ladoT = new THREE.MeshLambertMaterial({map: texParede(lz, alt, {granito: gran, barra: p.barra, janelas: lab || cap || paco ? [lz / 2] : []})});
    const tras = new THREE.MeshLambertMaterial({map: texParede(lw, alt, {granito: gran, barra: p.barra})}), liso = mat(gran ? 0xa8a49b : 0xf4f0e6);
    paredes.push(frente, ladoT, tras);
    const corpo = new THREE.Mesh(new THREE.BoxGeometry(lw, alt, lz), [ladoT, ladoT, liso, liso, frente, tras]); corpo.position.set(cx, alt / 2, cz); g.add(corpo);
    telhado(g, cx - lw / 2 - .22, cx + lw / 2 + .22, cz - lz / 2 - .25, cz + lz / 2 + .3, alt - .05, cap ? lz * .28 : paco ? lz * .3 : lz * .42, liso, pc ? TEX.telhaVerm : loja ? TEX.telhaAzul : null);
    const caixaG = (w, h, d, c, x, y, z) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat(c)); m.position.set(x, y, z); g.add(m); return m; };
    let extra = 1.2;
    if (lab) caixaG(.55, 1.1, .55, 0x8d897f, cx + lw / 2 - .9, alt + .75, cz - .4);
    if (paco){ extra = 3; [.12, .32, .5, .68, .88].forEach(t => { const x = cx - lw / 2 + lw * t; caixaG(.42, 2.6, .42, 0xb5533c, x, alt + 1.5, cz - lz * .12); caixaG(.56, .16, .56, 0x8a3a2a, x, alt + 2.85, cz - lz * .12); }); }
    if (igr){ extra = 3.6; const tx0 = cx - lw / 2 + .8, tz = cz + lz / 2 - .8; caixaG(1.5, alt + 2.2, 1.5, 0xa8a49b, tx0, (alt + 2.2) / 2, tz); caixaG(.5, .6, 1.54, 0x2a2a30, tx0, alt + 1.5, tz);
      const pi = new THREE.Mesh(new THREE.ConeGeometry(1.15, 1.1, 4), mat(0x8d897f)); pi.rotation.y = Math.PI / 4; pi.position.set(tx0, alt + 2.75, tz); g.add(pi); }
    else if (cap){
      extra = 2; caixaG(1.3, 1.25, .3, gran ? 0xa8a49b : 0xf4f0e6, cx, alt + .6, cz + lz / 2 - .1); caixaG(.42, .55, .34, 0x2a2a30, cx, alt + .7, cz + lz / 2 - .1); caixaG(.22, .26, .36, 0xd9a633, cx, alt + .68, cz + lz / 2 - .1);
      caixaG(.1, .55, .1, 0x6e6a60, cx, alt + 1.5, cz + lz / 2 - .1); caixaG(.36, .1, .1, 0x6e6a60, cx, alt + 1.58, cz + lz / 2 - .1);
    }
    g.traverse(o => { if (o.isMesh){ o.userData.n = p.n; alvos.push(o); } });
    cena.add(g); p.topo = alt + extra;
  }
''' + s[j:]

# --- objetos novos ---
troca('    else if (o.tipo === "correio"){', '''    else if (o.tipo === "muro"){ caixaEm(1, 1.5, .6, 0xa8a49b, x, .75, z); [-.3, .3].forEach(dx => caixaEm(.3, .28, .6, 0x8d897f, x + dx, 1.64, z)); if (/^AQUI/.test(o.texto || "")) caixaEm(1, .5, .05, 0xe9e4d8, x, .95, z + .31); }
    else if (o.tipo === "estatua"){ caixaEm(.74, .6, .74, 0x8d897f, x, .3, z); caixaEm(.36, .8, .28, 0x6e7a70, x, 1, z); caixaEm(.24, .24, .24, 0x6e7a70, x, 1.52, z); caixaEm(.06, .95, .06, 0xbfc7c9, x + .27, 1, z + .06); caixaEm(.3, .42, .06, 0x9aa5a0, x - .22, .95, z + .15); }
    else if (o.tipo === "padrao"){ [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(([a, b]) => caixaEm(.12, 1.25, .12, 0xa8a49b, x + a * .36, .62, z + b * .36)); const t = new THREE.Mesh(new THREE.ConeGeometry(.78, .7, 4), mat(0x8d897f)); t.rotation.y = Math.PI / 4; t.position.set(x, 1.6, z); cena.add(t); caixaEm(.08, .7, .08, 0x8d897f, x, .35, z); caixaEm(.34, .08, .08, 0x8d897f, x, .55, z); }
    else if (o.tipo === "oliveira"){ const tr = new THREE.Mesh(new THREE.CylinderGeometry(.12, .2, .7, 6), mat(0x6e5a44)); tr.position.set(x, .35, z); cena.add(tr); const co = new THREE.Mesh(new THREE.IcosahedronGeometry(.6, 0), mat(0x7d9a5a)); co.position.set(x, 1.1, z); cena.add(co); caixaEm(.9, .14, .9, 0xa8a49b, x, .07, z); }
    else if (o.tipo === "cancela"){ [-.42, .42].forEach(dx => caixaEm(.1, .7, .1, 0x7a5530, x + dx, .35, z)); caixaEm(1, .14, .08, 0xc84030, x, .6, z); caixaEm(.3, .15, .09, 0xf4f0e6, x, .6, z); }
    else if (o.tipo === "correio"){''')
troca('c.obj && c.obj.tipo === "nevoeiro" ? "#f2f4f6" : COR[c.tipo]', 'c.obj && c.obj.tipo === "nevoeiro" ? "#f2f4f6" : c.obj && c.obj.tipo === "muro" ? "#8d897f" : COR[c.tipo]')

# --- planta pequena com a proporcao certa, camara que se ajusta ao tamanho ---
troca('mm.width = W; mm.height = H;', 'mm.width = W; mm.height = H;\n  { const k = Math.min(88 / W, 68 / H); mm.style.width = `calc(${(W * k).toFixed(1)}*var(--u))`; mm.style.height = `calc(${(H * k).toFixed(1)}*var(--u))`; }')
troca('return Math.min(108, Math.max(52, 82 / a)); }', 'return Math.min(150, Math.max((H > W ? 1.8 : 1.53) * H, 1.864 * W / a)); }')
troca('Math.min(110, ', 'Math.min(160, ', 3)

# --- desmontar: escutadores da janela, observador e ciclo ---
troca('if (k === "shift") teclas.add("shift"); else if (TECLA[k]){ e.preventDefault(); teclas.delete(TECLA[k]); teclas.add(TECLA[k]); } });', 'if (k === "shift") teclas.add("shift"); else if (TECLA[k]){ e.preventDefault(); teclas.delete(TECLA[k]); teclas.add(TECLA[k]); } }, SIG);')
troca('else if (TECLA[k]) teclas.delete(TECLA[k]); });', 'else if (TECLA[k]) teclas.delete(TECLA[k]); }, SIG);')
troca('addEventListener("blur", () => { teclas.clear(); toqueDir = null; });', 'addEventListener("blur", () => { teclas.clear(); toqueDir = null; }, SIG);')
troca('new ResizeObserver(() => { medir(); if (modo === "mapa" && !voo) aplicar(); }).observe(palco);', '{ const ro = new ResizeObserver(() => { medir(); if (modo === "mapa" && !voo) aplicar(); }); ro.observe(palco); fins.push(() => ro.disconnect()); }')
troca('  function ciclo(agora){\n', '  function ciclo(agora){\n    if (!vivo) return;\n')
troca('window.plantaEstado = () => ({x: jog.c.x,', 'window.plantaEstado = () => ({vila: VILA.id, itens: ITENS.length, x: jog.c.x,')
i = s.index('try { if (!window.THREE) throw new Error("sem biblioteca 3D"); iniciar3D(); }')
s = s.rstrip() + '''
return () => { vivo = false; AC.abort(); fins.forEach(f => { try { f(); } catch (e){} }); };
}
const MOLDE = $("app").innerHTML; let parar = null;
function abrir(id){ if (parar) parar(); $("app").innerHTML = MOLDE; $("app").classList.remove("jogo"); parar = montar(VILAS[id]); }
abrir(INICIAL);
'''
open('motor.js', 'w', encoding='utf-8').write(s); print('motor.js', len(s))

h = open('cima_v1.html', encoding='utf-8').read()
def th(a, b):
    global h
    assert h.count(a) == 1, (h.count(a), a); h = h.replace(a, b)
th('PLANTA DE TESTE · VERSÃO 1', 'PLANTAS DE TESTE · VERSÃO 3')
th('<p class="ideia" id="v-real"></p>', '<p class="ideia" id="v-real"></p>\n    <p class="ideia" id="v-nota"></p>')
th('<span class="mos" style="background:#6b8f3a"></span><span>Vinha em socalcos (não se atravessa)</span>', '<span class="mos" style="background:#6b8f3a"></span><span>Vinha em socalcos (não se atravessa)</span>\n      <span class="mos" style="background:#2f7d3a"></span><span>Mata (não se atravessa)</span>\n      <span class="mos" style="background:#8d897f"></span><span>Muralha e castelo de granito (formas novas)</span>')
open('cima.html', 'w', encoding='utf-8').write(h)
