"""Verify package integrity and frozen aggregate metrics without fitting models."""
import argparse
import ast
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', nargs=2, action='append', metavar=('DATASET', 'PATH'), default=[])
    args = parser.parse_args()
    receipt = json.loads((ROOT/'SHA256SUMS.json').read_text())
    for name, expected in receipt.items():
        assert digest(ROOT/name) == expected, 'File changed: '+name
    files = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file() and '.venv' not in p.parts and '__pycache__' not in p.parts}
    assert files == set(receipt) | {'SHA256SUMS.json'}, 'Unexpected or missing package files'
    records = json.loads((ROOT/'REPORTING_MANIFEST.json').read_text())
    expected_metrics = {1: ('KNN', 'accuracy', .9402), 2: ('KNN', 'r2', .7779),
                        3: ('AdaBoost', 'accuracy', .6711), 4: ('Random Forest', 'accuracy', .9149),
                        5: ('Linear Regression', 'r2', .8969)}
    for record in records:
        i = record['dataset']
        nb = json.loads((ROOT/'notebooks'/f'dataset{i}.ipynb').read_text(encoding='utf-8'))
        codes = []
        for cell in nb['cells']:
            if cell['cell_type'] == 'code':
                assert cell['outputs'] == [] and cell['execution_count'] is None
                code = ''.join(cell['source'])
                ast.parse(code)
                codes.append(code)
        assert hashlib.sha256('\n'.join(codes).encode()).hexdigest() == record['code_cells_sha256']
        assert record['completion_record']['full_configuration_executed']
        assert record['completion_record']['outer_splits'] == 10
        model, metric, value = expected_metrics[i]
        with (ROOT/'evidence'/f'dataset{i}'/'holdout_metrics.csv').open(newline='') as handle:
            rows = list(csv.DictReader(handle))
        actual = next(float(row[metric]) for row in rows if row['model'] == model)
        assert round(actual, 4) == value, (i, actual, value)
    for i, supplied in args.input:
        record = next(r for r in records if r['dataset'] == int(i))
        assert digest(Path(supplied)) == record['input_sha256'], 'Input hash mismatch: '+i
    print(f'PASS: {len(receipt)} files; five unchanged notebook code bodies; five headline metrics; ten outer splits per task.')
    print(f'Checked {len(args.input)} supplied input hashes. No analyses were rerun.')

if __name__ == '__main__':
    main()
