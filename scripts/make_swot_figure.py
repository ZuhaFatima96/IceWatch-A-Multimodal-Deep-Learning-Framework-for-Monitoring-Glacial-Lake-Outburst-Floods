"""Lake levels from SWOT at four ice-dammed lakes: table and figure for the IceWatch paper.

Usage: python scripts/make_swot_figure.py data/swot <output folder>

Input: lakes.json and, for each lake, swot_bodies.csv (every SWOT water body near the lake) and lake_area.geojson
(the lake's usual area from Sentinel-2 and Landsat), all written by notebook 08.
Output: IceWatch_swot_lake_levels.csv and IceWatch_swot_lake_levels.png.

Rules for the level of a lake on one pass:
1. quality flag good or suspect (quality_f 0 or 1), level uncertainty (wse_u) up to 1 m, heights within the water body
   scattering (wse_std) by up to 6 m, and at least half of the body over the lake's usual area;
2. separate ponds are left out: bodies at one spot (250 m) and one level (3 m) seen on three or more passes beside a
   body that covers more of the lake and lies more than 5 m higher or lower;
3. bodies at one level (within 2 m) on one pass count together; the group covering most of the usual area is the lake,
   if it covers at least 5 % of that area;
4. a single pass more than 15 m above both neighbouring passes, or more than 15 m below both, is left out; where two
   neighbouring passes share the jump, the one that covers less of the lake goes.
"""
import json
import os
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from pyproj import Transformer

LAKES = {'cachet2_upstream': 'Above Cachet 2, Patagonia', 'hpn4': 'HPN4, Patagonia',
         'san_rafael_u004': 'San Rafael U004, Patagonia', 'fairweather_n746': 'Fairweather n746, Alaska'}
# Date_Min to Date_Max of each outburst since the lake's first SWOT level, global GLOF database version 4.2
OUTBURSTS = {'cachet2_upstream': [('2024-01-19', '2024-01-23'), ('2024-12-29', '2025-01-04'), ('2025-12-25', '2026-01-03')],
             'hpn4': [('2024-02-24', '2024-03-04'), ('2025-11-20', '2025-11-27')],
             'san_rafael_u004': [('2024-07-18', '2024-08-04'), ('2025-02-28', '2025-03-11'), ('2025-09-23', '2025-11-04'),
                                 ('2026-01-23', '2026-02-24')],
             'fairweather_n746': [('2023-10-08', '2023-10-21')]}
DATABASE_END = '2026-02-24'
# last Sentinel-2 image with a full lake and first with a mostly empty one, where the database has no outburst
IMAGES_ONLY = {'hpn4': [('2025-02-08', '2025-02-13')], 'fairweather_n746': [('2024-08-08', '2024-08-18')]}
MIN_OVER, MIN_COVER, MAX_U, MAX_SCATTER, SAME, JUMP = 0.5, 0.05, 1.0, 6.0, 2.0, 15.0


def without_ponds(u):
    u = u.sort_values('t').reset_index(drop=True)
    used, pond = np.zeros(len(u), bool), np.zeros(len(u), bool)
    top = u.sort_values('in_footprint_km2', ascending=False).drop_duplicates('visit').set_index('visit')
    for i in range(len(u)):
        if used[i]:
            continue
        m = ((np.hypot(u.x - u.x[i], u.y - u.y[i]) <= 250) & ((u.wse - u.wse[i]).abs() <= 3)).values & ~used
        used |= m
        c = u[m]
        t = top.loc[c.visit]
        beside = (t.in_footprint_km2.values > c.in_footprint_km2.values) & (np.abs(t.wse.values - c.wse.values) > 5)
        if beside.sum() >= 3:
            pond |= m
    return u[~pond]


def without_jumps(q):
    q = q.sort_values('t').reset_index(drop=True)
    while len(q) > 2:
        a, b = q.wse.diff().values, -q.wse.diff().shift(-1).values
        s = np.nan_to_num(np.where(np.sign(a) == np.sign(b), np.minimum(np.abs(a), np.abs(b)), 0))
        if s.max() <= JUMP:
            break
        c = np.where((s > JUMP) & (s >= s.max() - 1.0))[0]
        q = q.drop(q.index[int(c[np.argmin(q.cover.values[c])])]).reset_index(drop=True)
    return q


def lake_levels(folder, key, lake):
    p = pd.read_csv(f'{folder}/{key}/swot_bodies.csv', dtype={c: str for c in ('obs_id', 'lake_id', 'lake_name', 'time_str')})
    p = p.drop_duplicates(subset=['granule', 'body'])
    p['t'] = pd.to_datetime(p.time_str, errors='coerce', utc=True)
    p = p.dropna(subset=['t'])
    p['date'] = p.t.dt.tz_localize(None).dt.normalize()
    p['track'] = p.granule.str.extract(r'_\d{3}_(\d{3})_[A-Z]{2}_', expand=False)
    p['visit'] = p.date.dt.strftime('%Y%m%d') + '_' + p.track
    local = f"+proj=aeqd +lat_0={lake['lat']} +lon_0={lake['lon']} +datum=WGS84 +units=m"
    p['x'], p['y'] = Transformer.from_crs('EPSG:4326', local, always_xy=True).transform(p.lon.values, p.lat.values)
    shapes = json.load(open(f'{folder}/{key}/lake_area.geojson'))['features']
    usual = next(f['properties']['km2'] for f in shapes if f['properties']['kind'] == 'footprint')
    u = p[p.wse.notna() & (p.quality_f <= 1) & (p.in_footprint_km2 / p.poly_km2 >= MIN_OVER)]
    u = without_ponds(u)
    u = u[(u.wse_u <= MAX_U) & (u.wse_std <= MAX_SCATTER)]
    rows = []
    for _, g in u.groupby('visit'):
        left, best = g.sort_values('in_footprint_km2', ascending=False), None
        while len(left):
            r = left.iloc[0]
            same = (left.wse - r.wse).abs() <= SAME
            c = left[same]
            cover = c.in_footprint_km2.sum() / usual
            if best is None or cover > best['cover']:
                best = dict(t=r.t, date=r.date, track=r.track, wse=np.average(c.wse, weights=c.in_footprint_km2),
                            wse_u=r.wse_u, wse_std=r.wse_std, cover=cover, area=c.poly_km2.sum())
            left = left[~same]
        if best['cover'] >= MIN_COVER:
            rows.append(best)
    return without_jumps(pd.DataFrame(rows))


