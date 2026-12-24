import sys, importlib, warnings; warnings.filterwarnings('ignore')
sys.path.insert(0, '.')
from core import Bank
G = {}
for m in ('g12', 'g345', 'g678', 'g910', 'gx'):
    try:
        mod = importlib.import_module(m)
        for k, v in mod.G.items(): G.setdefault(k, []).extend(v)
    except ModuleNotFoundError: pass
for lid in sorted(G, key=lambda s: int(s[1:])):
    b = Bank(int(lid[1:]) * 7919); b.neg = True
    try:
        b.fill(G[lid]); print(lid, 'mẫu', len(G[lid]), 'cap', b.maxcap)
    except AssertionError as e: print(lid, 'THIẾU', e, len(G[lid]))
