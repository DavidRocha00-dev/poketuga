"""As zonas do Ato 1 feitas pelo motor comum, pela ordem dos pacotes de texturas (area 108 em diante)."""
import os, rota4_jogo, braganca_jogo, miranda_jogo, rota5_jogo, rota6_jogo, regua_jogo, rota7_jogo, rota8_jogo
MODULOS = [rota4_jogo, braganca_jogo, miranda_jogo, rota5_jogo, rota6_jogo, regua_jogo, rota7_jogo, rota8_jogo]
if os.environ.get('PORTO', '1'):
    import porto_jogo; MODULOS.append(porto_jogo)
import rota9_jogo; MODULOS.append(rota9_jogo)               # Ato 2: segundo mapa do jogo (linhas 100 em diante)
if os.environ.get('AVEIRO', '1'): import aveiro_jogo; MODULOS.append(aveiro_jogo)
if os.environ.get('VISEU', '1'): import rota10_jogo, viseu_jogo; MODULOS += [rota10_jogo, viseu_jogo]
if os.environ.get('GUARDA', '1') and os.environ.get('VISEU', '1'): import rota11_jogo, guarda_jogo; MODULOS += [rota11_jogo, guarda_jogo]
if os.environ.get('SERRA', '1') and guarda_jogo in MODULOS: import serra_jogo; MODULOS.append(serra_jogo)
import grottos_jogo; MODULOS.append(grottos_jogo)               # hidden grottos (mapa proprio; as entradas entram em guim_jogo.py, liga())
import missoes_jogo; MODULOS.append(missoes_jogo)               # missoes: castelo, clareira da Coca e o que entra nas outras terras (liga(), chamada em guim_jogo.py)
