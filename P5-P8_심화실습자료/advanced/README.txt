심화 프로젝트 5~8 실습 자료

1. advanced 폴더를 통째로 풀고 이 파일부터 읽습니다. 새 결과는 results 폴더에 저장합니다. 이 폴더는 실행 도구가 처음 결과를 저장할 때 자동으로 만듭니다.
2. 저장 자료 계산은 API 키 없이 가능합니다. Python 실행 환경이 필요합니다.
3. advanced에서 터미널을 열고 아래 명령을 실행합니다.
   python tools/run_saved_case.py P6 --input input/P6_통합입력.json --out results/P6_내결과.json
4. P5는 질문(--question)이 추가로 필요하고, 10장 1판 검색은 끝에 --retrieval v1을 붙입니다.
   P5 응답 점검은 tools/check_p5_answer.py, 9장 입문 계산은 tools/run_intro.py로 실행합니다.
   P8은 도구 요청 파일(--action)이 필요합니다. 두 차례 반복할 때 results/P8_행동1.json으로
   results/P8_관찰1.json을, results/P8_행동2.json으로 results/P8_관찰2.json을 만듭니다.
   자세한 명령과 파일 연결은 교재 부록 E를 따릅니다.
5. 새 API 조회나 VWorld 지도 표시에는 .env.example을 .env로 복사해 해당 키를 넣습니다.
   값이 들어 있는 .env는 제출하지 않습니다. 키를 ChatGPT의 채팅·지침·소스에 넣지 않습니다.
6. 지도는 VWORLD_API_KEY 설정 후 python tools/run_map.py로 실행합니다.
   VWorld 인증키의 서비스 URL을 http://127.0.0.1:8080에 맞추고 같은 주소를 엽니다.
   한국관광공사 관광지 4곳의 대표점을 VWorld 배경지도에 표시합니다.
   지도 타일은 배부하지 않으며, 키가 없으면 input/P8_관광지.json의 이름·주소·좌표를 대조합니다.
   P8 도구는 inspect_place와 compare_places만 제공합니다. 길찾기·이동시간 계산 기능은 없습니다.

폴더: input(기준 입력), completed(기준 결과), exercises(조건 변경과 풀이),
workflows(계산·검색 코드와 ChatGPT 프로젝트 지침), tools(실행 도구), map(관광 지도),
results(내 실행 결과, 실행 도구가 자동으로 만듭니다),
prompts(교재 그림을 만들 때 쓴 요청문 기록. 실습에는 사용하지 않습니다. 파일 이름의 번호는 그림 번호입니다).
출력 파일이 있으면 다른 이름을 사용합니다. 원본 입력을 덮어쓰지 않습니다.

설명 단계 순서:
① Python 도구로 계산·검색·도구 실행을 하고 results에 결과 파일을 만듭니다.
② 결과 파일의 값을 확인합니다.
③ ChatGPT 프로젝트를 만들어 workflows의 지침 파일 내용을 「지침」에 저장합니다.
   새 채팅을 열고 결과 파일의 내용과 요청 한 줄을 보냅니다. 지침은 채팅마다 다시 붙여 넣지 않습니다.
④ 응답의 숫자·근거를 결과 파일과 대조합니다.
지침 파일: 입문_계산설명_지침.txt, 입문_예산설명_지침.txt, P5_검토지침.txt,
P5_검토지침_v1.txt(10장 1판), P6_검토지침.txt, P7_검토지침.txt, P8_도구선택지침.txt.
P5 기본 검색은 문자 검색 코드입니다. P8은 AI가 낸 도구 요청 JSON을 사람이 실행 도구로
실행하고 결과를 다음 메시지로 돌려주는 과정을 두 차례 반복합니다.

자료 성격: 거래·계획·비율 변화 사례는 가상입니다.
환율·공시·관광 응답은 저장된 조회 시점의 공개자료입니다.
법률 자료의 확인일은 각 조문의 verified_date에 있습니다. 근로기준법 제54조는 2026. 12. 10. 시행 본문입니다.
새 질문은 국가법령정보센터의 현행 원문을 다시 확인합니다.
공식 PDF 전문은 묶음에 넣지 않았습니다. 교재의 공식 게시물에서 원문을 확인합니다.
이 예제는 실제 송금·예약·채용 결정·외부 발송을 수행하지 않습니다.

검토: 계산 결과는 풀이와 대조하고 AI 문장은 근거·숫자·보류 조건으로 검토합니다.
새 조회나 AI 실행 결과는 시점과 조건에 따라 달라질 수 있습니다.

P8 기본 실행:
python tools/run_saved_case.py P8 --input input/P8_도구입력.json --action input/P8_장소확인.json --out results/P8_장소확인.json

관광정보 출처: 한국관광공사 국문 관광정보 서비스_GW
https://www.data.go.kr/data/15101578/openapi.do
자료의 이름·주소·좌표는 TourAPI 검색 응답에서 콘텐츠 ID를 대조해 골랐으며 사진은 포함하지 않습니다.
지도 배경: 국토교통부 VWorld https://www.vworld.kr/ (실행 중 API 연동, 원자료 미배부)
