"""Execute the unchanged reporting notebook code with explicit local paths."""
import argparse
import json
from pathlib import Path

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dataset', type=int, choices=range(1, 6), required=True)
    parser.add_argument('--data', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--smoke', action='store_true', help='Execution check only; not reporting results')
    args = parser.parse_args()
    data = args.data.resolve()
    if not data.is_file():
        parser.error('Input dataset does not exist: ' + str(data))
    output = args.output.resolve()
    package = Path(__file__).resolve().parent
    if output == package / 'evidence' or package / 'evidence' in output.parents:
        parser.error('Use a new output directory; recorded evidence must remain unchanged.')
    namespace = {'__name__': '__main__', 'REVISION_DATA_PATH': str(data),
                 'REVISION_CONFIG_OVERRIDES': {'output_root': str(output),
                    'install_missing_dependencies': False, 'show_plots': False,
                    'profile': 'smoke' if args.smoke else 'full'}}
    nb = json.loads((package/'notebooks'/f'dataset{args.dataset}.ipynb').read_text(encoding='utf-8'))
    for i, cell in enumerate(nb['cells']):
        if cell['cell_type'] == 'code':
            exec(compile(''.join(cell['source']), f'dataset{args.dataset}:cell{i}', 'exec'), namespace)

if __name__ == '__main__':
    main()
