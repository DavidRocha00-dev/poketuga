"""Extrai um arquivo de texto original para o formato do hg-engine (data/text/custom/NNN.txt) e confirma que volta a dar o binario original.
uso: extrair.py NNN [NNN...]"""
import sys, subprocess, struct, os
HG = '/home/claude/hg/hg-engine'
def extrair(n):
    bruto = f'/tmp/txt/{n}.txt'
    subprocess.run([f'{HG}/tools/msgenc', '-d', '-c', f'{HG}/charmap.txt', bruto, f'{HG}/build/text/7_{n}'], check=True, capture_output=True)
    t = open(bruto, encoding='utf-8', newline='').read()
    msgs = t.split('\r\n')
    assert msgs[-1] == ''; msgs.pop()
    total = struct.unpack_from('<H', open(f'{HG}/build/text/7_{n}', 'rb').read(), 0)[0]
    assert len(msgs) == total, (n, len(msgs), total)
    esc = [m.replace('\n', '\\n').replace('\r', '\\r').replace('\f', '\\f') for m in msgs]
    saida = f'/home/claude/hg/portugal/texto/orig_{n}.txt'
    open(saida, 'w', encoding='utf-8', newline='').write('\r\n'.join(esc) + '\r\n')
    key = [l.split(',')[1].strip() for l in open(f'{HG}/data/text/keys.csv') if l.startswith(n + ',')][0]
    subprocess.run([f'{HG}/tools/msgenc', '-e', '-c', f'{HG}/charmap.txt', '-k', key, saida, f'/tmp/rt_{n}.bin'], check=True, capture_output=True)
    igual = open(f'/tmp/rt_{n}.bin', 'rb').read() == open(f'{HG}/build/text/7_{n}', 'rb').read()
    print(n, len(msgs), 'mensagens', 'IGUAL ao original' if igual else 'DIFERENTE')
    return igual
if __name__ == '__main__':
    ok = all([extrair(n) for n in sys.argv[1:]]); sys.exit(0 if ok else 1)
