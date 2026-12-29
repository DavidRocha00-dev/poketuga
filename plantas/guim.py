"""Planta de Guimaraes, ja com as regras do jogo: dois blocos de 32x32 empilhados (norte = colina do castelo, sul = burgo e Toural),
arvores em blocos de 2x2 em coordenadas pares, pegadas reais dos predios do HeartGold e nenhum predio a cavalo nos dois blocos.
Coordenadas em mosaicos: x para leste, y para sul, (0,0) no canto noroeste."""
import json
W, H = 32, 64
mos = [
    # terreiro do castelo (terra batida) e campo de Sao Mamede (erva alta)
    ["caminho", 9, 14, 22, 17], ["alta", 24, 6, 29, 15],
    # rua de Santa Maria: desce do castelo ate a porta sul
    ["calcada", 15, 14, 16, 63],
    # colina: caminho da capela, plinto da estatua, ligacao ao Paco
    ["caminho", 5, 23, 14, 23], ["calcada", 11, 19, 14, 21], ["caminho", 12, 22, 12, 22], ["calcada", 17, 26, 24, 27],
    # burgo: Praca de Santiago e Largo da Oliveira
    ["calcada", 4, 39, 14, 44], ["calcada", 17, 39, 27, 44],     # os largos encostam a rua: uma tira de erva de um mosaico entre duas ruas nao tem peca de rebordo no jogo
    # Toural e saidas
    ["calcada", 4, 52, 27, 56], ["calcada", 0, 53, 3, 54], ["caminho", 28, 53, 31, 54],
    # sul: casa de Couros e tanques
    ["caminho", 7, 62, 14, 62], ["caminho", 17, 59, 19, 59], ["agua", 20, 58, 26, 59],
    # canteiros
    ["flores", 4, 32, 13, 33], ["flores", 11, 57, 13, 58], ["flores", 6, 24, 9, 25], ["flores", 18, 46, 19, 47], ["flores", 11, 46, 13, 47], ["flores", 5, 46, 10, 46], ["flores", 20, 46, 25, 46],
]
arv2 = [  # retangulos de mata, em blocos de 2x2 (cantos em coordenadas pares)
    [0, 0, 31, 3],                       # mata do norte, atras do castelo
    [0, 4, 5, 13], [30, 4, 31, 29],      # lados da colina
    [0, 14, 3, 29],
    [0, 32, 3, 51], [28, 32, 31, 51],    # lados do burgo
    [0, 58, 3, 63], [28, 58, 31, 63],    # a sul das saidas: a mata so comeca duas linhas abaixo da rua
    [18, 62, 27, 63],
]
predios = [
    dict(n=1, tipo="castelo", nome="Castelo de Guimarães", x=9, y=4, w=14, h=10, px=6, porta="#5a4632", barra=None,
         desc="Castelo de granito no alto da colina, com torres à volta de uma torre de menagem.",
         hist="É um sítio da Ordem dos Templários. A Escudeira Mafalda faz guarda à porta e põe-te à prova: é a primeira prova da Ordem.",
         real="O Castelo de Guimarães vem do século X e é o símbolo da fundação de Portugal. Tem oito torres e uma torre de menagem ao centro.",
         jogo="Já está no jogo: muros, oito torres e torre de menagem feitos no próprio terreno, com granito desenhado por mim. A porta ainda não abre e falta-lhe pormenor (ameias, bandeira, interior)."),
    dict(n=4, tipo="capela", nome="Capela de São Miguel", x=4, y=18, w=4, h=5, px=1, granito=True, fundo=4, porta="#6a4a2a", barra=None,
         desc="Capela pequena de granito, entre o castelo e o Paço.",
         hist="Lá dentro o chão é feito de lajes com nomes de guerreiros antigos. Guardo este sítio para um segredo pequeno.",
         real="A tradição diz que D. Afonso Henriques foi batizado nesta capela românica. O chão tem sepulturas de guerreiros.",
         jogo="Forma nova por fazer. No jogo estão por agora só os alicerces de granito a marcar o sítio."),
    dict(n=6, tipo="paco", nome="Paço dos Duques", x=19, y=18, w=10, h=8, px=4, granito=True, fundo=6, porta="#5a4632", barra=None,
         desc="Palácio de granito com chaminés altas de tijolo.",
         hist="Hoje é museu. Diante de uma tapeçaria antiga encontras pela primeira vez gente da Irmandade, de capuz cinzento, e tens o primeiro combate contra um Irmão da Névoa.",
         real="O Paço dos Duques de Bragança é do século XV e conhece-se ao longe pelas chaminés de tijolo. Guarda tapeçarias que contam as conquistas no Norte de África.",
         jogo="Forma nova por fazer. No jogo estão por agora só os alicerces de granito a marcar o sítio."),
    dict(n=8, tipo="igreja", nome="Igreja da Oliveira", x=21, y=32, w=6, h=7, px=2, granito=True, fundo=6, porta="#6a4a2a", barra=None,
         desc="Igreja de granito com torre, virada para o largo.",
         hist="Um sítio calmo. O sacristão conta a lenda da oliveira a quem tiver paciência para a ouvir.",
         real="A Igreja de Nossa Senhora da Oliveira dá o nome ao largo mais conhecido do centro histórico.",
         jogo="Forma nova por fazer. No jogo estão por agora só os alicerces de granito a marcar o sítio."),
    dict(n=11, tipo="casa", nome="Casa da troca", x=4, y=34, w=4, h=5, px=1, fundo=4, porta="#2f6a48", barra="#3f6fd0",
         desc="Casa de granito e cal na Praça de Santiago.",
         hist="Uma rapariga troca contigo um Pokémon que veio de fora por um da zona.",
         real="As casas do centro histórico têm rés-do-chão de granito e andares de madeira e cal.",
         jogo="Usa a casa pequena do HeartGold (4 por 5 mosaicos, porta na segunda coluna), recolorida."),
    dict(n=12, tipo="casa", nome="Casa do velho das quinas", x=9, y=34, w=4, h=5, px=1, fundo=4, escudo=True, porta="#c84030", barra="#e0a030",
         desc="Casa com um escudo pintado por cima da porta.",
         hist="O velho conta as quinas de todos os escudos que vê. São sempre cinco, e faz questão de to dizer.",
         real="As cinco quinas estão no escudo de Portugal desde os primeiros reis.",
         jogo="Usa a casa pequena do HeartGold, recolorida."),
    dict(n=13, tipo="centro", nome="Centro Pokémon", x=5, y=48, w=6, h=4, px=2, porta="#f4f0e6", barra=None,
         desc="Telhado vermelho, virado para o Toural.",
         hist="O primeiro Centro Pokémon da viagem. Curas a equipa e guardas Pokémon no computador.",
         real="Não existe na vida real; fica onde o Toural tem cafés e lojas.",
         jogo="Usa o Centro Pokémon do HeartGold: 6 por 4 mosaicos, medida confirmada no emulador. Já está no jogo."),
    dict(n=14, tipo="loja", nome="Loja", x=20, y=48, w=6, h=4, px=1, fundo=3.5, porta="#f4f0e6", barra=None,
         desc="Telhado azul, do outro lado da rua.",
         hist="Poké Balls, poções e pouco mais. É a primeira loja do jogo.",
         real="Não existe na vida real; o Toural sempre foi o largo do comércio.",
         jogo="Usa a loja do HeartGold: 6 por 4 mosaicos. Já está no jogo."),
    dict(n=16, tipo="casa", nome="Casa de Couros", x=6, y=57, w=4, h=5, px=1, fundo=4, porta="#3f6fd0", barra=None,
         desc="Casa de um antigo curtidor, a sul do Toural.",
         hist="O dono dá-te a Cana Velha e manda-te experimentá-la nos tanques.",
         real="A zona de Couros viveu durante séculos de curtir peles.",
         jogo="Usa a casa pequena do HeartGold, recolorida."),
]
sitios = [
    dict(n=2, nome="Terreiro da Ordem", foco=[13, 16], area=[9, 14, 22, 17],
         desc="Largo de terra batida diante do castelo.",
         hist="O Sargento Bento treina aqui os recrutas. Depois da prova da Mafalda, é ele que te explica o que a Ordem faz.",
         real="Diante do castelo há um terreiro aberto, de onde se vê a cidade.",
         jogo="Faz-se com mosaicos de terra, que o gerador já sabe pôr."),
    dict(n=3, nome="Campo de São Mamede", foco=[23, 14], area=[24, 6, 29, 15],
         desc="Campo de erva alta ao lado do castelo.",
         hist="Erva alta com Pokémon selvagens. Os escudeiros treinam aqui.",
         real="Foi perto de Guimarães, em 1128, que D. Afonso Henriques venceu a batalha de São Mamede.",
         jogo="Erva alta, como o canteiro do professor. Precisa da lista de Pokémon selvagens da cidade."),
    dict(n=5, nome="Estátua do rei fundador", foco=[12, 22], area=[11, 19, 13, 21],
         desc="Estátua de um rei de espada e escudo, num plinto de calçada.",
         hist="Uma placa fala do rei que fundou o reino. Guardo este sítio para um dos teus Pokémon inventados, quando me mandares a lista.",
         real="A estátua de D. Afonso Henriques, de Soares dos Reis, está junto ao castelo.",
         jogo="Forma nova pequena, feita no terreno. Até lá, uma placa."),
    dict(n=7, nome="Muralha e porta da vila", foco=[15, 31], area=[0, 30, 31, 30],
         desc="A muralha antiga separa a colina do castelo do resto da cidade.",
         hist="O guarda da porta só te deixa subir ao castelo depois do combate com o Vasco no Toural.",
         real="Guimarães teve muralha a toda a volta; hoje restam alguns troços.",
         jogo="Já está no jogo, em granito, feita no terreno."),
    dict(n=9, nome="Largo da Oliveira", foco=[20, 42], area=[17, 39, 27, 44],
         desc="Largo de calçada com a oliveira e o Padrão do Salado.",
         hist="Quem ouvir a lenda da oliveira e voltar de manhã recebe a Semente Milagre.",
         real="A lenda diz que a oliveira do largo secou e voltou a dar folha. O Padrão do Salado é um alpendre gótico que lembra a batalha de 1340.",
         jogo="Calçada já existe. A oliveira pode ser uma árvore do HeartGold; o padrão é uma forma nova pequena."),
    dict(n=10, nome="Praça de Santiago", foco=[9, 42], area=[4, 39, 14, 44],
         desc="Praça medieval, com as casas viradas para ela.",
         hist="Há sempre alguém com quem falar, e um treinador que quer combater.",
         real="A Praça de Santiago é uma das mais antigas da cidade, hoje cheia de esplanadas.",
         jogo="Mosaicos de calçada e casas que o jogo já tem."),
    dict(n=15, nome="Largo do Toural", foco=[14, 54], area=[4, 52, 27, 56],
         desc="O largo grande da cidade, com chafariz e a inscrição na muralha.",
         hist="O Vasco espera-te aqui para o primeiro combate a sério. Na muralha lê-se «Aqui nasceu Portugal».",
         real="A frase «Aqui nasceu Portugal» está escrita numa torre da muralha antiga, virada para o Toural.",
         jogo="Calçada e um troço de muro com a inscrição; o chafariz é uma forma nova pequena."),
    dict(n=17, nome="Tanques de Couros", foco=[19, 59], area=[20, 58, 26, 59],
         desc="Tanques de pedra cheios de água, a sul do Toural.",
         hist="O primeiro sítio do jogo onde podes pescar.",
         real="Nos tanques de granito da zona de Couros curtiam-se as peles, junto à ribeira.",
         jogo="Mosaicos de água com margem, que o gerador já faz."),
    dict(n=18, nome="Caminho da Penha", foco=[28, 53], area=[28, 53, 31, 54],
         desc="Caminho de terra para a serra, a leste. Fechado na primeira visita.",
         hist="Fica para mais tarde: leva a uma missão secundária na serra.",
         real="A Penha é a serra por cima da cidade; sobe-se lá de teleférico.",
         jogo="Uma personagem a barrar o caminho, como os bloqueios do HeartGold."),
]
muro = lambda x, t=None: dict(tipo="muro", x=x, y=30, texto=t or "Muralha antiga de granito.")
objetos = (
    [muro(x) for x in range(0, 14)] + [muro(x) for x in range(18, 32)] +
    [dict(tipo="muro", x=12, y=51, texto="AQUI NASCEU PORTUGAL"), dict(tipo="muro", x=13, y=51, texto="AQUI NASCEU PORTUGAL"),
     dict(tipo="muro", x=18, y=51, texto="Troço da muralha antiga."), dict(tipo="muro", x=19, y=51, texto="Troço da muralha antiga."),
     dict(tipo="estatua", x=12, y=20, texto="Ao rei que fundou o reino."),
     dict(tipo="fonte", x=11, y=54, texto="Chafariz do Toural."),
     dict(tipo="padrao", x=25, y=42, texto="Padrão do Salado."),
     dict(tipo="oliveira", x=19, y=41, texto="A oliveira do largo. Dizem que secou e voltou a dar folha."),
     dict(tipo="sinal", x=8, y=15, texto="Castelo de Guimarães. Guarda de honra da Ordem."),
     dict(tipo="sinal", x=25, y=26, texto="Paço dos Duques. Museu."),
     dict(tipo="sinal", x=17, y=61, texto="Guimarães: o berço da nação"),
     dict(tipo="sinal", x=2, y=52, texto="Rota 2: Braga"),
     dict(tipo="sinal", x=19, y=57, texto="Tanques de Couros. Aqui curtiam-se as peles."),
     dict(tipo="cancela", x=30, y=53, texto="Caminho da Penha: fechado por agora."), dict(tipo="cancela", x=30, y=54, texto="Caminho da Penha: fechado por agora.")]
)
saidas = [
    dict(lado="Sul", x0=15, y0=63, x1=16, y1=63, dx=0, dy=1, texto="Rota 1, para Entre-os-Rios"),
    dict(lado="Oeste", x0=0, y0=53, x1=0, y1=54, dx=-1, dy=0, texto="Rota 2, para Braga"),
    dict(lado="Leste", x0=31, y0=53, x1=31, y1=54, dx=1, dy=0, texto="Caminho da Penha (fechado na primeira visita)"),
]
vila = dict(id="guim", nome="Guimarães", W=W, H=H, inicio=[15, 62],
            ideia="A primeira cidade da viagem. Entra-se pelo sul, sobe-se a rua de Santa Maria pelo Toural e pelos largos do burgo, passa-se a muralha e chega-se ao castelo, no alto.",
            real="Na vida real, o centro histórico sobe do Toural até à colina do castelo, com o Largo da Oliveira e a Praça de Santiago a meio. É Património Mundial.",
            nota="Esta planta é a que está no jogo desde o teste 7: dois blocos empilhados (32 por 64 passos), mata em blocos de dois por dois e prédios com as medidas do HeartGold.",
            mosaicos=mos, arvores=[], arv2=arv2, predios=predios, sitios=sitios, objetos=objetos, saidas=saidas)