def last_before_fall(q, fall=20.0):
    """Last level before each fall of more than 20 m that runs over passes up to 200 days apart."""
    out, i = [], 0
    while i < len(q) - 1:
        j = i
        while (j < len(q) - 1 and q.wse[j + 1] < q.wse[j] - 0.5 and (q.t[j + 1] - q.t[i]).days <= 200
               and (j == i or q.wse[j] - q.wse[j + 1] > 2)):
            j += 1
        if j > i and q.wse[i] - q.wse[j] >= fall:
            out.append((q.date[i], q.wse[i], q.date[j], q.wse[j]))
        i = max(j, i + 1)
    return out


def main(folder, out):
    lakes = json.load(open(f'{folder}/lakes.json'))['lakes']
    levels = {k: lake_levels(folder, k, lakes[k]) for k in LAKES}
    table = pd.concat([q.assign(lake=lakes[k]['label'], lat=lakes[k]['lat'], lon=lakes[k]['lon']) for k, q in levels.items()])
    table['date'] = table.date.dt.strftime('%Y-%m-%d')
    table = table[['lake', 'lat', 'lon', 'date', 'track', 'wse', 'wse_u', 'wse_std', 'cover', 'area']].round(3)
    table.columns = ['lake', 'lat', 'lon', 'date', 'track', 'level_m', 'level_uncertainty_m', 'height_scatter_m',
                     'share_of_usual_area', 'body_area_km2']
    os.makedirs(out, exist_ok=True)
    table.to_csv(f'{out}/IceWatch_swot_lake_levels.csv', index=False)

    plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 8, 'axes.titlesize': 9, 'axes.titlelocation': 'left',
                         'axes.labelsize': 9, 'xtick.labelsize': 7, 'ytick.labelsize': 7, 'legend.fontsize': 8,
                         'axes.spines.top': False, 'axes.spines.right': False, 'legend.frameon': False})
    blue, orange, ink, shade = '#1F5A8A', '#D55E00', '#4D4D4D', '#EDEDED'
    x0, x1, end, day = pd.Timestamp('2023-07-01'), pd.Timestamp('2027-01-20'), pd.Timestamp(DATABASE_END), pd.Timedelta(days=1)
    fig, axs = plt.subplots(2, 2, figsize=(6.6, 4.5), layout='constrained')
    for ax, letter, k in zip(axs.flat, 'abcd', LAKES):
        q = levels[k]
        ax.axvspan(end, x1, color=shade, lw=0, zorder=0)
        for a, b in OUTBURSTS[k]:
            ax.axvspan(pd.Timestamp(a), pd.Timestamp(b) + day, color=orange, alpha=0.45, lw=0, zorder=1)
        for a, b in IMAGES_ONLY.get(k, []):
            a, b = pd.Timestamp(a), pd.Timestamp(b)
            ax.axvline(a + (b - a) / 2, color=ink, lw=1.2, ls=(0, (3, 1.6)), zorder=2)
        for _, s in q.groupby((q.date.diff().dt.days > 120).cumsum()):
            ax.plot(s.date, s.wse, color=blue, lw=0.9, alpha=0.75, zorder=3)
        ax.plot(q.date, q.wse, 'o', color=blue, ms=2.9, mec='white', mew=0.3, zorder=4)
        for d, z, _, _ in last_before_fall(q):
            print(f"{lakes[k]['label']}: last seen at {z:.1f} m on {d:%Y-%m-%d}")
            ax.annotate(f'{z:.0f}', (d, z), xytext=(-3, 1), textcoords='offset points', ha='right', va='bottom')
        lo, hi = q.wse.min(), q.wse.max()
        ax.set(xlim=(x0, x1), ylim=(lo - 0.1 * (hi - lo), hi + 0.18 * (hi - lo)))
        ax.xaxis.set_major_locator(mdates.YearLocator())
        ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))
        ax.xaxis.set_minor_locator(mdates.MonthLocator((4, 7, 10)))
        ax.grid(axis='y', color='0.88', lw=0.5)
        ax.set_axisbelow(True)
        ax.set_title(LAKES[k])
        ax.text(-0.17, 1.03, letter, transform=ax.transAxes, fontsize=10, fontweight='bold', va='bottom')
    for ax in axs[:, 0]:
        ax.set_ylabel('Lake level (m)')
    dash = (0, (3, 1.6))
    fig.legend([Line2D([], [], color=blue, marker='o', ms=3.4, lw=0.9, mec='white', mew=0.3),
                Patch(facecolor=orange, alpha=0.45, lw=0), Line2D([], [], color=ink, lw=1.2, ls=dash), Patch(facecolor=shade, lw=0)],
               ['SWOT level of the lake', 'Outburst in the global database', 'Drainage in Sentinel-2 images, not in the database',
                'After the database’s last entry'], loc='outside lower center', ncols=2)
    fig.savefig(f'{out}/IceWatch_swot_lake_levels.png', dpi=400, bbox_inches='tight')
    print(len(table), 'levels')


if __name__ == '__main__':
    main(*sys.argv[1:3])
