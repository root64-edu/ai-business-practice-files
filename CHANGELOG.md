# 변경 기록

교재에 적힌 판 번호와 같은 릴리스를 내려받아 사용합니다. 자료를 고치면 새 판으로 올리고 이 파일에 바뀐 내용을 적습니다.

## v1.3

프로젝트 8을 주요 관광지의 기본 정보 대조와 VWorld 지도 마커 표시로 바꿨습니다.

- 카카오 Local·길찾기 저장 응답과 파생 좌표·일정·경로 비교 실습을 제외했습니다.
- 한국관광공사 TourAPI 원문의 독립 좌표로 관광지 4곳을 표시합니다. VWorld 배경지도는 실행 중 API로 불러오며 지도 타일과 인증키는 배부하지 않습니다.
- Python 도구를 inspect_place·compare_places로 바꾸고, 지침·입력·검증 결과·완성 예시·지도 서버·API 조회 도구를 맞췄습니다.
- 실제 지도에서 마커 4개와 장소별 이동 버튼·전체 보기, AI 행동 요청 2건의 Python 실행, 정상·오류 기준 시험 10건을 확인했습니다.
- 기초 68파일, 심화 133파일. 기초 manifest를 원본과 재대조했습니다.

## v1.2

교재의 AI 실습 도구를 바꾼 판입니다. 프로젝트 3의 챗봇은 ChatGPT 프로젝트(지침과 소스 파일)로 만들고, 9장과 프로젝트 5~8은 계산·검색·도구 실행을 Python으로 하고 설명은 ChatGPT 프로젝트에서 받는 방식으로 바뀌었습니다.

### 기초 실습 자료 (P1-P4)
- `data/p3_instructions_v1.txt`, `data/p3_instructions_v2.txt`: 4행을 "프로젝트에 올린 FAQ 파일(p3_faq_20.md)을 참고해 답합니다."로 바꿨습니다.
- `data/p3_canvas_request.txt`, `completed/p3_챗봇_직접참조_지침.txt`: 더 쓰지 않아 뺐습니다.
- `completed/p3_evaluation_results.csv`, `completed/p3_평가_보고서.md`: ChatGPT 프로젝트에서 문항마다 새 채팅으로 60건을 다시 실행하고 채점한 결과로 바꿨습니다(v1 28/30, v2 29/30).
- `실습자료_읽어주세요.txt`, `manifest.json`: 위 변경에 맞췄습니다.

### 심화 실습 자료 (P5-P8)
- `advanced/workflows/*.yml`, `*.ifpkg`: 더 쓰지 않아 뺐습니다.
- `advanced/workflows/`: ChatGPT 프로젝트 지침 파일을 정리하고(`P5_검토지침.txt`, `P6_검토지침.txt`, `P7_검토지침.txt`, `P8_도구선택지침.txt`), `P5_검토지침_v1.txt`, `입문_계산설명_지침.txt`, `입문_예산설명_지침.txt`, `p5_retrieval_v1.py`를 넣었습니다.
- `advanced/tools/run_intro.py`(9장 입문 계산·예산 검토 실행), `advanced/tools/check_p5_answer.py`(프로젝트 5 응답 점검)를 새로 넣었고, `run_saved_case.py`에 `--retrieval v1` 선택을 더했습니다.
- `advanced/README.txt`, `advanced/completed/`의 완성 예시 4개: 새 실습 순서와 실행 결과에 맞게 고쳤습니다.

## v1.1

교재 검수 의견을 반영해 자료를 고쳤습니다.

### 기초 실습 자료 (P1-P4)
- `data/p3_faq_20.md`: FAQ-09(환불 기간)과 FAQ-10(반품 신청 기한)을 전자상거래법 기준으로 고쳤습니다. 환불은 반품 상품이 도착한 날부터 3영업일 이내이고, 상품 하자나 표시·광고와 다른 상품은 받은 날부터 3개월, 그 사실을 알았거나 알 수 있었던 날부터 30일 이내에 반품할 수 있습니다. 글자 수가 1,961자에서 2,092자로 바뀌었습니다.
- `data/p3_eval_30.csv`: Q06·Q14·Q27의 기대 행동을 새 FAQ에 맞췄습니다.
- `completed/p3_evaluation_results.csv`, `completed/p3_평가_보고서.md`: 새 FAQ로 60건을 다시 실행하고 채점한 결과로 바꿨습니다(v1 23/30, v2 25/30).
- `completed/p3_챗봇_직접참조_지침.txt`, `completed/p3_Dify_직접참조_지침.txt`, `completed/workbook_payload.json`: 새 FAQ 문장으로 바꿨습니다.
- `completed/p4_검수완료_상품페이지.md`, `completed/p4_verified_english.md`: 교환·반품·환불 안내를 새 FAQ에 맞추고, 유통기한을 소비기한(use-by date)으로 바꿨습니다.
- `data/p4_page_checklist.csv`, `completed/p4_checklist_results.csv`, `completed/p4_개선검증_보고서.md`: 유통기한을 소비기한으로 바꿨습니다.
- `completed/P1-P4_Google시트_실행결과.xlsx`, `completed/P1-P4_실습예제_수식포함.xlsx`: 대시보드 차트를 교재와 같은 4개(상품별 매출총이익, 월별 하루 평균, 시간대별 판매 비중, 설문 '가장 아쉬운 점')로 바꾸고, 위 FAQ·소비기한 변경을 반영했습니다.
- `data/p2_docs_01.txt`~`p2_docs_10.txt`, `data/p2_docs_answer.csv`: 4장 미니 프로젝트 B용 가상 문서와 정답을 새로 넣었습니다.
- `completed/p3_평가_보고서.md`, `실습자료_읽어주세요.txt`: 장 번호를 고쳤습니다(v1.0에서 반영).
- `manifest.json`: 위 변경에 맞춰 파일 목록과 SHA-256을 다시 만들었습니다.

### 심화 실습 자료 (P5-P8)
- `advanced/workflows/P6_검토지침.txt`, `P6_해외거래_회계검토.yml`, `P6_해외거래_회계검토.ifpkg`: '미수금·미지급금'을 '매출채권·매입채무'로 고쳤습니다.
- `advanced/tools/compare_purchase_quotes.py`: 결과의 가정 문구에 있는 회수비율을 `collection_ratio` 값에 맞춰 적습니다(기본 입력의 결과는 같습니다).
- `advanced/completed/`: 프로젝트 5~8의 완성 예시 4개를 새로 넣었습니다(`P5_담당자검토메모_완성예시.md`, `P6_검토보고서_완성예시.md`, `P7_경영검토보고서_완성예시.md`, `P8_일정제안기록_완성예시.md`).

### 저장소
- `LICENSE`(실습 자료 CC BY 4.0, 코드 MIT)와 `자료출처.md`(외부 기관 자료의 출처와 이용 조건)를 새로 넣었습니다.

## v1.0

첫 공개 판입니다.
