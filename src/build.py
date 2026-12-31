import json, glob, importlib, sys, collections
sys.path.insert(0, '.')
import lib
for f in sorted(glob.glob('r_*.py')):
    importlib.import_module(f[:-3])
ids = collections.Counter(r['id'] for r in lib.ALL)
dup = [k for k, v in ids.items() if v > 1]
assert not dup, dup
titles = collections.Counter(r['t']['ar'] for r in lib.ALL)
assert not [k for k, v in titles.items() if v > 1], [k for k, v in titles.items() if v > 1]
UN = {'g', 'kg', 'ml', 'l', 'cup', 'tbsp', 'tsp', 'pc', 'pinch', 'pack', 'can'}
CATS = {'oriental', 'cake', 'cold', 'western', 'cookies'}
ARTS = {'kunafa', 'tray', 'cup', 'cookie', 'roll', 'ball', 'pie', 'donut', 'glass', 'cake'}
for r in lib.ALL:
    assert r['cat'] in CATS and r['art'] in ARTS and r['diff'] in (1, 2, 3), r['id']
    for i in r['ing']:
        assert len(i) == 4 and i[1] in UN and (i[0] is None or i[0] > 0), (r['id'], i)
    for s in r['steps']:
        assert len(s) in (2, 3) and s[0] and s[1], (r['id'], s)
    # quick only by time; drop a "quick" tag that disagrees
    r['tags'] = [t for t in r['tags'] if t != 'quick']
json.dump({'version': 1, 'recipes': lib.ALL}, open('../data/recipes.json', 'w'), ensure_ascii=False, separators=(',', ':'))
c = collections.Counter(r['cat'] for r in lib.ALL)
print(len(lib.ALL), dict(c), 'healthy', sum('healthy' in r['tags'] for r in lib.ALL), 'quick', sum(r['time'] <= 20 for r in lib.ALL))
