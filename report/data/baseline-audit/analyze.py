"""Audit committed baseline CSVs without changing report sources or raw data."""
import csv
import json
import math
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FINISHED = {'solved', 'unverified'}


def sgm(values):
    return math.expm1(statistics.mean(math.log1p(value) for value in values))


def quantile(values, q):
    values = sorted(values)
    pos = (len(values) - 1) * q
    lower = int(pos)
    upper = min(lower + 1, len(values) - 1)
    return values[lower] + (values[upper] - values[lower]) * (pos - lower)


def beyond_tolerance(base, cand):
    if not base or not cand:
        return base != cand
    return abs(float(cand) - float(base)) > 1e-6 + 1e-4 * abs(float(base))


output = []
for solver, run in [('scip', '40077599340'), ('discopt', '40441271447')]:
    directory = ROOT / (solver + '-baseline') / run
    rows = list(csv.DictReader((directory / 'instances.csv').open()))
    summary = json.loads((directory / 'summary.json').read_text())
    both = [row for row in rows if row['base_class'] in FINISHED and row['cand_class'] in FINISHED]
    result = {'solver': solver, 'run': run, 'counts': summary['classes'],
              'wrong': summary['wrong'], 'gained': summary['gained'], 'lost': summary['lost'],
              'summary_sgm': summary['sgm'],
              'summary_sgm_ratio': summary['sgm'][1] / summary['sgm'][0]}
    for label, selected in [('all', rows), ('finished', both)]:
        values = [[float(row[arm + '_time']) if row[arm + '_class'] in FINISHED else 60
                   for row in selected] for arm in ('base', 'cand')]
        differences = [abs(float(row['cand_time']) - float(row['base_time'])) for row in selected]
        ratios = [(float(row['cand_time']) + 1) / (float(row['base_time']) + 1) for row in selected]
        result[label] = {
            'n': len(selected), 'csv_sgm': [sgm(value) for value in values],
            'csv_sgm_ratio': sgm(values[1]) / sgm(values[0]),
            'raw_wall_abs_difference_quantiles_s': {str(q): quantile(differences, q)
                                                  for q in (0.5, 0.9, 0.95, 0.99, 1)},
            'shifted_instance_time_ratio_quantiles': {str(q): quantile(ratios, q)
                                                     for q in (0, 0.05, 0.5, 0.95, 1)},
            'large_slowdowns': [row['instance'] for row in selected
                               if float(row['cand_time']) > 2 * float(row['base_time'])
                               and float(row['cand_time']) - float(row['base_time']) > 5],
            'exact_field_difference_counts': {
                key: sum(row['base_' + key] != row['cand_' + key] for row in selected)
                for key in ('class', 'status', 'objective', 'bound', 'nodes')},
            'beyond_check_tolerance_counts': {
                key: sum(beyond_tolerance(row['base_' + key], row['cand_' + key]) for row in selected)
                for key in ('objective', 'bound')},
        }
    result['errors'] = [row['instance'] for row in rows if 'error' in (row['base_class'], row['cand_class'])]
    result['unverified'] = [row['instance'] for row in rows if row['base_class'] == 'unverified']
    output.append(result)
print(json.dumps(output, indent=2))
