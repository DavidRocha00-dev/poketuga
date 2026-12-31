"""Textos da Rota 3 (378): rua, casas de passagem, Casa do Penedo, abrigo e placas. Correr DEPOIS de aplicar_texto.py."""
import re, sys; sys.path.insert(0, '/home/claude/hg/portugal/texto')
from vila_texto import fala, N, SN
DEST = '/home/claude/hg/hg-engine/data/text/custom'
R3 = ['', 'Rota 3\\nBraga - Vila Real', 'Rota 3\\nVila Real, já a seguir', 'Casa do Penedo\\nFafe', 'Ponte do Tâmega\\nMondim de Basto', 'Fisgas de Ermelo\\nMiradouro pelas escadas', 'Planalto do Alvão\\nAbrigo do pastor', 'Atalho para Braga\\nSó se desce',
      'Um espigueiro de granito.|Guarda o milho longe da humidade e dos ratos.', 'Uma eólica enorme.|Hoje não há vento que chegue para lhe mexer as pás.', 'Fojo do lobo.|Os muros apertam até ao fundo. Era aqui que se apanhavam os lobos.',
      'As Fisgas de Ermelo! A água cai de um degrau para o outro.|Dizem que há uma gruta lá em baixo, ao lado da queda.|A pé não se chega lá. Só a nadar.', 'Trago as ovelhas para cá na primavera.|Se te cansares, entra no abrigo. A porta está sempre aberta.',
      'A Rota 3 sobe a serra do Alvão.|Leva Poções: até Vila Real não há Centro Pokémon.', 'Vim de Braga ver a Casa do Penedo.|Está entre quatro pedras e não treme com o vento!', 'Vila Real fica já aí, depois da serra.|Que bela caminhada fizeste!',
      'Em Mateus há sempre gente à espera de um combate.|É do outro lado da ponte de Vila Real.', 'Bem-vindo à Casa do Penedo! As paredes são de pedra. O teto... também.|No inverno é fria, mas ainda nenhum temporal a levou.',
      'Entra, entra, que lá fora faz vento!|Queres descansar ao lume? ' + SN, 'Pronto! Tu e os teus Pokémon já têm outra cara.', 'Então boa caminhada. Cuidado com o fojo!']
def quebra(t): return t if '\\n' in t else fala(t, '')
m = [quebra(t) for t in R3]
open(f'{DEST}/378.txt', 'w', encoding='utf-8', newline='').write('\r\n'.join(m) + '\r\n')
for l in m:
    for p in re.split(r'\\[nrf]', l.replace(SN, '')):
        if len(p) > 38: print('LINHA COMPRIDA', len(p), p)
