"""Check a copied AI answer against the saved P5 search result (source IDs and restricted phrases only)."""
from pathlib import Path
import argparse, json, runpy
ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--result',type=Path,required=True,help='run_saved_case.py P5로 저장한 검색 결과 JSON')
p.add_argument('--answer',type=Path,required=True,help='AI 응답을 복사해 저장한 텍스트 파일')
p.add_argument('--out',type=Path,required=True)
a=p.parse_args()
if a.out.exists():raise SystemExit('출력 파일이 이미 있습니다. 다른 이름을 지정합니다.')
check=runpy.run_path(str(ROOT/'workflows'/'p5_output_check.py'))['main']
context=json.loads(a.result.read_text(encoding='utf-8-sig'))['context']
result=check(a.answer.read_text(encoding='utf-8-sig'),context)
result['issues']=json.loads(result['issues'])
a.out.parent.mkdir(parents=True,exist_ok=True)
a.out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'status':result['status'],'issues':result['issues'],'file':str(a.out)},ensure_ascii=False))
