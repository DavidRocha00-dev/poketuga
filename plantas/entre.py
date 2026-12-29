"""Planta de Entre-os-Rios. Fonte unica: daqui sai o JSON que a app mostra e, mais tarde, o que vai para o jogo.
Coordenadas em mosaicos: x para leste, y para sul, (0,0) no canto noroeste."""
import json
W, H = 44, 34
mos = [
    # rios
    ["agua", 31, 0, 35, 21], ["agua", 0, 22, 43, 27], ["agua", 30, 19, 36, 21],
    # margens de areia
    ["areia", 30, 0, 30, 18], ["areia", 36, 0, 36, 18], ["areia", 0, 21, 29, 21], ["areia", 37, 21, 43, 21], ["areia", 0, 28, 43, 28],
    # ruas de calcada: rua principal, rua do norte, praca, rua do sul, estrada de leste
    ["calcada", 0, 12, 29, 13], ["calcada", 19, 0, 20, 11], ["calcada", 15, 11, 22, 15], ["calcada", 13, 14, 14, 20], ["calcada", 37, 12, 43, 13],
    # pontes de pedra
    ["ponte", 30, 12, 36, 13], ["ponte", 13, 21, 14, 28],
    # caminhos de terra: beira-rio, ligacoes as portas, margem sul
    ["caminho", 15, 20, 29, 20], ["caminho", 26, 19, 26, 19], ["caminho", 7, 11, 7, 11], ["caminho", 13, 11, 13, 11], ["caminho", 28, 11, 28, 11],
    ["caminho", 25, 8, 25, 11], ["caminho", 13, 29, 14, 32], ["caminho", 15, 32, 18, 32],
    # cais de madeira
    ["cais", 18, 21, 19, 23],
    # vinhas em socalcos
    ["vinha", 2, 2, 9, 5], ["vinha", 38, 2, 42, 10],
    # erva alta: canteiro do professor e margem leste
    ["alta", 17, 16, 21, 18], ["alta", 38, 15, 42, 19],
    # flores
    ["flores", 4, 11, 5, 11], ["flores", 9, 11, 10, 11], ["flores", 23, 8, 23, 9], ["flores", 29, 11, 29, 11], ["flores", 26, 11, 27, 11], ["flores", 16, 16, 16, 18], ["flores", 21, 30, 21, 31],
]
arv = [  # [x0, y0, x1, y1, densidade]: so nascem em erva livre
    [0, 0, 43, 1, 1], [10, 2, 18, 3, .8], [21, 2, 23, 3, .8], [27, 2, 29, 6, .7], [0, 2, 1, 20, 1], [2, 6, 3, 10, .7], [2, 14, 5, 20, .6],
    [6, 15, 11, 19, .35], [37, 0, 43, 1, 1], [43, 2, 43, 20, 1], [37, 16, 37, 20, .5],
    [0, 29, 9, 33, .9], [23, 29, 43, 33, .85], [10, 33, 22, 33, 1], [10, 29, 11, 32, .6],
]
predios = [
    dict(n=1, tipo="casa", nome="A tua casa", x=5, y=8, w=5, h=3, porta="#c84030", barra=None,
         desc="Casa caiada, telha de barro, porta vermelha.",
         hist="É aqui que o jogo começa. A tua mãe fica cá e é ela que te dá o Pokégear.",
         real="Casa típica do Douro Litoral: paredes de cal, cunhais de granito e telha de barro.",
         jogo="Usa a casa do jogador do HeartGold, já com as cores novas. Só muda de sítio."),
    dict(n=2, tipo="casa", nome="Casa do Ti Albano", x=11, y=8, w=4, h=3, porta="#2f6a48", barra="#3f6fd0",
         desc="Casa pequena com barra azul e porta verde.",
         hist="O vizinho mais velho da aldeia. É ele que te conta pela primeira vez a lenda do Encoberto.",
         real="As casas de aldeia têm muitas vezes uma barra pintada junto ao chão.",
         jogo="Usa a casa pequena do HeartGold, recolorida."),
    dict(n=3, tipo="capela", nome="Capela do monte", x=24, y=4, w=3, h=4, porta="#6a4a2a", barra=None,
         desc="Capela branca com sineira, a norte da praça.",
         hist="Ponto de encontro da aldeia. É daqui que se vê o nevoeiro a subir o rio na primeira manhã.",
         real="Quase todas as aldeias do Douro têm uma capela caiada num alto.",
         jogo="O HeartGold não tem capela. Ou adapto um prédio parecido, ou fica à espera de eu conseguir criar formas novas."),
    dict(n=4, tipo="casa", nome="Casa da margem", x=26, y=8, w=4, h=3, porta="#2f6a48", barra="#e0a030",
         desc="Casa de pescadores, junto ao Tâmega.",
         hist="Vizinhos que te dão um conselho e um objeto útil antes de partires.",
         real="Casa de quem vive do rio, encostada à margem.",
         jogo="Usa a casa pequena do HeartGold, recolorida."),
    dict(n=5, tipo="lab", nome="Laboratório do Prof. Sobreiro", x=23, y=15, w=7, h=4, porta="#5a4632", barra=None,
         desc="O maior prédio da aldeia, em granito, virado para o encontro dos rios.",
         hist="Recebes aqui o teu primeiro Pokémon e a Pokédex. No canteiro de erva alta ao lado, o professor estuda o efeito do nevoeiro.",
         real="Inspirado nas casas de granito das quintas do Douro.",
         jogo="Usa o laboratório do HeartGold, já com as cores novas. Muda de sítio e ganha o canteiro."),
    dict(n=7, tipo="casa", nome="Casa do Vasco", x=16, y=29, w=5, h=3, porta="#3f6fd0", barra=None,
         desc="Na outra margem do Douro, depois da ponte.",
         hist="Casa do teu rival e do avô dele, que é barqueiro.",
         real="A margem sul liga-se à aldeia por uma ponte sobre o Douro.",
         jogo="Usa a casa do vizinho do HeartGold, recolorida."),
]
sitios = [
    dict(n=6, nome="Cais e barco rabelo", foco=[19, 20], area=[18, 21, 19, 23],
         desc="Cais de madeira com um rabelo amarrado.",
         hist="É daqui que o barqueiro atravessa o rio. O barco não sai enquanto houver nevoeiro.",
         real="O rabelo é o barco tradicional do Douro, que levava as pipas de vinho rio abaixo.",
         jogo="O cais faz-se com mosaicos. O barco precisa de uma forma nova, ou de um barco do HeartGold adaptado."),
    dict(n=8, nome="Ponte do Douro", foco=[13, 21], area=[13, 21, 14, 28],
         desc="Ponte de pedra para a margem sul.",
         hist="É a única passagem a pé para casa do Vasco.",
         real="Entre-os-Rios tem de facto uma ponte sobre o Douro.",
         jogo="Faz-se com mosaicos de ponte do HeartGold."),
    dict(n=9, nome="Ponte do Tâmega", foco=[30, 12], area=[30, 12, 36, 13],
         desc="Ponte de pedra para a estrada de leste.",
         hist="Leva à Rota 8, por onde regressas do Peso da Régua com dois crachás.",
         real="O Tâmega desagua no Douro mesmo aqui ao lado.",
         jogo="Faz-se com mosaicos de ponte do HeartGold."),
    dict(n=10, nome="Praça e chafariz", foco=[18, 13], area=[15, 11, 22, 15],
         desc="O centro da aldeia, em calçada portuguesa, com a placa da vila.",
         hist="Onde te encontras com o Vasco antes de cada um seguir o seu caminho.",
         real="Um largo com chafariz de granito é o coração de qualquer aldeia do Norte.",
         jogo="Mosaicos de calçada (os do teste) e um chafariz, que precisa de forma nova ou de um objeto parecido."),
    dict(n=11, nome="Socalcos de vinha", foco=[10, 6], area=[2, 2, 9, 5],
         desc="Vinhas em degraus, a noroeste e na margem leste. Não se atravessam.",
         hist="Só paisagem: fecham a aldeia pelos lados.",
         real="A vinha em socalcos é a imagem do vale do Douro.",
         jogo="Precisa de um mosaico novo de vinha; a textura posso desenhá-la."),
    dict(n=12, nome="Estrada do Porto (nevoeiro)", foco=[3, 12], area=[0, 12, 1, 13],
         desc="A saída oeste, tapada por um banco de nevoeiro.",
         hist="No início o nevoeiro não deixa passar. A estrada só abre quando voltas com dois crachás.",
         real="A estrada segue o Douro até ao Porto.",
         jogo="No jogo é uma personagem ou um efeito a barrar o caminho, como os bloqueios do HeartGold."),
]
objetos = [
    dict(tipo="sinal", x=16, y=14, texto="Entre-os-Rios: entre o Tâmega e o Douro"),
    dict(tipo="fonte", x=20, y=14, texto="Chafariz de granito. A água vem fresca da serra."),
    dict(tipo="correio", x=4, y=10, texto="Casa de (o teu nome)"),
    dict(tipo="sinal", x=24, y=19, texto="Laboratório Pokémon"),
    dict(tipo="sinal", x=29, y=19, texto="Miradouro: aqui o Tâmega encontra o Douro"),
    dict(tipo="sinal", x=15, y=31, texto="Casa do barqueiro"),
    dict(tipo="nevoeiro", x=0, y=12, texto="O nevoeiro não deixa passar."), dict(tipo="nevoeiro", x=0, y=13, texto="O nevoeiro não deixa passar."),
    dict(tipo="nevoeiro", x=1, y=12, texto="O nevoeiro não deixa passar."), dict(tipo="nevoeiro", x=1, y=13, texto="O nevoeiro não deixa passar."),
    dict(tipo="rabelo", x=16.4, y=23.6), dict(tipo="bote", x=10.6, y=27.4),
]
saidas = [
    dict(lado="Norte", x0=19, y0=0, x1=20, y1=0, dx=0, dy=-1, texto="Rota 1, para Guimarães"),
    dict(lado="Leste", x0=43, y0=12, x1=43, y1=13, dx=1, dy=0, texto="Rota 8, de regresso do Peso da Régua"),
    dict(lado="Oeste", x0=0, y0=12, x1=0, y1=13, dx=-1, dy=0, texto="Rota 9, para o Porto (fechada pelo nevoeiro no início)"),
]
vila = dict(id="entre", nome="Entre-os-Rios", W=W, H=H, inicio=[7, 11],
            ideia="Uma aldeia pequena no bico de terra onde o Tâmega desagua no Douro. Tudo se organiza à volta de uma rua de calçada, da praça e das duas pontes.",
            real="Na vida real, Entre-os-Rios fica nesse mesmo encontro dos dois rios, com casas de granito e cal, vinha em socalcos e uma ponte sobre o Douro.",
            nota="Esta é a planta inicial. No jogo ficou em dois blocos lado a lado, com a rua principal mais acima; a versão que está no jogo é a do teste 6.",
            mosaicos=mos, arvores=arv, predios=predios, sitios=sitios, objetos=objetos, saidas=saidas)

