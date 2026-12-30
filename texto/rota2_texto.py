"""Textos da Rota 2 (375), das casas de passagem (379) e das termas (377). Correr DEPOIS de aplicar_texto.py."""
T = '/home/claude/hg/portugal/texto'; DEST = '/home/claude/hg/hg-engine/data/text/custom'
TEXTOS = {
 '375': ['', '', 'O Ave nasce na serra da Cabreira\\ne passa aqui já largo.\\rA ponte é antiga.\\nAgarra-te à guarda e olha para baixo.',
         'Rota 2\\nGuimarães - Braga', 'Rota 2\\nBraga, já a seguir', 'Termas das Taipas\\nÁguas quentes desde os romanos',
         'Citânia de Briteiros\\nAldeia de pedra com dois mil anos', 'Uma casa redonda de pedra.\\rSó sobraram as paredes,\\nmas a entrada ainda se vê.',
         'A água sai quente da terra.\\rCheira um bocado a ovo.'],
 '379': ['Braga tem o primeiro ginásio\\nda viagem. É de Planta.\\rLeva Pokémon de Fogo\\nou que saibam voar.',
         'O socalco da rota só se desce.\\rPara Braga vai-se pelas termas.',
         'Sais por ali e estás em Braga.\\rO ginásio é a estufa de vidro,\\nao cimo do jardim.'],
 '377': ['Bem-vindo às Termas das Taipas!\\rA água quente faz bem a pessoas\\ne a Pokémon.\\rQueres descansar um bocadinho?\\r',
         'Pronto, a tua equipa\\nestá como nova!'],
}
for n, m in TEXTOS.items():
    orig = open(f'{T}/orig_{n}.txt', encoding='utf-8', newline='').read()
    open(f'{DEST}/{n}.txt', 'w', encoding='utf-8', newline='').write('\r\n'.join(m) + ('\r\n' if orig.endswith('\r\n') else ''))
    for l in m:
        for p in l.replace('\\r', '\\n').split('\\n'):
            if len(p) > 37: print('LINHA COMPRIDA', n, len(p), p)
        for b in l.split('\\r'):
            if b.count('\\n') > 1: print('TRES LINHAS SEM LIMPAR', n, b)