def grelha(v):
    """devolve a grelha final (tipo por mosaico) e verifica sobreposicoes e as regras do jogo."""
    assert v["W"] % 32 == 0 and v["H"] % 32 == 0, "a planta tem de ser feita de blocos de 32x32"
    g = [["erva"] * v["W"] for _ in range(v["H"])]
    for t, x0, y0, x1, y1 in v["mosaicos"]:
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1): g[y][x] = t
    oc = {}
    for p in v["predios"]:
        assert p["y"] // 32 == (p["y"] + p["h"] - 1) // 32 and p["x"] // 32 == (p["x"] + p["w"] - 1) // 32, ("predio a cavalo em dois blocos", p["nome"])
        for y in range(p["y"], p["y"] + p["h"]):
            for x in range(p["x"], p["x"] + p["w"]):
                assert g[y][x] in ("erva", "flores"), ("predio em cima de", g[y][x], p["nome"], x, y)
                assert (x, y) not in oc, ("predios sobrepostos", p["nome"], oc[(x, y)]); oc[(x, y)] = p["nome"]
        px, py = p["x"] + p.get("px", p["w"] // 2), p["y"] + p["h"]
        assert g[py][px] in ("caminho", "calcada"), ("porta sem caminho", p["nome"], px, py, g[py][px])
    for o in v["objetos"]:
        assert (o["x"], o["y"]) not in oc, ("objeto dentro de predio", o)
        oc[(o["x"], o["y"])] = o["tipo"]
    arv = set()
    for x0, y0, x1, y1 in v.get("arv2", []):
        assert x0 % 2 == 0 and y0 % 2 == 0 and x1 % 2 == 1 and y1 % 2 == 1, ("mata fora da grelha de 2x2", x0, y0, x1, y1)
        for by in range(y0, y1, 2):
            for bx in range(x0, x1, 2):
                cs = [(bx + i, by + j) for i in (0, 1) for j in (0, 1)]
                if all(g[y][x] == "erva" and (x, y) not in oc for x, y in cs): arv.update(cs)
    # regra das copas: a sul de uma rua ou largo, a mata so comeca duas linhas abaixo
    for (x, y) in arv:
        for k in (1, 2):
            assert y - k < 0 or g[y - k][x] not in ("calcada", "caminho"), ("mata demasiado perto de uma rua a norte", x, y)
    return g, arv

if __name__ == "__main__":
    g, arv = grelha(vila)
    L = {"erva": ".", "agua": "~", "areia": ":", "calcada": "#", "ponte": "=", "caminho": "-", "cais": "c", "vinha": "v", "alta": "\"", "flores": "*"}
    lin = [[L[t] for t in r] for r in g]
    for (x, y) in arv: lin[y][x] = "T"
    for p in predios:
        for y in range(p["y"], p["y"] + p["h"]):
            for x in range(p["x"], p["x"] + p["w"]): lin[y][x] = "ABCDEFGHIJKLMNOPQRS"[p["n"]]
        lin[p["y"] + p["h"]][p["x"] + p.get("px", p["w"] // 2)] = "p"
    for o in objetos: lin[o["y"]][o["x"]] = {"sinal": "s", "fonte": "o", "muro": "M", "estatua": "E", "padrao": "P", "oliveira": "O", "cancela": "X"}[o["tipo"]]
    for y, r in enumerate(lin): print("%2d %s%s" % (y, "".join(r), "  <- costura entre blocos" if y == 31 else ""))
    print("ok", len(json.dumps(vila)))
