"""Scoring of the frozen model with the first test's own code (cells of notebook 50, run as they stand).

Usage: python scripts/asia_scoring.py <folder IceWatch_multilake> [nearby | farther | all]

`nearby` is the test: the lakes of the Karakoram and West Kunlun. `farther` (East Kunlun, inner Tibet) and `all` are reported beside it.
The folder holds the lakes measured by notebooks 06, 07 and 15, the lakes.json of notebook 06 and a copy of data/frozen_model.json; the
results go to its subfolder asia_test_<set>. The lakes in Asia and their outbursts come from data/asia_outbursts.json; the scoring stops if
their fingerprint is not the one registered below. In the code of notebook 50 only the lines swapped in `source` change: the lake list and
its fingerprint, the region names, the groups beside the verdict, the output folder, and the rounding of an outline's size (four decimals,
one pixel, instead of three). `run(folder)` without a set is the first test itself.
"""
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NB50 = os.path.join(HERE, '..', 'notebooks', '50_precursor_multilake.ipynb')
OUTBURSTS = os.path.join(HERE, '..', 'data', 'asia_outbursts.json')
TABLE = os.path.join(HERE, '..', 'data', 'IceWatch_asia_outbursts.csv')
CELLS = (2, 4, 6, 18)                       # settings; daily variables; functions; the frozen test
CELLS_SHA = 'a7ed364d032eb53a657b8b499e5920fd4f5a088db6bd89fcda0c9981f00353dc'
KKH, INNER = 'Karakoram and West Kunlun', 'East Kunlun and inner Tibet'
SETS = {'nearby': dict(lakes=11, sha='a155ccf30bbc23d0ef5ee4fd72f5e6daa24d1459746ea24e86b4f2958772c2d3', regions={'karakoram': 'Karakoram', 'w_kunlun': 'West Kunlun'}),
        'farther': dict(lakes=13, sha='7d547ce91fbd1cf15abef08e7d45d2a9000bd812a42c24f964ea4f6a1c904bfd', regions={'e_kunlun': 'East Kunlun', 'tibet': 'inner Tibet'}),
        'all': dict(lakes=24, sha='333b4346ea91e76a3dbc1049fb4fb3add1ee14013a9d7739d15b5a81d1c631ec', regions={'karakoram': KKH, 'w_kunlun': KKH, 'e_kunlun': INNER, 'tibet': INNER})}


def swap(s, a, b, n=1):
    assert s.count(a) == n, (a, s.count(a))
    return s.replace(a, b)


def source(root, which=None, digits=4):
    """The four cells as text; `which` changes what differs between the first test and the lakes in Asia."""
    cells = json.load(open(NB50, encoding='utf-8'))['cells']
    c2, c4, c6, c18 = four = [''.join(cells[i]['source']) for i in CELLS]
    assert hashlib.sha256('\n'.join(four).encode()).hexdigest() == CELLS_SHA, 'notebook 50 is not the version fixed for the test'
    c2 = swap(c2, "MODE = 'develop'", "MODE = 'frozen test'")
    c2 = swap(c2, "DRIVE = '/content/drive/MyDrive'", f'DRIVE = {os.path.dirname(root)!r}')
    c2 = swap(c2, "ROOT = f'{DRIVE}/IceWatch_multilake'", f'ROOT = {root!r}')
    if which:
        S = SETS[which]
        c2 = swap(c2, "CFG = json.load(open(f'{ROOT}/lakes.json'))\n",
                  "CFG = json.load(open(f'{ROOT}/lakes.json'))\n"
                  "CFG['lakes'] = {**{k: v for k, v in CFG['lakes'].items() if v.get('role') == 'development'}, **ASIA}\n")
        c2 = swap(c2, "OUT = f'{ROOT}/frozen_test'", f"OUT = f'{{ROOT}}/asia_test_{which}'")
        c2 = re.sub(r'^FLAGGED = \{.*?\}\n', 'FLAGGED = {}\n', c2, count=1, flags=re.S | re.M)
        assert 'FLAGGED = {}\n' in c2 and 'viedma' not in c2
        c18 = re.sub(r"EVENTS_SHA = '[0-9a-f]{64}'", f"EVENTS_SHA = '{S['sha']}'", c18, count=1)
        c18 = swap(c18, 'N_TEST_LAKES, MIN_FOOTPRINT_KM2, PX_KM2 = 17,', f"N_TEST_LAKES, MIN_FOOTPRINT_KM2, PX_KM2 = {S['lakes']},")
        c18 = swap(c18, "['footprint'].sum() * PX_KM2), 3)", f"['footprint'].sum() * PX_KM2), {digits})")
        c18 = swap(c18, "FROZEN_GROUPS = 'lake + drivers', ['lake + drivers', 'lake (S2)', 'all variables']",
                   "FROZEN_GROUPS = 'lake + drivers', ['lake + drivers', 'lake (S2)']")       # no Sentinel-1 at these lakes
        c18 = swap(c18, "REGION = {k: 'Patagonia' if LK[k]['lat'] < 0 else 'Alaska' for k in NEW_LAKES}",
                   f"REGION = {{k: next(r for p, r in {S['regions']!r}.items() if k.startswith(p)) for k in NEW_LAKES}}")
        c18 = swap(c18, "for reg in ('Alaska', 'Patagonia'):", f"for reg in {tuple(dict.fromkeys(S['regions'].values()))!r}:")
    return [c2, c4, c6, c18]


