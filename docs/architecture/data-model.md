# 데이터 모델

- `Agent`: 고양이 프로필.
- `Place`: 계획이 참조하는 등록 장소.
- `Plan`: Agent, day, 반개구간 `[start, end)`, 장소와 목적.
- `SimulationRun`: 상태, 현재 day/tick, 모델, seed, 마지막 완료 Round.
- `Round`: 장소와 시점, AI 원문, 파싱 상태, 참가자, 순서가 있는 메시지.
- `Memory`: `knower`가 `owner`에 관해 아는 Fact. knower와 owner는 같을 수 없다.
- `Relation`: `observer → target` 방향의 affinity/caution, reflection, evidence.
- `Event`: 먹이·편지·마을 사건·Topic 개입의 payload와 영향 대상.

동일 Fact가 반복되면 출처와 confidence를 보존하되 표시 시 의미 중복을 줄인다.
모순 가능 Fact는 삭제하지 않고 `disputed`로 표시할 수 있다. Agent나 Round 삭제는 사용자 확인
없이 자동 수행하지 않으며, 시뮬레이션 데이터는 로컬 SQLite에 남는다.

