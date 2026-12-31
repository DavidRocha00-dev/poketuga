"""As zonas do Ato 1 feitas pelo motor comum, pela ordem dos pacotes de texturas (area 108 em diante)."""
import os, rota4_jogo, braganca_jogo, miranda_jogo, rota5_jogo, rota6_jogo, regua_jogo, rota7_jogo, rota8_jogo
MODULOS = [rota4_jogo, braganca_jogo, miranda_jogo, rota5_jogo, rota6_jogo, regua_jogo, rota7_jogo, rota8_jogo]
if os.environ.get('PORTO', '1'):
    import porto_jogo; MODULOS.append(porto_jogo)
