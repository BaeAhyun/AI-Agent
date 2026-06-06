# 묘연(猫緣) Software Requirements Specification

문서 버전: 0.1 (구현 기준 복원본)  
작성일: 2026-06-06

> 주의: 저장소에 승인된 최종 SRS 원문은 포함되어 있지 않았고
> `myoyeon-srs.md.prompt.md`와 100개의 파일별 구현 프롬프트만 제공되었다.
> 이 문서는 해당 프롬프트에서 확인 가능한 계약을 정리한 복원본이다.
> 원본의 113개 요구사항 ID를 임의로 재번호화하지 않는다.

## 1. 제품 목표

묘연은 6마리 고양이가 2일 동안 계획에 따라 이동하고, 같은 장소에서 만나 대화하며,
대화에서 얻은 Fact를 각자의 Memory와 방향성 Relation에 반영하는 Local-first 시뮬레이션이다.

## 2. 실행 환경

- React/Vite UI와 FastAPI API를 localhost에서 실행한다.
- 영속 데이터는 로컬 SQLite에 저장한다.
- AI 추론은 기본 `http://localhost:11434`의 Ollama만 사용한다.
- 기본 서버 바인딩은 `127.0.0.1`이며 모델을 자동 다운로드하지 않는다.
- UI와 대사 언어는 한국어/영어를 지원한다.

## 3. 기능 계약

### 환경 진단 (`FR-001~004`, `AI-001~005`)

- Backend, DB, Ollama, 선택 모델 상태를 구분한다.
- Ollama 연결 실패와 모델 미설치를 별도 상태로 표시한다.
- 모델, 언어, 시뮬레이션 제한 설정을 조회·변경한다.

### Agent와 장소 (`FR-010~014`, `DATA-010~012`)

- Agent 프로필은 ID, 이름, 나이, 역할, 성격, 말투를 가진다.
- 기본 Agent 6마리와 장소 7개를 제공한다.
- 초기 Memory는 `knower`와 `owner`가 다르며 비대칭 지식을 표현한다.
- 실행 중 Agent 프로필 변경을 금지한다.

### Planning과 실행 (`FR-020~035`)

- 하루는 06:00부터 23:30까지 30분 Tick으로 진행하고 최대 2일이다.
- Agent별 계획은 등록 장소와 겹치지 않는 시간 구간을 사용한다.
- 같은 장소의 2~3명을 결정적 seed로 묶고 쿨다운과 일일 상한을 적용한다.
- 실행은 생성, 계획, 준비, 실행, 일시정지, 완료, 실패 상태를 가진다.
- 재시작 시 마지막 완료 Round 이후 상태에서 복구할 수 있어야 한다.

### Conversation, Fact, Memory (`FR-040~056`, `AI-010~015`)

- 대화는 Agent별 말투, 장소, 첫 만남, 선택 Topic과 turn 제한을 반영한다.
- Agent에게 제공되지 않은 비공개 Memory가 대화에 누출되어서는 안 된다.
- 원문과 파싱 상태를 저장하고 구조화 출력은 Pydantic schema로 검증한다.
- Fact는 주체, 출처, confidence를 가지며 추측을 사실로 저장하지 않는다.
- Round 참가자는 자기 자신이 아닌 owner에 대한 Fact를 Memory로 얻는다.

### Relation과 개입 (`FR-060~074`)

- Relation은 `observer → target` 방향성이며 친밀도/경계도는 0~100이다.
- 반대 방향 Relation은 독립적이고 self relation을 금지한다.
- 변화에는 reflection과 evidence Round ID가 포함된다.
- 먹이, 편지, 마을 사건, Topic 개입을 저장하고 실행에 반영한다.

### UI와 리포트 (`FR-080~094`)

- Setup, Village, Agent Detail, Relations, Report 화면을 제공한다.
- Round 원문과 Fact, 방향성 Relation, Day 1/2 변화를 조회한다.
- 리포트는 선택 Agent가 아는 Fact를 먼저, 그 Agent의 Relation을 다음에 표시한다.
- Markdown과 JSON 미리보기 및 안전한 파일명 다운로드를 제공한다.

## 4. 비기능·보안 계약

- 공통 API 응답은 `success`, `data`, `error`, `request_id`를 가진다.
- 장기 작업은 `job_id`를 반환하고 AI 요청을 무분별하게 자동 재시도하지 않는다.
- 구조화 출력 실패는 검증 오류를 포함해 최대 1회 repair한 뒤 명시적으로 실패한다.
- INFO 로그에 프롬프트, 대화 원문, 비밀 입력을 기록하지 않는다.
- `.env`, SQLite DB, 로그, 모델, 생성 리포트는 Git에서 제외한다.
- UI는 키보드 포커스와 반응형 레이아웃을 제공한다.

## 5. 변경 이력

| 버전 | 날짜 | 내용 |
|---|---|---|
| 0.1 | 2026-06-06 | 파일별 구현 프롬프트에서 확인 가능한 계약을 복원 |

