"""Computes the three marks of the forward-looking test again from the daily tables in results/, without notebook 50.

Usage: python scripts/recompute_marks.py [folder of the repository]

For every day at every lake the tables hold the model's probability, the calendar's, whether an outburst follows within
14 days (y14), whether the day is scored (scored14) and whether the lake held water (lake_present).

1. Caught: the model alerts (probability of at least 0.5) on a scored day within the 14 days before the outburst. Only
   outbursts dated within 10 days count, and only those with at least one such day.
2. Alerts on other days: the share of the other scored days on which it alerts.
3. AUC on scored days with a lake, for the model and, on the same days, for the calendar.
"""
import json
import os
import sys

import pandas as pd

ALERT, DAYS = 0.5, pd.Timedelta(days=14)
GOAL_CAUGHT, GOAL_ALERTS = 2 / 3, 0.05


def outbursts(path):
    """(lake, first day of the window) of every outburst dated within 10 days, from a table or a list by lake."""
    if path.endswith('.csv'):
        return list(pd.read_csv(path)[['lake', 'lo']].itertuples(index=False, name=None))
    return [(k, e['lo']) for k, v in json.load(open(path))['lakes'].items() for e in v['events'] if e['precise']]


def auc(before, p):
    """Share of pairs in which the day before an outburst ranks above the other day; ties count half."""
    rank, n1 = p.rank(), int(before.sum())
    n0 = len(before) - n1
    return (rank[before].sum() - n1 * (n1 + 1) / 2) / (n1 * n0)


def marks(daily, events, model, calendar):
    t = pd.read_csv(daily, parse_dates=['date'])
    t = t[t.scored14 & t[model].notna()]
    before, alert = t.y14 == 1, t[model] >= ALERT
    tested = caught = 0
    for lake, first in events:
        first = pd.Timestamp(first)
        days = before & (t.lake == lake) & (t.date >= first - DAYS) & (t.date < first)
        tested += bool(days.any())
        caught += bool((alert & days).any())
    wet = t.lake_present & t[calendar].notna()
    return dict(caught=caught, tested=tested, alerts=float(alert[~before].mean()),
                auc=auc(before[wet], t[model][wet]), auc_calendar=auc(before[wet], t[calendar][wet]))


def main(repo='.'):
    r = lambda *p: os.path.join(repo, *p)
    runs = {'Shisper, Khurdopin, Kyagar (development)':
            (r('results/precursor/precursor_daily.csv.gz'), r('results/precursor/precursor_results.json'),
             'p_lake + drivers', 'p_seasonal baseline'),
            'With Merzbacher (development)':
            (r('results/precursor_with_merzbacher/precursor_daily.csv.gz'),
             r('results/precursor_with_merzbacher/precursor_results.json'), 'p_lake + drivers', 'p_seasonal baseline'),
            '17 new lakes (test, model fixed)':
            (r('results/frozen_test/frozen_test_daily.csv.gz'), r('data/frozen_test_outbursts.csv'),
             'p_lake + drivers (frozen)', "p_each lake's own calendar"),
            'Lakes near Shisper (second test, model fixed)':
            (r('results/asia_test_nearby/frozen_test_daily.csv.gz'), r('data/asia_outbursts.json'),
             'p_lake + drivers (frozen)', "p_each lake's own calendar"),
            'Farther lakes in Asia (beside the second test)':
            (r('results/asia_test_farther/frozen_test_daily.csv.gz'), r('data/asia_outbursts.json'),
             'p_lake + drivers (frozen)', "p_each lake's own calendar")}
    for name, (daily, events, model, calendar) in runs.items():
        if not os.path.exists(daily):
            print(f'{name}: not scored yet')
            continue
        m = marks(daily, outbursts(events), model, calendar)
        met = [m['caught'] >= GOAL_CAUGHT * m['tested'], m['alerts'] <= GOAL_ALERTS, m['auc'] > m['auc_calendar']]
        print(f"{name}: {m['caught']} of {m['tested']} caught; alerts on {100 * m['alerts']:.1f} % of other days; "
              f"AUC {m['auc']:.3f} against {m['auc_calendar']:.3f} for the calendar; {sum(met)} of 3 marks met")


if __name__ == '__main__':
    main(*sys.argv[1:2])
