#!/usr/bin/env python3
"""
PVT analysis for HCI Assignment 3 (Task 1.2 and Task 2).

Computes basic trial statistics and the seven PVT metrics from Lecture 6:
  1/RT, 1/RT500, 1/RT variability (P90 - P10), False RT %, Lapses,
  Fastest 10 % (mean 1/RT), Slowest 10 % (mean 1/RT).

Supported input files
  * PsyToolkit PVT-B raw data (pvtb.data.*.txt): whitespace-separated, one line per trial.
      column 2 = status (1 correct, 2 too early: pressed before the counter, 3 too late, 0 = RT 1-100 ms)
      column 6 = RT from counter onset in ms (0 if pressed too early)
    If your file's layout differs, set the columns with --status-col / --rt-col (1-based).
  * CSV exported by the "First Class After Lunch" prototype (header: trial,status,rt_ms,...),
    also when it was pasted into the first column of an .xlsx sheet.

Scoring (assignment handout)
  false start : pressed before the stimulus, or RT < 100 ms
  lapse       : RT >= 500 ms
  valid       : 100 <= RT < 500 ms
  responses   : all trials with RT >= 100 ms (lapses included) -> used for the reciprocal-RT metrics

Usage
  python pvt_analysis.py pvtb.data.2026-xxxx.txt
  python pvt_analysis.py PVT.xlsx --out task2_summary.csv --plot task2_rt.png
"""
import argparse, csv, io, math, os, sys

FALSE_START_MS = 100.0
LAPSE_MS = 500.0


# ----------------------------------------------------------------------------- reading
def read_lines(path):
    if path.lower().endswith(('.xlsx', '.xlsm')):
        import openpyxl  # only needed for Excel input
        ws = openpyxl.load_workbook(path, data_only=True).worksheets[0]
        lines = []
        for row in ws.iter_rows(values_only=True):
            cells = [c for c in row if c is not None]
            if not cells:
                continue
            # one CSV line pasted into a single cell, or one value per cell
            lines.append(str(cells[0]) if len(cells) == 1 else ','.join(str(c) for c in cells))
        return lines
    with open(path, encoding='utf-8-sig', errors='replace') as f:
        return [l.rstrip('\n') for l in f if l.strip()]


def parse_game_csv(lines):
    body = [l for l in lines if not l.lstrip().startswith('#')]
    trials = []
    for r in csv.DictReader(io.StringIO('\n'.join(body))):
        st = (r.get('status') or '').strip()
        rt = r.get('rt_ms', '')
        rt = float(rt) if rt not in ('', None) else None
        if st == 'premature':
            trials.append(('premature', None))
        elif st in ('valid', 'lapse', 'false_start') and rt is not None:
            trials.append((classify(rt), rt))
    return trials


def parse_psytoolkit(lines, status_col=2, rt_col=6):
    trials, status_counts, skipped = [], {}, 0
    for l in lines:
        parts = l.replace(',', ' ').split()
        try:
            nums = [float(p) for p in parts]
        except ValueError:
            skipped += 1
            continue
        if len(nums) < max(status_col, rt_col):
            skipped += 1
            continue
        status = int(nums[status_col - 1])
        rt = nums[rt_col - 1]
        status_counts[status] = status_counts.get(status, 0) + 1
        if status == 2:                       # pressed before the counter started
            trials.append(('premature', None))
        elif status == 0:                     # 1-100 ms: anticipation
            trials.append(('false_start', rt if rt > 0 else None))
        elif status == 3:                     # too late / no response
            trials.append(('lapse', rt if rt > 0 else None))
        else:
            trials.append((classify(rt), rt) if rt > 0 else ('premature', None))
    return trials, status_counts, skipped


def classify(rt):
    if rt < FALSE_START_MS:
        return 'false_start'
    return 'lapse' if rt >= LAPSE_MS else 'valid'


# ----------------------------------------------------------------------------- metrics
def percentile(sorted_vals, p):
    """Linear interpolation, identical to numpy.percentile's default."""
    if not sorted_vals:
        return math.nan
    idx = (len(sorted_vals) - 1) * p
    lo, hi = math.floor(idx), math.ceil(idx)
    return sorted_vals[lo] + (sorted_vals[hi] - sorted_vals[lo]) * (idx - lo)


def mean(v):
    return sum(v) / len(v) if v else math.nan


def compute(trials):
    responses = [rt for st, rt in trials if st in ('valid', 'lapse') and rt is not None]
    valid = [rt for st, rt in trials if st == 'valid']
    false_starts = sum(st in ('premature', 'false_start') for st, _ in trials)
    lapses = sum(st == 'lapse' for st, _ in trials)
    recip = sorted(1000.0 / rt for rt in responses)
    rts = sorted(responses)
    k = max(1, round(len(rts) * 0.10)) if rts else 0
    return {
        'total_trials': len(trials),
        'valid_trials': len(valid),
        'false_starts': false_starts,
        'lapses': lapses,
        'responses': len(responses),
        'mean_1/RT': mean(recip),
        '1/RT500': mean([1000.0 / rt for rt in valid]),
        '1/RT_variability_P90-P10': percentile(recip, 0.9) - percentile(recip, 0.1),
        'false_RT_pct': false_starts / len(responses) * 100 if responses else math.nan,
        'lapse_pct': lapses / len(responses) * 100 if responses else math.nan,
        'fastest10_1/RT': mean([1000.0 / rt for rt in rts[:k]]),
        'slowest10_1/RT': mean([1000.0 / rt for rt in rts[-k:]]) if k else math.nan,
        'k_10pct': k,
        'mean_RT_ms': mean(responses),
        'median_RT_ms': percentile(rts, 0.5),
        'lapses_without_rt': sum(st == 'lapse' and rt is None for st, rt in trials),
    }


