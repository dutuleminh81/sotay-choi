import sys, importlib, re
sys.path.insert(0, '.')
mods = sys.argv[1:]
for m in mods:
    G = importlib.import_module(m).G
    for lid, gens in G.items():
        from core import Bank
        try:
            b = Bank(hash(lid) % 1000).fill(gens)
            bad = [q for k in b for q in b[k] if q['q'].count('$') % 2 or any(c.count('$') % 2 for c in q.get('c', []))]
            print(lid, 'OK', len(b['mc']), len(b['tf']), len(b['sa']), 'bad$', len(bad))
        except AssertionError as e: print(lid, 'THIẾU', e)
