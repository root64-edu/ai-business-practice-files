"""Run the 9th-chapter intro calculations locally, without network or model calls."""
from pathlib import Path
import argparse, json, math, runpy
ROOT = Path(__file__).resolve().parents[1]


def number(text, name):
    try:
        value = float(text)
    except ValueError:
        raise SystemExit(name + ' 값은 숫자로 입력합니다.')
    if not math.isfinite(value):
        raise SystemExit(name + ' 값은 유한한 숫자로 입력합니다.')
    return int(value) if value.is_integer() else value


p = argparse.ArgumentParser(description=__doc__)
sub = p.add_subparsers(dest='kind', required=True)
calc = sub.add_parser('calc')
calc.add_argument('--quantity', required=True)
calc.add_argument('--unit-price', required=True)
calc.add_argument('--rate', required=True)
calc.add_argument('--rate-unit', required=True)
calc.add_argument('--out', type=Path, required=True)
budget = sub.add_parser('budget')
budget.add_argument('--input', type=Path, required=True)
budget.add_argument('--case', default='')
budget.add_argument('--out', type=Path, required=True)
a = p.parse_args()
if a.out.exists():
    raise SystemExit('출력 파일이 이미 있습니다. 다른 이름을 지정합니다.')
if a.kind == 'calc':
    args = {'quantity': number(a.quantity, 'quantity'), 'unit_price': number(a.unit_price, 'unit_price'),
            'rate': number(a.rate, 'rate'), 'rate_unit': number(a.rate_unit, 'rate_unit')}
    main = runpy.run_path(str(ROOT / 'workflows' / 'intro_calculation.py'))['main']
    out = main(**args)
    record = {'tool': 'intro_calculation', 'input': args, 'status': out['status'], 'report': out['report']}
else:
    data = json.loads(a.input.read_text(encoding='utf-8-sig'))
    case = ''
    if 'cases' in data:
        if not a.case:
            raise SystemExit('--case에 I01 같은 사례 ID를 지정합니다.')
        found = [c for c in data['cases'] if c.get('id') == a.case]
        if not found:
            raise SystemExit('사례 ID를 찾을 수 없습니다: ' + a.case)
        args, case = found[0]['input'], a.case
    else:
        args = data
    names = ['quantity', 'unit_price', 'currency', 'rate', 'rate_unit', 'inbound', 'budget']
    missing = [n for n in names if n not in args]
    if missing:
        raise SystemExit('입력 파일에 없는 항목: ' + ', '.join(missing))
    main = runpy.run_path(str(ROOT / 'workflows' / 'intro_budget.py'))['main']
    out = main(**{n: args[n] for n in names})
    record = {'tool': 'intro_budget', 'case': case, 'input': {n: args[n] for n in names},
              'status': out['status'], 'report': json.loads(out['report'])}
a.out.parent.mkdir(parents=True, exist_ok=True)
a.out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'tool': record['tool'], 'status': record['status'], 'file': str(a.out)}, ensure_ascii=False))
