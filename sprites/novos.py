"""Novos Pokemon inventados: cada um no seu ficheiro em nv/ (nv/base.py tem o comum)."""
import importlib, sys
sys.path.insert(0, '/home/claude/sprites/nv')
import base
importlib.reload(base)
for _n in ('touro3', 'lobo3', 'encoberto', 'galo', 'baleia', 'lobo1', 'lobo2', 'touro1', 'touro2', 'cao1', 'cao2', 'burro', 'lince1', 'lince2', 'ourico1', 'ourico2',
           'cegonha1', 'cegonha2', 'sardinha1', 'sardinha2', 'caravela'):
    try:
        _m = importlib.import_module(_n)
        importlib.reload(_m)
        globals()[_n] = getattr(_m, _n)
    except ModuleNotFoundError:
        pass
