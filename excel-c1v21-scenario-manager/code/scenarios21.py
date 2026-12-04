# Lesson 21 Part 2: the three named scenarios of the Nabil case, from the measured Part 1 lab run.
# The payments come from run/lab21.json (LibreOffice 26.8.3.1 [L], cross-checked with Python [R]).
# The totals are payment x months, and the page-example profits are the page's own numbers [W] with the
# subtraction checked here [R]. Excel is NOT run.
import json, os

here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
lab = json.load(open(os.path.join(here, 'run', 'lab21.json')))
lo = lab['lo']

scen = {
    'best':  {'rate': 0.05, 'months': 300, 'payment_lo': lo['lab_grid_r0_t2']},
    'base':  {'rate': 0.05, 'months': 240, 'payment_lo': lo['lab_grid_r0_t1']},
    'worst': {'rate': 0.07, 'months': 180, 'payment_lo': lo['lab_grid_r2_t0']},
}

def pmt(rate, n, pv=250000):
    r = rate / 12
    return -pv * r / (1 - (1 + r) ** -n)

for k, v in scen.items():
    v['payment_py'] = pmt(v['rate'], v['months'])
    v['payment_diff'] = abs(v['payment_lo'] - v['payment_py'])
    v['total_lo'] = -v['payment_lo'] * v['months']
    v['total_py'] = -v['payment_py'] * v['months']

monthly_gap = scen['best']['payment_lo'] - scen['worst']['payment_lo']
total_gap = scen['best']['total_lo'] - scen['worst']['total_lo']
page = {'worst_profit': 50000 - 13200, 'best_profit': 150000 - 26000}

out = {
    'scenarios': {k: {kk: vv for kk, vv in v.items()} for k, v in scen.items()},
    'monthly_gap_best_minus_worst': monthly_gap,
    'total_gap_best_minus_worst': total_gap,
    'page_example_profits': page,
    'rounded': {
        'payments': {k: round(v['payment_lo'], 2) for k, v in scen.items()},
        'totals': {k: round(v['total_lo'], 2) for k, v in scen.items()},
        'monthly_gap': round(monthly_gap, 2),
        'total_gap': round(total_gap, 2),
    },
    'max_payment_diff_lo_py': max(v['payment_diff'] for v in scen.values()),
}
json.dump(out, open(os.path.join(here, 'run', 'scenarios21.json'), 'w'), indent=1)
print(json.dumps(out['rounded'], indent=1))
print('max |LO-Python| on the three payments:', out['max_payment_diff_lo_py'])