# ----------------------------------------------------------------------------- output
def report(m):
    f2 = lambda x: 'n/a' if x != x else f'{x:.2f}'
    f1 = lambda x: 'n/a' if x != x else f'{x:.1f}'
    stats = [
        ('Total trials', m['total_trials']),
        ('Valid trials (100-499 ms)', m['valid_trials']),
        ('Error trials: false starts (premature or RT < 100 ms)', m['false_starts']),
        ('Error trials: lapses (RT >= 500 ms)', m['lapses']),
    ]
    metrics = [
        ('1/RT (s^-1)', f2(m['mean_1/RT'])),
        ('1/RT500 (s^-1)', f2(m['1/RT500'])),
        ('1/RT variability, P90 - P10 (s^-1)', f2(m['1/RT_variability_P90-P10'])),
        ('False RT (%)', f1(m['false_RT_pct'])),
        ('Lapses', f"{m['lapses']} ({f1(m['lapse_pct'])}% of responses)"),
        (f"Fastest 10% ({m['k_10pct']} responses), mean 1/RT (s^-1)", f2(m['fastest10_1/RT'])),
        (f"Slowest 10% ({m['k_10pct']} responses), mean 1/RT (s^-1)", f2(m['slowest10_1/RT'])),
    ]
    w = max(len(a) for a, _ in stats + metrics) + 2
    print('\nBASIC TRIAL STATISTICS')
    for a, b in stats:
        print(f'  {a:<{w}}{b}')
    print('\nSEVEN PVT METRICS (Lecture 6)')
    for a, b in metrics:
        print(f'  {a:<{w}}{b}')
    print(f"\n  (reference) mean RT {f1(m['mean_RT_ms'])} ms, median RT {f1(m['median_RT_ms'])} ms, responses used: {m['responses']}")
    if m['lapses_without_rt']:
        print(f"  note: {m['lapses_without_rt']} lapse(s) had no RT and are counted as lapses but left out of the 1/RT metrics")
    return stats, metrics


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('datafile')
    ap.add_argument('--out', help='summary CSV path (default: <datafile>_summary.csv)')
    ap.add_argument('--plot', help='optional PNG of RT per trial (needs matplotlib)')
    ap.add_argument('--status-col', type=int, default=2, help='PsyToolkit status column, 1-based (default 2)')
    ap.add_argument('--rt-col', type=int, default=6, help='PsyToolkit RT column, 1-based (default 6)')
    a = ap.parse_args()

    lines = read_lines(a.datafile)
    head = lines[0].lower() if lines else ''
    if 'status' in head and 'rt_ms' in head:
        fmt, trials = 'prototype CSV', parse_game_csv(lines)
    else:
        trials, counts, skipped = parse_psytoolkit(lines, a.status_col, a.rt_col)
        fmt = 'PsyToolkit'
        print('PsyToolkit status codes found:', dict(sorted(counts.items())),
              '(1 correct, 2 too early, 3 too late, 0 = RT 1-100 ms)')
        if skipped:
            print(f'skipped {skipped} non-numeric line(s)')
    if not trials:
        sys.exit('No trials found - check the file and the --status-col / --rt-col settings.')
    print(f'File: {a.datafile}  ({fmt}, {len(trials)} trials)')

    m = compute(trials)
    stats, metrics = report(m)

    out = a.out or os.path.splitext(a.datafile)[0] + '_summary.csv'
    with open(out, 'w', newline='', encoding='utf-8-sig') as f:
        wr = csv.writer(f)
        wr.writerow(['section', 'measure', 'value'])
        for k_, v in stats:
            wr.writerow(['trial statistics', k_, v])
        for k_, v in metrics:
            wr.writerow(['PVT metrics', k_, v])
    print(f'\nSummary saved to {out}')

    if a.plot:
        import matplotlib
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(figsize=(9, 3.2), dpi=150)
        for i, (st, rt) in enumerate(trials, 1):
            if st in ('premature', 'false_start'):
                ax.plot(i, 15, marker='x', color='#C23B3B', ms=7, mew=2)
            elif rt is not None:
                ax.plot(i, rt, 'o', color='#C77D12' if st == 'lapse' else '#3B6EA8', ms=4.5)
        ax.axhline(LAPSE_MS, ls='--', lw=1, color='#C77D12')
        ax.text(len(trials), LAPSE_MS + 12, 'lapse 500 ms', ha='right', fontsize=8, color='#555')
        ax.set_xlabel('Trial'); ax.set_ylabel('RT (ms)'); ax.set_ylim(0, max(1000, *(rt or 0 for _, rt in trials)) * 1.05)
        ax.spines[['top', 'right']].set_visible(False)
        fig.tight_layout(); fig.savefig(a.plot)
        print(f'Plot saved to {a.plot}')


if __name__ == '__main__':
    main()
