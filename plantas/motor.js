const $ = id => document.getElementById(id);
const LOCALIDADES = [["entre", "Entre-os-Rios"], ["guim", "Guimarães"], ["braga", "Braga"], ["vreal", "Vila Real"], ["brag", "Bragança"], ["miranda", "Miranda do Douro"], ["regua", "Peso da Régua"], ["porto", "Porto"], ["aveiro", "Aveiro"], ["viseu", "Viseu"], ["guarda", "Guarda"], ["coimbra", "Coimbra"], ["leiria", "Leiria"], ["santar", "Santarém"], ["lisboa", "Lisboa"], ["setubal", "Setúbal"], ["evora", "Évora"], ["beja", "Beja"], ["faro", "Faro"], ["lagos", "Lagos"], ["sagres", "Sagres"], ["viana", "Viana do Castelo"], ["cbranco", "Castelo Branco"], ["portal", "Portalegre"]];
function montar(VILA){
const AC = new AbortController(), SIG = {signal: AC.signal}, fins = []; let vivo = true;
const W = VILA.W, H = VILA.H;

/* ---------- grelha ---------- */
const G = [];
for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) G.push({x, y, tipo: "erva", bloq: false, obj: null, predio: 0, porta: 0, arv: false, saida: null});
const cel = (x, y) => x >= 0 && y >= 0 && x < W && y < H ? G[y * W + x] : null;
VILA.mosaicos.forEach(([t, x0, y0, x1, y1]) => { for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) cel(x, y).tipo = t; });
VILA.predios.forEach(p => {
  for (let y = p.y; y < p.y + p.h; y++) for (let x = p.x; x < p.x + p.w; x++){ const c = cel(x, y); c.predio = p.n; c.bloq = true; }
  p.foco = [p.x + (p.px != null ? p.px : Math.floor(p.w / 2)), p.y + p.h]; cel(p.foco[0], p.foco[1]).porta = p.n;
  p.area = [p.x, p.y, p.x + p.w - 1, p.y + p.h - 1];
});
VILA.objetos.forEach(o => { if (Number.isInteger(o.x)){ const c = cel(o.x, o.y); c.obj = o; c.bloq = true; } });
VILA.saidas.forEach(s => { for (let y = s.y0; y <= s.y1; y++) for (let x = s.x0; x <= s.x1; x++) cel(x, y).saida = s; });
const acaso = (x, y, s) => { let v = (x * 73856093) ^ (y * 19349663) ^ ((s || 0) * 83492791); v = (v ^ (v >>> 13)) * 1274126177; return ((v ^ (v >>> 16)) >>> 0) / 4294967296; };
VILA.arvores.forEach(([x0, y0, x1, y1, d]) => { for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++){ const c = cel(x, y); if (c.tipo === "erva" && !c.bloq && !c.porta && acaso(x, y, 7) < d){ c.arv = true; c.bloq = true; } } });
(VILA.arv2 || []).forEach(([x0, y0, x1, y1]) => { for (let by = y0; by < y1; by += 2) for (let bx = x0; bx < x1; bx += 2){ const cs = [cel(bx, by), cel(bx + 1, by), cel(bx, by + 1), cel(bx + 1, by + 1)];
  if (cs.every(c => c && c.tipo === "erva" && !c.bloq && !c.porta)){ cs.forEach(c => { c.arv = true; c.bloq = true; }); cs[0].arvG = true; } } });
G.forEach(c => { if (c.tipo === "agua" || c.tipo === "vinha") c.bloq = true; });
const ITENS = VILA.predios.concat(VILA.sitios).sort((a, b) => a.n - b.n), porN = Object.fromEntries(ITENS.map(i => [i.n, i]));

/* ---------- painel ---------- */
let selecionado = ITENS[0].n;
$("sel-vila").innerHTML = LOCALIDADES.map(([id, nome], i) => `<option value="${id}"${VILAS[id] ? "" : " disabled"}>${i + 1}. ${nome}${VILAS[id] ? "" : " (por desenhar)"}</option>`).join("");
$("sel-vila").value = VILA.id;
$("sel-vila").addEventListener("change", e => { const id = e.target.value; if (VILAS[id] && id !== VILA.id) setTimeout(() => abrir(id), 0); });
$("v-ideia").textContent = VILA.ideia; $("v-real").textContent = VILA.real; $("t-nome").textContent = VILA.nome; $("v-nota").textContent = VILA.nota || "";
$("lista").innerHTML = ITENS.map(i => `<li><button type="button" data-n="${i.n}"><span class="num">${i.n}</span><span>${i.nome}</span></button></li>`).join("");
$("saidas").innerHTML = VILA.saidas.map(s => `<li><span class="lado">${s.lado.toUpperCase()}</span><span>${s.texto}</span></li>`).join("");
function mostrar(n){
  selecionado = n; const i = porN[n];
  $("d-num").textContent = n; $("d-nome").textContent = i.nome; $("d-tipo").textContent = i.desc;
  $("d-hist").textContent = i.hist; $("d-real").textContent = i.real; $("d-jogo").textContent = i.jogo;
  document.querySelectorAll("#lista button").forEach(b => b.setAttribute("aria-current", +b.dataset.n === n ? "true" : "false"));
}
let aoEscolher = () => {};
function escolher(n){ mostrar(n); aoEscolher(n); }
mostrar(selecionado);
$("lista").addEventListener("click", ev => { const b = ev.target.closest("button[data-n]"); if (b) escolher(+b.dataset.n); });
function vizinho(d){ const k = ITENS.findIndex(i => i.n === selecionado); escolher(ITENS[(k + d + ITENS.length) % ITENS.length].n); }
$("btn-ant").addEventListener("click", () => vizinho(-1)); $("btn-seg").addEventListener("click", () => vizinho(1));

