# 인수 테스트 계획

| ID | 참조 | 절차 | 예상 결과 |
|---|---|---|---|
| AT-01 | FR-001~004 | `/api/health` 호출 | Backend/DB/Ollama/model 상태가 구분된다 |
| AT-02 | FR-010~014 | 시드 후 Agent 조회 | 정확히 6마리와 프로필이 표시된다 |
| AT-03 | FR-020~024 | 시뮬레이션 생성 후 plan | 2일 계획이 겹치지 않고 등록 장소만 사용한다 |
| AT-04 | FR-030~035 | 23:30 Tick 진행 | 다음 날 06:00으로 이동하고 2일 후 완료된다 |
| AT-05 | FR-040~056 | Round 조회 | 참가자, 순서 메시지, Fact, 파싱 상태가 보인다 |
| AT-06 | FR-060~065 | A→B와 B→A 조회 | 두 방향 값이 독립적이다 |
| AT-07 | FR-070~074 | 먹이/편지/사건/Topic POST | Event가 적용 상태로 저장된다 |
| AT-08 | FR-080~085 | 모든 UI 경로 탐색 | Setup/Village/Agent/Relations가 렌더된다 |
| AT-09 | FR-090~094 | Agent 리포트 다운로드 | Fact 다음 Relation 순서의 MD/JSON을 받는다 |
| AT-10 | AI-020~024 | Ollama 중지·timeout·재시작 | 명시적 오류가 표시되고 DB 데이터는 유지된다 |

자동 결과는 `pytest` 출력과 `reports/acceptance-summary.json`에 저장한다. 수동 UI 검증의
스크린샷은 `reports/screenshots/`에 저장하며 해당 경로는 Git에 포함하지 않는다.

