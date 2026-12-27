"""Scoring of the frozen model with the first test's own code (cells of notebook 50, run as they stand).

`run(root)` is the first test itself. For the lakes in Asia, `run(root, dict(sha=..., lakes=24))` changes only the lines swapped in
`source`: the outburst list's fingerprint, the number of lakes, the region names and the groups reported beside the verdict. `root` is the
folder with lakes.json, frozen_model.json and one folder per lake from notebooks 06 and 07; the results go to `root`/frozen_test.
"""
import hashlib
import json
import os
import re

NB50 = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'notebooks', '50_precursor_multilake.ipynb')
CELLS = (2, 4, 6, 18)                       # settings; daily variables; functions; the frozen test
CELLS_SHA = 'a7ed364d032eb53a657b8b499e5920fd4f5a088db6bd89fcda0c9981f00353dc'
KKH, INNER = 'Karakoram and West Kunlun', 'East Kunlun and inner Tibet'


def events_sha(lakes, start, end):
    """Fingerprint of the outbursts dated within 10 days, by the first test's formula."""
    lines = sorted(f"{k}|{e['lo']}|{e['hi']}" for k, v in lakes.items() if v.get('role') == 'test' for e in v['events']
                   if e['precise'] and e['lo'] >= start and e['hi'] <= end)
    return len(lines), hashlib.sha256('\n'.join(lines).encode()).hexdigest()


def swap(s, a, b, n=1):
    assert s.count(a) == n, (a, s.count(a))
    return s.replace(a, b)


def source(root, asia=None):
    """The four cells as text; asia = dict(sha=..., lakes=24) changes what differs between the two tests."""
    cells = json.load(open(NB50))['cells']
    c2, c4, c6, c18 = four = [''.join(cells[i]['source']) for i in CELLS]
    assert hashlib.sha256('\n'.join(four).encode()).hexdigest() == CELLS_SHA, 'notebook 50 is not the version fixed for the test'
    c2 = swap(c2, "MODE = 'develop'", "MODE = 'frozen test'")
    c2 = swap(c2, "DRIVE = '/content/drive/MyDrive'", f'DRIVE = {os.path.dirname(root)!r}')
    c2 = swap(c2, "ROOT = f'{DRIVE}/IceWatch_multilake'", f'ROOT = {root!r}')
    if asia:
        c2 = re.sub(r'^FLAGGED = \{.*?\}\n', 'FLAGGED = {}\n', c2, count=1, flags=re.S | re.M)
        assert 'FLAGGED = {}\n' in c2 and 'viedma' not in c2
        c18 = re.sub(r"EVENTS_SHA = '[0-9a-f]{64}'", f"EVENTS_SHA = '{asia['sha']}'", c18, count=1)
        c18 = swap(c18, 'N_TEST_LAKES, MIN_FOOTPRINT_KM2, PX_KM2 = 17,', f"N_TEST_LAKES, MIN_FOOTPRINT_KM2, PX_KM2 = {asia['lakes']},")
        c18 = swap(c18, "FROZEN_GROUPS = 'lake + drivers', ['lake + drivers', 'lake (S2)', 'all variables']",
                   "FROZEN_GROUPS = 'lake + drivers', ['lake + drivers', 'lake (S2)']")       # no Sentinel-1 at these lakes
        c18 = swap(c18, "REGION = {k: 'Patagonia' if LK[k]['lat'] < 0 else 'Alaska' for k in NEW_LAKES}",
                   f"REGION = {{k: {KKH!r} if k.startswith(('karakoram', 'w_kunlun')) else {INNER!r} for k in NEW_LAKES}}")
        c18 = swap(c18, "for reg in ('Alaska', 'Patagonia'):", f'for reg in ({KKH!r}, {INNER!r}):')
    return [c2, c4, c6, c18]


def run(root, asia=None, quiet=False):
    """Runs the four cells in one namespace and returns it."""
    import matplotlib
    matplotlib.use('Agg')
    ns = {'__name__': 'asia_scoring_cells'}
    for s in source(root, asia):
        if quiet:
            import contextlib
            import io
            with contextlib.redirect_stdout(io.StringIO()):
                exec(compile(s, 'notebook 50', 'exec'), ns)
        else:
            exec(compile(s, 'notebook 50', 'exec'), ns)
    return ns


def beside(ns, snow=(), listed=()):
    """Fixed before the data came: what is reported beside the verdict at the lakes in Asia."""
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
    t = E[E.tested]
    out['with a clear view 1 to 14 days before'] = (int(t[t.clear_view].caught.sum()), int(t.clear_view.sum()))
    out['without a clear view'] = (int(t[~t.clear_view].caught.sum()), int((~t.clear_view).sum()))
    ks = set(snow)
    t2 = t[[f'{a}|{b}' not in ks for a, b in zip(t.lake, t.lo)]]
    out['without the outbursts under snow'] = (int(t2.caught.sum()), len(t2))
    kl = set(listed)
    in_list = np.array([f'{a}|{b}' in kl for a, b in zip(t.lake, t.lo)])
    out['in the published list'] = (int(t[in_list].caught.sum()), int(in_list.sum()))
    out['not in the published list'] = (int(t[~in_list].caught.sum()), int((~in_list).sum()))
    octo = t.hi >= t.lo.str[:4] + '-10-01'
    out['without windows that reach October'] = (int(t[~octo].caught.sum()), int((~octo).sum()))
    # alerts on other days that have a lake
    sc = D[f'scored{H}'].values & np.isfinite(FP) & ROWS
    y, lp = D[f'y{H}'].values, D.lake_present.values
    m = sc & (y == 0) & lp
    out['alert rate on other days with a lake'] = round(float((FP[m] >= T).mean()), 3)
    cal = sc & np.isfinite(CAL)
    # the calendar at the same number of alerts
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