def run(root, which=None, quiet=False, digits=4, outbursts=OUTBURSTS):
    """Runs the four cells in one namespace and returns it. digits=3 is the first test's rounding of an outline's size."""
    import contextlib
    import io
    import matplotlib
    matplotlib.use('Agg')
    root = os.path.abspath(root)
    ns = {'__name__': 'asia_scoring_cells'}
    if which:
        J, had = json.load(open(outbursts, encoding='utf-8')), json.load(open(f'{root}/lakes.json', encoding='utf-8'))
        assert (J['start'], J['end']) == (had['start'], had['end'])
        ns['ASIA'] = {k: v for k, v in J['lakes'].items() if k.startswith(tuple(SETS[which]['regions']))}
    for s in source(root, which, digits):
        with contextlib.redirect_stdout(io.StringIO()) if quiet else contextlib.nullcontext():
            exec(compile(s, 'notebook 50', 'exec'), ns)
    return ns


def beside(ns):
    """Fixed before any score: what is reported beside the verdict at the lakes in Asia."""
    import numpy as np
    import pandas as pd
    D, FP, CAL, EV, TK, H = ns['D'], ns['FP'][ns['PRIMARY_GROUP']], ns['CAL'][ns['PRIMARY']], ns['EVENTS'], ns['TESTK'], ns['PRIMARY']
    ROWS, L, T, ev_all = ns['TEST_ROWS'], ns['LAKE_ARR'], ns['THRESH'], ns['ev1']
    E = EV[EV.lake.isin(TK)].reset_index(drop=True)
    E = E.assign(tested=[e['tested'] for e in ev_all], caught=[e['caught'] for e in ev_all])
    out = {}
    # a clear, unfrozen Sentinel-2 view 1 to 14 days before
    seen = []
    for e in E.itertuples():
        O, a = ns['OBS'][e.lake], pd.Timestamp(e.lo)
        seen.append(bool(((O.date < a) & (O.date >= a - pd.Timedelta(days=14))).any()))
    E['clear_view'] = seen
    snow = {(k, e['lo']) for k, v in ns['ASIA'].items() for e in v['events'] if e.get('snow')}
    P = pd.read_csv(TABLE).dropna(subset=['in_published_list'])
    listed = set(zip(P.lake.str.lower().str.replace(' ', '_'), P.last_view_with_lake))
    E['under_snow'] = [k in snow for k in zip(E.lake, E.lo)]
    E['in_published_list'] = [k in listed for k in zip(E.lake, E.lo)]
    t = E[E.tested]
    pair = lambda x: (int(x.caught.sum()), len(x))
    out['with a clear view 1 to 14 days before'] = pair(t[t.clear_view])
    out['without a clear view'] = pair(t[~t.clear_view])
    out['without the outbursts under snow'] = pair(t[~t.under_snow])
    out['in the published list'] = pair(t[t.in_published_list])
    out['not in the published list'] = pair(t[~t.in_published_list])
    out['without windows that reach October'] = pair(t[t.hi < t.lo.str[:4] + '-10-01'])
    # alerts on other days that have a lake
    sc = D[f'scored{H}'].values & np.isfinite(FP) & ROWS
    y, lp = D[f'y{H}'].values, D.lake_present.values
    m = sc & (y == 0) & lp
    out['alert rate on other days with a lake'] = round(float((FP[m] >= T).mean()), 3)
    # the calendar at the same number of alerts
    cal = sc & np.isfinite(CAL)
    k = int((FP[cal & (y == 0)] >= T).sum())
    q = np.sort(CAL[cal & (y == 0)])[::-1]
    thr = q[k] if k < len(q) else -1
    hit = 0
    for e, ok in zip(E.itertuples(), E.tested):
        if ok:
            w = cal & (y == 1) & (L == e.lake) & (ns['DATE_ARR'] >= np.datetime64(pd.Timestamp(e.lo) - pd.Timedelta(days=H))) & (ns['DATE_ARR'] < np.datetime64(e.lo))
            hit += bool((CAL[w] > thr).any())
    out["each lake's own calendar at the same alert rate"] = (hit, int(E.tested.sum()))
    return out, E


if __name__ == '__main__':
    if len(sys.argv) < 2 or (sys.argv[2:] or ['nearby'])[0] not in SETS:
        sys.exit(__doc__)
    done = run(sys.argv[1], (sys.argv[2:] or ['nearby'])[0])
    print('\nOutbursts caught, of those tested, and other comparisons fixed in advance:')
    for name, value in beside(done)[0].items():
        print(f'  {name}: ' + (f'{value[0]} of {value[1]}' if isinstance(value, tuple) else f'{value:.1%}'))
