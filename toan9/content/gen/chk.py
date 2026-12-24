"""Thử các bộ mẫu: đủ 100 câu mỗi bài, dấu $ chẵn, in mẫu thử. Dùng: python3 chk.py g9a [-v]"""
import sys, importlib, warnings; warnings.filterwarnings('ignore')
from core import Bank
import random
for m in [a for a in sys.argv[1:] if a[0] != '-']:
    for lid, gens in importlib.import_module(m).G.items():
        b = Bank(1); b.neg = lid in ('b1','b2','b3','b4','b5','b6','b18','b19','b20','b21')
        out = b.fill(gens); bad = [q for k in out for q in out[k] if q['q'].count('$') % 2 or any(c.count('$') % 2 for c in q.get('c', [])) or q['e'].count('$') % 2 or '--' in q['q'] or '+-' in q['q'].replace('+-', '+-') and '+-' in q['q']]
        print(lid, 'mẫu', len(gens), 'cap', b.maxcap, 'lỗi', [q['q'] for q in bad][:3])
        if '-v' in sys.argv:
            r = random.Random(5)
            for f in gens:
                p = None
                while p is None: p = f(r)
                print('  *', p.get('stmt') or p['q'], '=>', p.get('truth', p.get('num', p.get('a'))), '| sai:', p.get('wrong', ''), '|', p['e'])