def grelha(v):
    """devolve a grelha final (tipo por mosaico) e verifica sobreposicoes."""
    g = [["erva"] * v["W"] for _ in range(v["H"])]
    for t, x0, y0, x1, y1 in v["mosaicos"]:
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1): g[y][x] = t
    oc = {}
    for p in v["predios"]:
        for y in range(p["y"], p["y"] + p["h"]):
            for x in range(p["x"], p["x"] + p["w"]):
                assert g[y][x] in ("erva", "flores"), ("predio em cima de", g[y][x], p["nome"], x, y)
                assert (x, y) not in oc, ("predios sobrepostos", p["nome"], oc[(x, y)]); oc[(x, y)] = p["nome"]
        px, py = p["x"] + p["w"] // 2, p["y"] + p["h"]
        assert g[py][px] in ("caminho", "calcada"), ("porta sem caminho", p["nome"], px, py, g[py][px])
    for o in v["objetos"]:
        if o["tipo"] in ("rabelo", "bote"): continue
        assert (o["x"], o["y"]) not in oc, ("objeto dentro de predio", o)
    return g

if __name__ == "__main__":
    g = grelha(vila)
    L = {"erva": ".", "agua": "~", "areia": ":", "calcada": "#", "ponte": "=", "caminho": "-", "cais": "c", "vinha": "v", "alta": "\"", "flores": "*"}
    lin = [[L[t] for t in r] for r in g]
    for p in predios:
        for y in range(p["y"], p["y"] + p["h"]):
            for x in range(p["x"], p["x"] + p["w"]): lin[y][x] = str(p["n"] % 10)
    for o in objetos:
        if isinstance(o["x"], int): lin[o["y"]][o["x"]] = {"sinal": "s", "fonte": "o", "correio": "m", "nevoeiro": "N"}[o["tipo"]]
    print("\n".join("".join(r) for r in lin))
    json.dump(vila, open("entre.json", "w", encoding="utf-8"), ensure_ascii=False)
    print("ok", len(json.dumps(vila)))