/* ---------- cena 3D ---------- */
function iniciar3D(){
  const tela = $("mapa"), palco = $("palco"), caixaRot = $("rotulos"), placa = $("placa");
  const render = new THREE.WebGLRenderer({canvas: tela, antialias: false});
  fins.push(() => { render.dispose(); if (render.forceContextLoss) render.forceContextLoss(); });
  const cena = new THREE.Scene(), COR_FUNDO = 0x2f6f3a;
  cena.background = new THREE.Color(COR_FUNDO);
  const cam = new THREE.PerspectiveCamera(34, 1, .5, 400);
  const hem = new THREE.HemisphereLight(0xffffff, 0x8aa0b0, .82); cena.add(hem);
  const sol = new THREE.DirectionalLight(0xffffff, .42); sol.position.set(-40, 70, 30); cena.add(sol);

  /* texturas em píxeis, desenhadas aqui: 16 píxeis por mosaico */
  function semente(n){ let s = n; return () => (s = (s * 1103515245 + 12345) & 0x7fffffff) / 0x7fffffff; }
  function lona(w, h){ const c = document.createElement("canvas"); c.width = w; c.height = h; return [c, c.getContext("2d")]; }
  function textura(c, repetir){ const t = new THREE.CanvasTexture(c); t.magFilter = THREE.NearestFilter; t.minFilter = THREE.NearestFilter; t.generateMipmaps = false; if (repetir) t.wrapS = t.wrapT = THREE.RepeatWrapping; return t; }
  function tex(base, pintar){ const [c, g] = lona(16, 16); g.fillStyle = base; g.fillRect(0, 0, 16, 16); pintar(g); return textura(c, true); }
  const pontos = (g, cor, n, s, w, h) => { const r = semente(s); g.fillStyle = cor; for (let i = 0; i < n; i++) g.fillRect(Math.floor(r() * 16), Math.floor(r() * 16), w || 1, h || 1); };
  const TEX = {
    erva:    tex("#6cc050", g => { pontos(g, "#58a843", 9, 3, 2, 1); pontos(g, "#58a843", 6, 8, 1, 2); pontos(g, "#86d268", 7, 5); }),
    alta:    tex("#3f9540", g => { pontos(g, "#2a6f30", 16, 7, 1, 3); pontos(g, "#62bd58", 12, 2, 1, 1); }),
    flores:  tex("#6cc050", g => { pontos(g, "#58a843", 8, 3, 2, 1); pontos(g, "#f4f0e6", 5, 31, 2, 2); pontos(g, "#e8604a", 5, 32, 2, 2); pontos(g, "#f2c94c", 4, 33); }),
    areia:   tex("#e6d79c", g => { pontos(g, "#cfc083", 10, 11); pontos(g, "#f3e8b8", 6, 12); }),
    caminho: tex("#d9bd84", g => { pontos(g, "#c2a468", 10, 13); pontos(g, "#e8d2a0", 6, 14, 2, 1); }),
    ponte:   tex("#a9a59c", g => { g.fillStyle = "#8d897f"; g.fillRect(0, 0, 16, 1); g.fillRect(0, 8, 16, 1); g.fillRect(5, 0, 1, 8); g.fillRect(12, 0, 1, 8); g.fillRect(2, 8, 1, 8); g.fillRect(9, 8, 1, 8); pontos(g, "#bdb9b0", 8, 41, 2, 1); }),
    cais:    tex("#b98a55", g => { g.fillStyle = "#8c6238"; for (let y = 3; y < 16; y += 4) g.fillRect(0, y, 16, 1); g.fillRect(0, 0, 1, 16); g.fillRect(8, 0, 1, 16); }),
    vinha:   tex("#8a6a48", g => { g.fillStyle = "#4f8f3a"; g.fillRect(0, 2, 16, 4); g.fillRect(0, 10, 16, 4); pontos(g, "#6fb04e", 10, 51); g.fillStyle = "#3a6f2c"; g.fillRect(0, 6, 16, 1); g.fillRect(0, 14, 16, 1); }),
    agua:    tex("#3f93da", g => { pontos(g, "#7fbcf0", 5, 18, 3, 1); pontos(g, "#2f7fc4", 4, 19, 3, 1); }),
    telha:   tex("#c9553c", g => { g.fillStyle = "#a8402c"; for (let y = 3; y < 16; y += 4) g.fillRect(0, y, 16, 1); for (let y = 0; y < 16; y += 4) for (let x = (y / 4 % 2) * 2; x < 16; x += 4) g.fillRect(x, y, 1, 3); pontos(g, "#de7557", 8, 61, 2, 1); })
  };
  const telhaCor = (base, esc, cla) => tex(base, g => { g.fillStyle = esc; for (let y = 3; y < 16; y += 4) g.fillRect(0, y, 16, 1); for (let y = 0; y < 16; y += 4) for (let x = (y / 4 % 2) * 2; x < 16; x += 4) g.fillRect(x, y, 1, 3); pontos(g, cla, 8, 61, 2, 1); });
  TEX.telhaVerm = telhaCor("#d8433a", "#b02e2a", "#ee6a5c"); TEX.telhaAzul = telhaCor("#3d7be0", "#2a5cb4", "#6b9df0");
  /* calçada portuguesa: um losango de basalto por cada 2×2 mosaicos, como na textura do jogo */
  { const PALC = ["#eae5da", "#dcd5c7", "#bfbbb4", "#4a4b50", "#383940"];
    for (let qy = 0; qy < 2; qy++) for (let qx = 0; qx < 2; qx++){
      const [c, g] = lona(16, 16);
      for (let y = 0; y < 16; y++) for (let x = 0; x < 16; x++){
        const cx = (qx * 16 + x) >> 1, cy = (qy * 16 + y) >> 1, d = Math.abs(cx - 7.5) + Math.abs(cy - 7.5), h = Math.floor(acaso(cx, cy, 32) * 60);
        g.fillStyle = PALC[d === 7 || d === 8 ? (h % 5 ? 3 : 4) : d === 1 ? 3 : d <= 4 ? (h % 3 ? 2 : 1) : (h % 4 > 1 ? 0 : h % 4 ? 1 : 2)]; g.fillRect(x, y, 1, 1);
      }
      TEX["calcada" + qx + qy] = textura(c, true);
    } }
  const LADO = {erva: 0x8a6a48, alta: 0x8a6a48, flores: 0x8a6a48, areia: 0xc8b878, caminho: 0xa98858, ponte: 0x7f7b72, cais: 0x7a5530, vinha: 0x6e5438, agua: 0x2f6fb0, calcada: 0x9c9c94};
  const chave = c => c.tipo === "calcada" ? "calcada" + (c.x & 1) + (c.y & 1) : c.tipo;

  /* chão: um bloco por mosaico */
  const caixa = new THREE.BoxGeometry(1, 1, 1); caixa.translate(0, -.5, 0);
  const M4 = new THREE.Matrix4(), grupos = {};
  G.forEach(c => { (grupos[chave(c)] = grupos[chave(c)] || []).push(c); });
  const ALT = c => c.tipo === "agua" ? -.32 : c.tipo === "areia" ? -.1 : c.tipo === "ponte" || c.tipo === "cais" ? .06 : 0;
  Object.keys(grupos).forEach(k => {
    const lista = grupos[k], tipo = lista[0].tipo, lado = new THREE.MeshLambertMaterial({color: LADO[tipo]}), topo = new THREE.MeshLambertMaterial({map: TEX[k]});
    const m = new THREE.InstancedMesh(caixa, [lado, lado, topo, lado, lado, lado], lista.length);
    lista.forEach((c, i) => { M4.makeTranslation(c.x + .5, ALT(c), c.y + .5); m.setMatrixAt(i, M4); });
    cena.add(m);
  });
  /* fora da planta: os rios continuam, as estradas saem, o resto é mata */
  function plano(x0, z0, x1, z1, y, tx, cor){
    const g = new THREE.PlaneGeometry(x1 - x0, z1 - z0); g.rotateX(-Math.PI / 2);
    let mat; if (tx){ const t = tx.clone(); t.needsUpdate = true; t.repeat.set(x1 - x0, z1 - z0); mat = new THREE.MeshLambertMaterial({map: t}); } else mat = new THREE.MeshLambertMaterial({color: cor});
    const m = new THREE.Mesh(g, mat); m.position.set((x0 + x1) / 2, y, (z0 + z1) / 2); cena.add(m); return m;
  }
  const B = 14;
  plano(-80, -80, W + 80, H + 80, -.36, null, 0x2f7d3a);
  const borda = (x, y) => { const fx = x < 0 || x >= W, fy = y < 0 || y >= H; return fx && fy ? null : cel(Math.min(W - 1, Math.max(0, x)), Math.min(H - 1, Math.max(0, y))); };
  const foraRio = (x, y) => { const b = borda(x, y); return !!b && (b.tipo === "agua" || b.tipo === "areia"); };
  const foraRua = (x, y) => { const b = borda(x, y); return !!b && !!b.saida; };
  { const rios = []; for (let y = -B; y < H + B; y++) for (let x = -B; x < W + B; x++){ if (x >= 0 && y >= 0 && x < W && y < H) continue; const b = borda(x, y); if (b && b.tipo === "agua") rios.push([x, y]); }
    if (rios.length){ const m = new THREE.InstancedMesh(caixa, new THREE.MeshLambertMaterial({map: TEX.agua}), rios.length); rios.forEach(([x, y], k) => { M4.makeTranslation(x + .5, -.32, y + .5); m.setMatrixAt(k, M4); }); cena.add(m); } }
  { const fora = [], rua = [], terra = [];
    for (let y = -B; y < H + B; y++) for (let x = -B; x < W + B; x++){
      if (x >= 0 && y >= 0 && x < W && y < H) continue;
      if (foraRio(x, y)) continue;
      (foraRua(x, y) ? (borda(x, y).tipo === "caminho" ? terra : rua) : fora).push([x, y]);
    }
    const mErva = new THREE.InstancedMesh(caixa, new THREE.MeshLambertMaterial({color: 0x3a8a40}), fora.length);
    fora.forEach(([x, y], i) => { M4.makeTranslation(x + .5, 0, y + .5); mErva.setMatrixAt(i, M4); }); cena.add(mErva);
    [0, 1, 2, 3].forEach(q => { const l = rua.filter(([x, y]) => (x & 1) === (q & 1) && (y & 1) === (q >> 1)); if (!l.length) return;
      const m = new THREE.InstancedMesh(caixa, new THREE.MeshLambertMaterial({map: TEX["calcada" + (q & 1) + (q >> 1)]}), l.length);
      l.forEach(([x, y], i) => { M4.makeTranslation(x + .5, 0, y + .5); m.setMatrixAt(i, M4); }); cena.add(m); });
    if (terra.length){ const m = new THREE.InstancedMesh(caixa, new THREE.MeshLambertMaterial({map: TEX.caminho}), terra.length); terra.forEach(([x, y], k) => { M4.makeTranslation(x + .5, 0, y + .5); m.setMatrixAt(k, M4); }); cena.add(m); }
    VILA._fora = fora;
  }

  /* árvores: pinheiros de dois andares, um por mosaico */
  { const grande = !!VILA.arv2, todas = grande
      ? G.filter(c => c.arvG).map(c => [c.x + .5, c.y + .5, 1.85]).concat(VILA._fora.filter(([x, y]) => !(x & 1) && !(y & 1)).map(([x, y]) => [x + .5, y + .5, 1.85]))
      : G.filter(c => c.arv).map(c => [c.x, c.y, 1]).concat(VILA._fora.filter(([x, y]) => acaso(x, y, 3) < .8).map(([x, y]) => [x, y, 1]));
    const tronco = new THREE.CylinderGeometry(.13, .17, .5, 6); tronco.translate(0, .25, 0);
    const copa1 = new THREE.ConeGeometry(.66, 1.05, 7); copa1.translate(0, .95, 0);
    const copa2 = new THREE.ConeGeometry(.48, .95, 7); copa2.translate(0, 1.6, 0);
    const partes = [[tronco, 0x7a5530], [copa1, 0x2f7d3a], [copa2, 0x3b9447]].map(([g, cor]) => new THREE.InstancedMesh(g, new THREE.MeshLambertMaterial({color: cor, flatShading: true}), todas.length));
    const Q = new THREE.Quaternion(), E = new THREE.Vector3(), P = new THREE.Vector3();
    todas.forEach(([x, y, k], i) => { const ax = Math.floor(x), ay = Math.floor(y), s = (.9 + acaso(ax, ay, 5) * .3) * k; P.set(x + .5 + (acaso(ax, ay, 1) - .5) * .2, 0, y + .5 + (acaso(ax, ay, 2) - .5) * .2); E.set(s, (s + acaso(ax, ay, 9) * .25) * (k > 1 ? .82 : 1), s); M4.compose(P, Q, E); partes.forEach(m => m.setMatrixAt(i, M4)); });
    partes.forEach(m => cena.add(m));
  }
  /* vinhas: duas filas de cepas por mosaico */
  { const v = G.filter(c => c.tipo === "vinha"), g = new THREE.BoxGeometry(.92, .32, .22); g.translate(0, .16, 0);
    const m = new THREE.InstancedMesh(g, new THREE.MeshLambertMaterial({color: 0x4f8f3a, flatShading: true}), v.length * 2);
    v.forEach((c, i) => { [.28, .78].forEach((dz, k) => { M4.makeTranslation(c.x + .5, 0, c.y + dz); m.setMatrixAt(i * 2 + k, M4); }); }); cena.add(m);
  }

  /* ---------- prédios ---------- */
  const mat = (cor, extra) => new THREE.MeshLambertMaterial(Object.assign({color: cor, flatShading: true}, extra || {}));
  const paredes = [];           // materiais de parede, para as janelas acenderem à noite
  function texParede(larg, alt, o){
    const cw = Math.round(larg * 16), ch = Math.round(alt * 16), [c, g] = lona(cw, ch), r = semente(cw * 7 + ch);
    if (o.granito){
      g.fillStyle = "#a8a49b"; g.fillRect(0, 0, cw, ch); g.fillStyle = "#8d897f";
      for (let y = 0, k = 0; y < ch; y += 6, k++){ g.fillRect(0, y, cw, 1); for (let x = (k % 2) * 5; x < cw; x += 10) g.fillRect(x, y, 1, 6); }
      g.fillStyle = "#bcb8af"; for (let i = 0; i < cw * ch / 40; i++) g.fillRect(Math.floor(r() * cw), Math.floor(r() * ch), 2, 1);
    } else {
      g.fillStyle = "#f4f0e6"; g.fillRect(0, 0, cw, ch);
      g.fillStyle = "#e4decf"; for (let i = 0; i < cw * ch / 60; i++) g.fillRect(Math.floor(r() * cw), Math.floor(r() * ch), 2, 1);
      g.fillStyle = "#9c988e"; g.fillRect(0, ch - 4, cw, 4); g.fillStyle = "#b6b2a8"; g.fillRect(0, 0, 2, ch); g.fillRect(cw - 2, 0, 2, ch);
      if (o.barra){ g.fillStyle = o.barra; g.fillRect(2, ch - 8, cw - 4, 4); }
    }
    g.fillStyle = "rgba(0,0,0,.2)"; g.fillRect(0, 0, cw, 2);
    (o.janelas || []).forEach(jx => { const x = Math.round(jx * 16) - 5, y = ch - 24;
      g.fillStyle = "#7d796f"; g.fillRect(x - 1, y - 1, 12, 13); g.fillStyle = "#7fb6d8"; g.fillRect(x, y, 10, 11); g.fillStyle = "#b9dcf0"; g.fillRect(x + 1, y + 1, 3, 3);
      g.fillStyle = "#f4f0e6"; g.fillRect(x + 4, y, 2, 11); g.fillRect(x, y + 5, 10, 1); });
    if (o.portaX != null){ const x = Math.round(o.portaX * 16) - 6, y = ch - 19;
      g.fillStyle = "#7d796f"; g.fillRect(x - 1, y - 1, 14, 20); g.fillStyle = o.porta; g.fillRect(x, y, 12, 19);
      g.fillStyle = "rgba(0,0,0,.25)"; g.fillRect(x + 5, y, 1, 19); g.fillRect(x, y + 9, 12, 1); g.fillStyle = "#f2c94c"; g.fillRect(x + 8, y + 10, 2, 2);
      if (o.arco){ g.fillStyle = "#7d796f"; g.fillRect(x - 1, y - 3, 14, 2); g.fillRect(x + 1, y - 5, 10, 2); } }
    if (o.emblema){ const x = Math.round(o.portaX * 16), y = ch - 28;        // folha verde num disco: a marca do laboratório
      g.fillStyle = "#f4f0e6"; g.fillRect(x - 5, y - 4, 10, 7); g.fillStyle = "#2f8f3f"; g.fillRect(x - 3, y - 2, 6, 3); g.fillRect(x - 1, y - 3, 3, 5); g.fillStyle = "#1f5a2a"; g.fillRect(x, y - 2, 1, 4); }
    if (o.bola){ const x = Math.round(o.portaX * 16), y = ch - 27;        // bola vermelha e branca: a marca do Centro
      g.fillStyle = "#20202a"; g.fillRect(x - 4, y - 4, 8, 8); g.fillStyle = "#d8433a"; g.fillRect(x - 3, y - 3, 6, 3); g.fillStyle = "#f4f0e6"; g.fillRect(x - 3, y + 1, 6, 2); g.fillRect(x - 1, y - 1, 2, 2); }
    if (o.tabuleta){ const x = Math.round(o.portaX * 16), y = ch - 28; g.fillStyle = "#2a5cb4"; g.fillRect(x - 8, y - 3, 16, 6); g.fillStyle = "#f4f0e6"; g.fillRect(x - 6, y - 1, 12, 2); }
    if (o.escudo){ const x = Math.round(o.portaX * 16), y = ch - 26; g.fillStyle = "#f4f0e6"; g.fillRect(x - 3, y - 3, 6, 6); g.fillStyle = "#3d6fd0"; [[0, -2], [-2, 0], [0, 0], [2, 0], [0, 2]].forEach(([dx, dy]) => g.fillRect(x + dx - 1, y + dy, 1, 1)); }
    return textura(c, false);
  }
  function telhado(grupo, x0, x1, z0, z1, y0, rh, mEmpena, tx){
    const zc = (z0 + z1) / 2, d = Math.hypot((z1 - z0) / 2, rh);
    const agua = new THREE.BufferGeometry();
    agua.setAttribute("position", new THREE.Float32BufferAttribute([x0, y0, z1, x1, y0, z1, x1, y0 + rh, zc, x0, y0 + rh, zc, x1, y0, z0, x0, y0, z0, x0, y0 + rh, zc, x1, y0 + rh, zc], 3));
    agua.setAttribute("uv", new THREE.Float32BufferAttribute([0, 0, x1 - x0, 0, x1 - x0, d, 0, d, 0, 0, x1 - x0, 0, x1 - x0, d, 0, d], 2));
    agua.setIndex([0, 1, 2, 0, 2, 3, 4, 5, 6, 4, 6, 7]); agua.computeVertexNormals();
    grupo.add(new THREE.Mesh(agua, new THREE.MeshLambertMaterial({map: tx || TEX.telha, side: THREE.DoubleSide})));
    const emp = new THREE.BufferGeometry(), i = .22;
    emp.setAttribute("position", new THREE.Float32BufferAttribute([x1 - i, y0, z1, x1 - i, y0, z0, x1 - i, y0 + rh, zc, x0 + i, y0, z0, x0 + i, y0, z1, x0 + i, y0 + rh, zc], 3));
    emp.computeVertexNormals(); grupo.add(new THREE.Mesh(emp, mEmpena));
  }
  const alvos = [];             // malhas clicáveis, com o número do prédio
  function castelo(p){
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
  VILA.predios.forEach(erguer);

  /* ---------- objetos ---------- */
  const nevoas = [];
  const caixaEm = (w, h, d, cor, x, y, z, extra) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat(cor, extra)); m.position.set(x, y, z); cena.add(m); return m; };
  VILA.objetos.forEach(o => {
    const x = o.x + .5, z = o.y + .5;
    if (o.tipo === "sinal"){ caixaEm(.1, .5, .1, 0x7a5530, x, .25, z); caixaEm(.78, .46, .1, 0xc9a06a, x, .62, z); caixaEm(.6, .06, .11, 0x7a5530, x, .68, z + .01); caixaEm(.6, .06, .11, 0x7a5530, x, .55, z + .01); }
    else if (o.tipo === "muro"){ caixaEm(1, 1.5, .6, 0xa8a49b, x, .75, z); [-.3, .3].forEach(dx => caixaEm(.3, .28, .6, 0x8d897f, x + dx, 1.64, z)); if (/^AQUI/.test(o.texto || "")) caixaEm(1, .5, .05, 0xe9e4d8, x, .95, z + .31); }
    else if (o.tipo === "estatua"){ caixaEm(.74, .6, .74, 0x8d897f, x, .3, z); caixaEm(.36, .8, .28, 0x6e7a70, x, 1, z); caixaEm(.24, .24, .24, 0x6e7a70, x, 1.52, z); caixaEm(.06, .95, .06, 0xbfc7c9, x + .27, 1, z + .06); caixaEm(.3, .42, .06, 0x9aa5a0, x - .22, .95, z + .15); }
    else if (o.tipo === "padrao"){ [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(([a, b]) => caixaEm(.12, 1.25, .12, 0xa8a49b, x + a * .36, .62, z + b * .36)); const t = new THREE.Mesh(new THREE.ConeGeometry(.78, .7, 4), mat(0x8d897f)); t.rotation.y = Math.PI / 4; t.position.set(x, 1.6, z); cena.add(t); caixaEm(.08, .7, .08, 0x8d897f, x, .35, z); caixaEm(.34, .08, .08, 0x8d897f, x, .55, z); }
    else if (o.tipo === "oliveira"){ const tr = new THREE.Mesh(new THREE.CylinderGeometry(.12, .2, .7, 6), mat(0x6e5a44)); tr.position.set(x, .35, z); cena.add(tr); const co = new THREE.Mesh(new THREE.IcosahedronGeometry(.6, 0), mat(0x7d9a5a)); co.position.set(x, 1.1, z); cena.add(co); caixaEm(.9, .14, .9, 0xa8a49b, x, .07, z); }
    else if (o.tipo === "cancela"){ [-.42, .42].forEach(dx => caixaEm(.1, .7, .1, 0x7a5530, x + dx, .35, z)); caixaEm(1, .14, .08, 0xc84030, x, .6, z); caixaEm(.3, .15, .09, 0xf4f0e6, x, .6, z); }
    else if (o.tipo === "correio"){ caixaEm(.1, .55, .1, 0x8d897f, x, .28, z); caixaEm(.42, .32, .34, 0xc84030, x, .68, z); }
    else if (o.tipo === "fonte"){ const b = new THREE.Mesh(new THREE.CylinderGeometry(.46, .5, .36, 8), mat(0xa8a49b)); b.position.set(x, .18, z); cena.add(b);
      const a = new THREE.Mesh(new THREE.CylinderGeometry(.36, .36, .05, 8), mat(0x5fa8e6)); a.position.set(x, .36, z); cena.add(a); caixaEm(.14, .62, .14, 0x8d897f, x, .5, z); }
    else if (o.tipo === "nevoeiro"){ [[0, .5, 0, 1.2], [.2, 1.1, -.2, 1], [-.2, .8, .25, .9]].forEach(([dx, y, dz, s], k) => { const m = new THREE.Mesh(new THREE.BoxGeometry(s, .5, s), new THREE.MeshBasicMaterial({color: 0xf2f4f6, transparent: true, opacity: .5, depthWrite: false})); m.position.set(x + dx, y, z + dz); m.userData.nevoa = k + o.x + o.y; cena.add(m); nevoas.push(m); }); }
    else if (o.tipo === "rabelo" || o.tipo === "bote"){
      const gr = new THREE.Group(), L = o.tipo === "rabelo" ? 3.2 : 1.5, y0 = -.22;
      const casco = new THREE.Mesh(new THREE.BoxGeometry(L, .34, .82), mat(0x4a3424)); casco.position.set(0, y0 + .1, 0); gr.add(casco);
      [-1, 1].forEach(s => { const p = new THREE.Mesh(new THREE.BoxGeometry(.5, .3, .6), mat(0x4a3424)); p.position.set(s * (L / 2 + .12), y0 + .28, 0); gr.add(p); });
      if (o.tipo === "rabelo"){ const ma = new THREE.Mesh(new THREE.BoxGeometry(.09, 2.1, .09), mat(0x7a5530)); ma.position.set(-.2, y0 + 1.25, 0); gr.add(ma);
        const ve = new THREE.Mesh(new THREE.BoxGeometry(1.5, 1.15, .05), mat(0xf1ead9)); ve.position.set(-.2, y0 + 1.55, .06); gr.add(ve);
        [-.9, -.3, .5].forEach(dx => { const pi = new THREE.Mesh(new THREE.CylinderGeometry(.2, .2, .42, 8), mat(0x8c6238)); pi.rotation.z = Math.PI / 2; pi.position.set(dx + .4, y0 + .46, 0); gr.add(pi); }); }
      gr.position.set(o.x, 0, o.y); cena.add(gr);
    }
  });
  /* guardas das pontes */
  G.filter(c => c.tipo === "ponte").forEach(c => { [[-1, 0], [1, 0], [0, -1], [0, 1]].forEach(([dx, dy]) => { const v = cel(c.x + dx, c.y + dy); if (v && v.tipo === "agua") caixaEm(dx ? .14 : 1, .36, dy ? .14 : 1, 0x8d897f, c.x + .5 + dx * .43, .24, c.y + .5 + dy * .43); }); });

  /* ---------- personagem e companheiro (desenhos próprios) ---------- */
  const PAL = {K: "#20202a", H: "#2f8f5f", W: "#f0f0f0", S: "#f0c090", J: "#3d6fd0", B: "#c84030", P: "#404860", F: "#802020", E: "#20202a", R: "#5a3a20"};
  const FR = {
    f: ["................", ".....KKKKKK.....", "....KHHHHHHK....", "...KHHHHHHHHK...", "...KHHWWWWHHK...", "...KKKKKKKKKK...", "...KSSSSSSSSK...", "...KSESSSSESK...", "...KSSSSSSSSK...", "....KSSSSSSK....", "...KKJJJJJJKK...", "..KJKJJJJJJKJK..", "..KSKJJJJJJKSK..", "..KKKJJJJJJKKK..", "....KPPPPPPK...."],
    c: ["................", ".....KKKKKK.....", "....KHHHHHHK....", "...KHHHHHHHHK...", "...KHHHHHHHHK...", "...KKHHHHHHKK...", "...KRRRRRRRRK...", "...KRRRRRRRRK...", "...KSRRRRRRSK...", "....KSSSSSSK....", "...KKJBBBBJKK...", "..KJKBBBBBBKJK..", "..KSKBBBBBBKSK..", "..KKKJBBBBJKKK..", "....KPPPPPPK...."],
    e: ["................", ".....KKKKKK.....", "....KHHHHHHK....", "...KHHHHHHHHK...", "..KWWHHHHHHHK...", "..KKKKHHHHHKK...", "....KSSSSRRK....", "....KESSSRRK....", "....KSSSSSRK....", ".....KSSSSK.....", ".....KJJJJKK....", "....KJJJJJBBK...", "....KSJJJJBBK...", "....KKJJJJBBK...", ".....KPPPPK....."]
  };
  const PERNAS = {
    f: [["....KPPKKPPK....", "....KPPKKPPK....", "....KFFKKFFK....", "....KKK..KKK....", "................"], ["....KPPKKPPK....", "....KPPKKFFK....", "....KFFK.KK.....", "....KKK.........", "................"]],
    e: [[".....KPPPPK.....", ".....KPPPPK.....", "....KFFFFFK.....", "....KKKKKKK.....", "................"], [".....KPPKPPK....", "....KPPK.KPPK...", "...KFFK...KFFK..", "...KKK....KKK...", "................"]]
  };
  const [folha, gf] = lona(128, 20);
  function quadro(n, corpo, pernas, espelho){ corpo.concat(pernas).forEach((linha, y) => { for (let x = 0; x < 16; x++){ const ch = linha[espelho ? 15 - x : x]; if (ch !== "."){ gf.fillStyle = PAL[ch]; gf.fillRect(n * 16 + x, y, 1, 1); } } }); }
  quadro(0, FR.f, PERNAS.f[0]); quadro(1, FR.f, PERNAS.f[1]); quadro(2, FR.c, PERNAS.f[0]); quadro(3, FR.c, PERNAS.f[1]);
  quadro(4, FR.e, PERNAS.e[0]); quadro(5, FR.e, PERNAS.e[1]); quadro(6, FR.e, PERNAS.e[0], true); quadro(7, FR.e, PERNAS.e[1], true);
  const texJ = textura(folha, false); texJ.repeat.set(1 / 8, 1);
  const boneco = new THREE.Sprite(new THREE.SpriteMaterial({map: texJ, alphaTest: .5})); boneco.scale.set(1, 1.25, 1); boneco.center.set(.5, 0); cena.add(boneco);
  const QUADRO = {s: 0, n: 2, o: 4, e: 6};
  const PALS = {D: "#1f5a2a", G: "#5cbb4c", L: "#cdeea4", V: "#2f8f3f", K: "#20202a", W: "#ffffff", P: "#e08a8a"};
  const SEG = {
    f: ["................", "......DD........", ".....DVVD.......", "..DD..DD..DD....", ".DGGDDDDDDGGD...", ".DGGGGGGGGGGD...", ".DGKWGGGGWKGD...", ".DGKKGGGGKKGD...", ".DGGGGPPGGGGD...", "..DGGLLLLGGD....", "..DGLLLLLLGD....", ".DGGLLLLLLGGD...", ".DGDGGGGGGDGD...", "..DD.DDDD.DD...."],
    c: ["................", "......DD........", ".....DVVD.......", "..DD..DD..DD....", ".DGGDDDDDDGGD...", ".DGGGGGGGGGGD...", ".DGGGGGGGGGGD...", ".DGGGGGGGGGGD...", ".DGGGGGGGGGGD...", "..DGGGGGGGGD....", "..DGGGGDGGGD....", ".DGGGGDGDGGGD...", ".DGDGGGDGGDGD...", "..DD.DDDD.DD...."],
    e: ["................", "....DD..........", "...DVVD.........", "..DDDDDDD.......", ".DGGGGGGGD......", ".DKWGGGGGDD.DD..", ".DKKGGGGGGGDGGD.", ".DGGGGGGGGGGDD..", "..DLLGGGGGGGD...", "..DLLLGGGGGGD...", "..DGGDDDDGGD....", "..DGD....DGD....", "..DD.....DD....."]
  };
  const [folhaS, gs] = lona(128, 16);
  function quadroS(n, linhas, espelho, salto){ linhas.forEach((linha, y) => { const yy = y + 16 - linhas.length - (salto && y < linhas.length - 2 ? 1 : 0);
    for (let x = 0; x < 16; x++){ const ch = linha[espelho ? 15 - x : x]; if (ch !== "."){ gs.fillStyle = PALS[ch]; gs.fillRect(n * 16 + x, yy, 1, 1); } } }); }
  quadroS(0, SEG.f); quadroS(1, SEG.f, false, true); quadroS(2, SEG.c); quadroS(3, SEG.c, false, true);
  quadroS(4, SEG.e); quadroS(5, SEG.e, false, true); quadroS(6, SEG.e, true); quadroS(7, SEG.e, true, true);
  const texS = textura(folhaS, false); texS.repeat.set(1 / 8, 1);
  const bicho = new THREE.Sprite(new THREE.SpriteMaterial({map: texS, alphaTest: .5})); bicho.scale.set(.9, .9, 1); bicho.center.set(.5, 0); bicho.visible = false; cena.add(bicho);
  const seg = {c: null, x: 0, y: 0, z: 0, dir: "s", mov: null, on: true};
  const [telaT, gt] = lona(16, 8); gt.fillStyle = "#2a6f30"; [[1, 3, 2, 5], [5, 1, 2, 7], [9, 3, 2, 5], [13, 2, 2, 6]].forEach(r => gt.fillRect(...r)); gt.fillStyle = "#62bd58"; [[2, 2, 1, 3], [6, 0, 1, 4], [10, 2, 1, 3], [14, 1, 1, 3]].forEach(r => gt.fillRect(...r));
  const tufo = new THREE.Sprite(new THREE.SpriteMaterial({map: textura(telaT, false), alphaTest: .5})); tufo.scale.set(.95, .48, 1); tufo.center.set(.5, 0); tufo.visible = false; cena.add(tufo);
  let tufoAte = 0;
  /* marca do sítio escolhido, na vista de cima */
  const marca = new THREE.LineLoop(new THREE.BufferGeometry().setFromPoints([0, 1, 2, 3].map(() => new THREE.Vector3())), new THREE.LineBasicMaterial({color: 0xf2b33d})); cena.add(marca);
  function marcar(n){ const a = porN[n].area, y = .14, p = marca.geometry.attributes.position; [[a[0], a[1]], [a[2] + 1, a[1]], [a[2] + 1, a[3] + 1], [a[0], a[3] + 1]].forEach(([x, z], i) => p.setXYZ(i, x, y, z)); p.needsUpdate = true; marca.geometry.computeBoundingSphere(); }

  const altura = c => Math.max(ALT(c), -.1);
  const pos = c => ({x: c.x + .5, y: altura(c), z: c.y + .5});
  const jog = {c: cel(VILA.inicio[0], VILA.inicio[1]), dir: "s", passo: 0, mov: null, x: 0, y: 0, z: 0, perto: 0};
  function pousar(c){ const p = pos(c); jog.c = c; jog.x = p.x; jog.y = p.y; jog.z = p.z; jog.mov = null; boneco.position.set(p.x, p.y, p.z); seg.c = null; seg.mov = null; bicho.visible = false; }
  pousar(jog.c);
  let placaT = 0;
  function mostrarPlaca(txt){ placa.textContent = txt; placa.classList.add("ver"); clearTimeout(placaT); placaT = setTimeout(() => placa.classList.remove("ver"), 2600); }
  const DIRS = {n: [0, -1], s: [0, 1], o: [-1, 0], e: [1, 0]}, teclas = new Set(); let correr = false, passos = 0;
  function tentar(dir){
    jog.dir = dir; const d = DIRS[dir], de = jog.c, alvo = cel(de.x + d[0], de.y + d[1]);
    if (!alvo){ if (de.saida && de.saida.dx === d[0] && de.saida.dy === d[1]) mostrarPlaca("Saída: " + de.saida.texto); return; }
    if (alvo.bloq){ if (alvo.obj && alvo.obj.texto) mostrarPlaca(alvo.obj.texto); return; }
    const agora = performance.now(), dur = correr || teclas.has("shift") ? 125 : 240, p = pos(alvo);
    jog.mov = {de: {x: jog.x, y: jog.y, z: jog.z}, para: p, t0: agora, dur};
    jog.c = alvo; jog.passo ^= 1; passos++;
    if (seg.on){
      const pd = pos(de);
      if (!seg.c){ seg.x = pd.x; seg.y = pd.y; seg.z = pd.z; seg.dir = dir; }
      else { const dx = de.x - seg.c.x, dy = de.y - seg.c.y; seg.dir = dx > 0 ? "e" : dx < 0 ? "o" : dy > 0 ? "s" : dy < 0 ? "n" : dir; seg.mov = {de: {x: seg.x, y: seg.y, z: seg.z}, para: pd, t0: agora, dur}; }
      seg.c = de; bicho.visible = true;
    }
  }
  function chegou(){
    const c = jog.c;
    if (c.tipo === "alta"){ tufo.position.set(jog.x, jog.y, jog.z + .05); tufo.visible = true; tufoAte = performance.now() + 300; }
    if (c.porta && c.porta !== jog.perto){ mostrarPlaca(porN[c.porta].nome); mostrar(c.porta); }
    jog.perto = c.porta; atualizarE2();
  }

  /* ---------- ecrã de baixo ---------- */
  const e2 = $("ecra2"), mm = $("e2-mapa"); mm.width = W; mm.height = H;
  { const k = Math.min(88 / W, 68 / H); mm.style.width = `calc(${(W * k).toFixed(1)}*var(--u))`; mm.style.height = `calc(${(H * k).toFixed(1)}*var(--u))`; }
  const gm = mm.getContext("2d"), [fundoMM, gfm] = lona(W, H);
  { const COR = {erva: "#6cc050", alta: "#3f9540", flores: "#8fd070", areia: "#e6d79c", caminho: "#d9bd84", calcada: "#e9e4d8", ponte: "#a9a59c", cais: "#b98a55", vinha: "#6b8f3a", agua: "#3f93da"};
    G.forEach(c => { gfm.fillStyle = c.predio ? "#c9553c" : c.arv ? "#2f7d3a" : c.obj && c.obj.tipo === "nevoeiro" ? "#f2f4f6" : c.obj && c.obj.tipo === "muro" ? "#8d897f" : COR[c.tipo]; gfm.fillRect(c.x, c.y, 1, 1); }); }
  function desenharMM(agora){
    gm.drawImage(fundoMM, 0, 0);
    const a = porN[selecionado].area; gm.fillStyle = "rgba(242,179,61,.55)"; gm.fillRect(a[0], a[1], a[2] - a[0] + 1, a[3] - a[1] + 1);
    if (Math.floor(agora / 320) % 2 || semMov){ gm.fillStyle = "#ffffff"; gm.fillRect(jog.c.x - 1, jog.c.y - 1, 3, 3); gm.fillStyle = "#e0203a"; gm.fillRect(jog.c.x, jog.c.y, 1, 1); }
  }
  function livrePerto(x, y){ let melhor = null, dm = 99; G.forEach(c => { if (c.bloq) return; const d = Math.abs(c.x - x) + Math.abs(c.y - y); if (d < dm){ dm = d; melhor = c; } }); return melhor; }
  mm.addEventListener("pointerdown", e => {
    const r = mm.getBoundingClientRect(), x = Math.floor((e.clientX - r.left) / r.width * W), y = Math.floor((e.clientY - r.top) / r.height * H), c = cel(x, y);
    if (!c) return;
    if (c.predio){ escolher(c.predio); return; }
    const l = livrePerto(x, y); if (l){ pousar(l); v.alvo.set(jog.x, jog.y, jog.z); aplicar(); jog.perto = 0; chegou(); }
  });
  const LUZ = {
    manha: {nome: "Manhã", hem: [0xfff2e2, 0x9aa0b4, .80], sol: [0xffe0b8, .38], janela: 0x000000},
    dia:   {nome: "Dia", hem: [0xffffff, 0x8aa0b0, .82], sol: [0xffffff, .42], janela: 0x000000},
    tarde: {nome: "Fim de tarde", hem: [0xffd8b8, 0x8a7a90, .78], sol: [0xff9050, .40], janela: 0x1a1206},
    noite: {nome: "Noite", hem: [0x7080d0, 0x202848, .80], sol: [0x8898ff, .15], janela: 0x4a3810}
  };
  let horaEscolha = "auto", periodoAtual = "", modo = "mapa";
  function periodoReal(){ const h = new Date().getHours(); return h >= 5 && h < 10 ? "manha" : h >= 10 && h < 18 ? "dia" : h >= 18 && h < 20 ? "tarde" : "noite"; }
  const corAux = new THREE.Color(), corLuz = new THREE.Color();
  function iluminar(p){
    if (p === periodoAtual) return; periodoAtual = p; const L = LUZ[p];
    hem.color.setHex(L.hem[0]); hem.groundColor.setHex(L.hem[1]); hem.intensity = L.hem[2]; sol.color.setHex(L.sol[0]); sol.intensity = L.sol[1];
    corLuz.setHex(L.hem[0]).multiplyScalar(L.hem[2]).add(corAux.setHex(L.sol[0]).multiplyScalar(L.sol[1] * .82));
    corLuz.r = Math.min(1, corLuz.r); corLuz.g = Math.min(1, corLuz.g); corLuz.b = Math.min(1, corLuz.b);
    cena.background.copy(corAux.setHex(COR_FUNDO).multiply(corLuz));
    boneco.material.color.copy(corLuz); bicho.material.color.copy(corLuz); tufo.material.color.copy(corLuz);
    paredes.forEach(m => m.emissive.setHex(L.janela));
  }
  let relogioT = 0;
  function relogio(agora){
    if (agora < relogioT) return; relogioT = agora + 1000;
    const p = modo === "jogo" ? (horaEscolha === "auto" ? periodoReal() : horaEscolha) : "dia"; iluminar(p);
    const d = new Date(); $("e2-hora").textContent = String(d.getHours()).padStart(2, "0") + ":" + String(d.getMinutes()).padStart(2, "0") + " · " + LUZ[p].nome;
  }
  document.querySelector(".e2-horas").addEventListener("click", ev => {
    const b = ev.target.closest("button[data-hora]"); if (!b) return; horaEscolha = b.dataset.hora;
    document.querySelectorAll(".e2-horas button").forEach(x => x.setAttribute("aria-pressed", x === b)); relogioT = 0;
  });
  $("e2-seg").addEventListener("click", ev => { seg.on = !seg.on; ev.currentTarget.setAttribute("aria-pressed", seg.on); if (!seg.on){ seg.c = null; seg.mov = null; bicho.visible = false; } });
  function atualizarE2(){ $("e2-local").textContent = jog.c.porta ? porN[jog.c.porta].nome : VILA.nome; }

  /* ---------- rótulos da vista de cima ---------- */
  const rotulos = ITENS.map(i => { const el = document.createElement("div"); el.className = "rotulo"; el.innerHTML = `<b>${i.n}</b>${i.nome}`; caixaRot.appendChild(el);
    const a = i.area; return {el, n: i.n, p: new THREE.Vector3((a[0] + a[2] + 1) / 2, i.topo || .6, (a[1] + a[3] + 1) / 2)}; })
    .concat(VILA.saidas.map(s => { const el = document.createElement("div"); el.className = "rotulo saida"; el.textContent = "SAÍDA " + s.lado.toUpperCase(); caixaRot.appendChild(el);
      return {el, n: 0, p: new THREE.Vector3((s.x0 + s.x1 + 1) / 2 + s.dx * 2.5, .6, (s.y0 + s.y1 + 1) / 2 + s.dy * 2.5)}; }));
  const pv = new THREE.Vector3(); let verNomes = true;
  function rotular(){
    const w = palco.clientWidth, h = palco.clientHeight;
    rotulos.forEach(r => {
      pv.copy(r.p).project(cam); const fora = !verNomes || pv.z > 1 || Math.abs(pv.x) > 1.05 || Math.abs(pv.y) > 1.05;
      r.el.style.display = fora ? "none" : "";
      if (!fora){ const m = r.el.offsetWidth / 2 + 4, x = Math.min(w - m, Math.max(m, (pv.x + 1) / 2 * w)); r.el.style.transform = `translate(${Math.round(x)}px,${Math.round(Math.max(22, (1 - pv.y) / 2 * h))}px) translate(-50%,-100%)`; r.el.classList.toggle("sel", r.n === selecionado); }
    });
  }
  $("ver-nomes").addEventListener("change", e => { verNomes = e.target.checked; });

  /* ---------- câmara ---------- */
  const CENTRO = new THREE.Vector3(W / 2, 0, H / 2 + 1);
  const v = {teta: 0, fi: .62, raio: 60, alvo: CENTRO.clone()};
  const semMov = matchMedia("(prefers-reduced-motion: reduce)").matches;
  let voo = null;
  function aplicar(){
    const s = Math.sin(v.fi), c = Math.cos(v.fi);
    cam.position.set(v.alvo.x + v.raio * s * Math.sin(v.teta), v.alvo.y + v.raio * c, v.alvo.z + v.raio * s * Math.cos(v.teta)); cam.lookAt(v.alvo);
  }
  function raioInicial(){ const a = palco.clientWidth / Math.max(1, palco.clientHeight); return Math.min(150, Math.max((H > W ? 1.8 : 1.53) * H, 1.864 * W / a)); }
  function medir(){
    const w = palco.clientWidth, h = palco.clientHeight; if (!w || !h) return;
    if (modo === "jogo"){
      const cima = 46, folga = 8;
      const lw = Math.max(128, Math.floor(Math.min(w - 8, (h - cima - folga - 6) / 1.5))), lh = Math.floor(lw * 3 / 4), ox = Math.floor((w - lw) / 2), oy = cima + Math.max(0, Math.floor((h - cima - 2 * lh - folga) / 2));
      tela.style.cssText = `inset:auto;left:${ox}px;top:${oy}px;width:${lw}px;height:${lh}px`;
      e2.style.left = ox + "px"; e2.style.top = oy + lh + folga + "px"; e2.style.setProperty("--u", lw / 256 + "px");
      placa.style.left = ox + Math.round(lw * .02) + "px"; placa.style.top = oy + Math.round(lh * .03) + "px"; placa.style.fontSize = Math.max(10, Math.round(lw / 256 * 9)) + "px"; placa.style.maxWidth = Math.round(lw * .94) + "px";
      render.setPixelRatio(1); render.setSize(256, 192, false); cam.aspect = 4 / 3; cam.fov = 30;
    } else {
      tela.style.cssText = ""; render.setPixelRatio(Math.min(devicePixelRatio || 1, 2)); render.setSize(w, h, false); cam.aspect = w / h; cam.fov = 34;
    }
    cam.updateProjectionMatrix();
  }
  function mudarModo(m){
    modo = m; palco.classList.toggle("jogo", m === "jogo"); $("app").classList.toggle("jogo", m === "jogo"); marca.visible = m === "mapa";
    $("modo-mapa").setAttribute("aria-pressed", m === "mapa"); $("modo-jogo").setAttribute("aria-pressed", m === "jogo");
    toqueDir = null; voo = null; relogioT = 0;
    if (m === "jogo"){ v.teta = 0; v.fi = .70; v.raio = 22; v.alvo.set(jog.x, jog.y, jog.z); mostrarPlaca(VILA.nome); }
    else { v.teta = 0; v.fi = .62; v.raio = raioInicial(); v.alvo.copy(CENTRO); placa.classList.remove("ver"); }
    medir(); aplicar(); relogio(performance.now()); atualizarE2();
  }
  $("modo-mapa").addEventListener("click", () => mudarModo("mapa")); $("modo-jogo").addEventListener("click", () => mudarModo("jogo"));
  aoEscolher = n => {
    const i = porN[n]; marcar(n);
    if (modo === "jogo"){ const c = cel(i.foco[0], i.foco[1]), l = c && !c.bloq ? c : livrePerto(i.foco[0], i.foco[1]); pousar(l); jog.dir = "n"; v.alvo.set(jog.x, jog.y, jog.z); aplicar(); jog.perto = l.porta; mostrarPlaca(i.nome); atualizarE2(); }
    else { const a = i.area, para = new THREE.Vector3((a[0] + a[2] + 1) / 2, 0, (a[1] + a[3] + 1) / 2 + 1);
      if (semMov){ v.alvo.copy(para); v.raio = 26; aplicar(); } else voo = {de: v.alvo.clone(), para, r0: v.raio, r1: 26, t0: performance.now()}; }
  };
  marcar(selecionado);

  /* ---------- gestos ---------- */
  const dedos = new Map(); let arrasto = null, moveu = 0, toqueDir = null, dedoJogo = null;
  function dirToque(e){ const r = tela.getBoundingClientRect(), dx = e.clientX - (r.left + r.width / 2), dy = e.clientY - (r.top + r.height / 2);
    return Math.hypot(dx, dy) < r.width * .05 ? null : Math.abs(dx) > Math.abs(dy) ? (dx > 0 ? "e" : "o") : (dy > 0 ? "s" : "n"); }
  tela.addEventListener("pointerdown", e => {
    tela.setPointerCapture(e.pointerId);
    if (modo === "jogo"){ e.preventDefault(); dedoJogo = e.pointerId; toqueDir = dirToque(e); return; }
    dedos.set(e.pointerId, {x: e.clientX, y: e.clientY}); voo = null; moveu = 0;
    if (dedos.size === 1){ arrasto = {x: e.clientX, y: e.clientY, pan: e.shiftKey || e.button === 2}; tela.classList.add("a-arrastar"); }
    else if (dedos.size === 2){ const [a, b] = [...dedos.values()]; arrasto = {d: Math.hypot(a.x - b.x, a.y - b.y), r: v.raio}; }
  });
  tela.addEventListener("pointermove", e => {
    if (modo === "jogo"){ if (e.pointerId === dedoJogo) toqueDir = dirToque(e); return; }
    const d = dedos.get(e.pointerId); if (!d || !arrasto) return;
    const dx = e.clientX - d.x, dy = e.clientY - d.y; d.x = e.clientX; d.y = e.clientY; moveu += Math.abs(dx) + Math.abs(dy);
    if (dedos.size === 2 && arrasto.d){ const [a, b] = [...dedos.values()]; v.raio = Math.min(160, Math.max(12, arrasto.r * arrasto.d / Math.max(20, Math.hypot(a.x - b.x, a.y - b.y)))); }
    else if (arrasto.pan){ const k = v.raio / 700; v.alvo.x -= (dx * Math.cos(v.teta) + dy * Math.sin(v.teta)) * k; v.alvo.z -= (-dx * Math.sin(v.teta) + dy * Math.cos(v.teta)) * k; }
    else { v.teta -= dx * .006; v.fi = Math.min(1.25, Math.max(.12, v.fi - dy * .005)); }
    aplicar();
  });
  const raio = new THREE.Raycaster(), rato = new THREE.Vector2();
  function largar(e){
    if (e.pointerId === dedoJogo){ dedoJogo = null; toqueDir = null; }
    const tinha = dedos.delete(e.pointerId); tela.classList.remove("a-arrastar");
    if (modo === "mapa" && tinha && dedos.size === 0 && moveu < 6 && e.type === "pointerup"){
      const r = tela.getBoundingClientRect(); rato.set((e.clientX - r.left) / r.width * 2 - 1, -((e.clientY - r.top) / r.height * 2 - 1)); raio.setFromCamera(rato, cam);
      const a = raio.intersectObjects(alvos, false)[0]; if (a) escolher(a.object.userData.n);
    }
    arrasto = dedos.size === 1 ? {x: 0, y: 0, pan: false} : null;
  }
  tela.addEventListener("pointerup", largar); tela.addEventListener("pointercancel", largar);
  tela.addEventListener("contextmenu", e => e.preventDefault());
  tela.addEventListener("wheel", e => { if (modo !== "mapa") return; e.preventDefault(); voo = null; v.raio = Math.min(160, Math.max(12, v.raio * (e.deltaY > 0 ? 1.1 : .9))); aplicar(); }, {passive: false});
  $("btn-mais").addEventListener("click", () => { voo = null; v.raio = Math.max(12, v.raio * .8); aplicar(); });
  $("btn-menos").addEventListener("click", () => { voo = null; v.raio = Math.min(160, v.raio * 1.25); aplicar(); });
  $("btn-norte").addEventListener("click", () => { voo = null; v.teta = 0; v.fi = .62; v.raio = raioInicial(); v.alvo.copy(CENTRO); aplicar(); });
  const TECLA = {arrowup: "n", w: "n", arrowdown: "s", s: "s", arrowleft: "o", a: "o", arrowright: "e", d: "e"};
  addEventListener("keydown", e => { if (modo !== "jogo" || /^(input|select|textarea)$/i.test(e.target.tagName)) return; const k = e.key.toLowerCase();
    if (k === "shift") teclas.add("shift"); else if (TECLA[k]){ e.preventDefault(); teclas.delete(TECLA[k]); teclas.add(TECLA[k]); } }, SIG);
  addEventListener("keyup", e => { const k = e.key.toLowerCase(); if (k === "shift") teclas.delete("shift"); else if (TECLA[k]) teclas.delete(TECLA[k]); }, SIG);
  addEventListener("blur", () => { teclas.clear(); toqueDir = null; }, SIG);
  [["pad-c", "n"], ["pad-b", "s"], ["pad-e", "o"], ["pad-d", "e"]].forEach(([id, d]) => { const b = $(id);
    const on = e => { e.preventDefault(); teclas.add(d); b.classList.add("on"); }, off = () => { teclas.delete(d); b.classList.remove("on"); };
    b.addEventListener("pointerdown", on); b.addEventListener("pointerup", off); b.addEventListener("pointerleave", off); b.addEventListener("pointercancel", off); });
  $("pad-correr").addEventListener("click", e => { correr = !correr; e.currentTarget.setAttribute("aria-pressed", correr); });

  { const ro = new ResizeObserver(() => { medir(); if (modo === "mapa" && !voo) aplicar(); }); ro.observe(palco); fins.push(() => ro.disconnect()); }
  v.raio = raioInicial(); medir(); aplicar();

  let antes = performance.now();
  function ciclo(agora){
    if (!vivo) return;
    const dt = Math.min(.05, (agora - antes) / 1000); antes = agora;
    if (!semMov){ TEX.agua.offset.x = Math.floor(agora / 450) % 4 * .25; nevoas.forEach(m => { m.position.x += Math.sin(agora / 900 + m.userData.nevoa) * dt * .12; }); }
    if (modo === "jogo"){
      if (jog.mov){ const m = jog.mov, t = Math.min(1, (agora - m.t0) / m.dur);
        jog.x = m.de.x + (m.para.x - m.de.x) * t; jog.y = m.de.y + (m.para.y - m.de.y) * t; jog.z = m.de.z + (m.para.z - m.de.z) * t;
        if (t >= 1){ jog.mov = null; chegou(); } }
      if (seg.mov){ const m = seg.mov, t = Math.min(1, (agora - m.t0) / m.dur);
        seg.x = m.de.x + (m.para.x - m.de.x) * t; seg.y = m.de.y + (m.para.y - m.de.y) * t; seg.z = m.de.z + (m.para.z - m.de.z) * t; if (t >= 1) seg.mov = null; }
      if (!jog.mov){ const d = [...teclas].filter(k => k !== "shift").pop() || toqueDir; if (d) tentar(d); }
      boneco.position.set(jog.x, jog.y, jog.z); texJ.offset.x = (QUADRO[jog.dir] + (jog.mov ? jog.passo : 0)) / 8;
      if (bicho.visible){ bicho.position.set(seg.x, seg.y, seg.z); texS.offset.x = (QUADRO[seg.dir] + (seg.mov ? jog.passo : 0)) / 8; }
      if (tufo.visible && agora > tufoAte) tufo.visible = false;
      desenharMM(agora);
      v.alvo.x += (jog.x - v.alvo.x) * .25; v.alvo.y += (jog.y - v.alvo.y) * .25; v.alvo.z += (jog.z - v.alvo.z) * .25; aplicar();
    } else if (voo){
      const t = Math.min(1, (agora - voo.t0) / 700), s = t * t * (3 - 2 * t);
      v.alvo.lerpVectors(voo.de, voo.para, s); v.raio = voo.r0 + (voo.r1 - voo.r0) * s; if (t >= 1) voo = null; aplicar();
    }
    relogio(agora);
    render.render(cena, cam);
    if (modo === "mapa") rotular();
    requestAnimationFrame(ciclo);
  }
  atualizarE2();
  window.plantaEstado = () => ({vila: VILA.id, itens: ITENS.length, x: jog.c.x, y: jog.c.y, tipo: jog.c.tipo, porta: jog.c.porta, seguidor: bicho.visible && seg.c ? [seg.c.x, seg.c.y] : null, periodo: periodoAtual, passos, modo, selecionado, placa: placa.textContent, raio: v.raio});
  requestAnimationFrame(ciclo);
}
try { if (!window.THREE) throw new Error("sem biblioteca 3D"); iniciar3D(); }
catch (erro){ $("mapa").style.display = "none"; $("falha").style.display = "grid"; document.querySelector(".comandos").style.display = "none"; document.querySelectorAll(".dica").forEach(d => d.style.display = "none"); console.error(erro); }
return () => { vivo = false; AC.abort(); fins.forEach(f => { try { f(); } catch (e){} }); };
}
const MOLDE = $("app").innerHTML; let parar = null;
function abrir(id){ if (parar) parar(); $("app").innerHTML = MOLDE; $("app").classList.remove("jogo"); parar = montar(VILAS[id]); }
abrir(INICIAL);
