<div align="center">

# 묘연 (猫緣)

### Local-first Multi-Agent Cat Village Simulation

6마리 고양이가 2일 동안 마을을 돌아다니며 대화하고,  
서로에 대한 기억과 방향성 관계를 만들어 가는 로컬 AI 시뮬레이션입니다.

![React](https://img.shields.io/badge/React-18-61DAFB?logo=react&logoColor=black)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-009688?logo=fastapi&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-Local-003B57?logo=sqlite&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-Local_AI-black)
![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)

</div>

## 프로젝트 소개

묘연은 외부 AI API나 클라우드 데이터베이스 없이 사용자 기기에서 실행되는
Local-first 멀티 Agent 시뮬레이션입니다.

각 고양이는 고유한 성격, 역할, 말투와 비대칭 Memory를 가집니다. Agent는 시간 계획에 따라
마을의 여러 장소를 이동하고, 같은 장소에서 만난 고양이와 대화합니다. 대화 결과는 새로운
Fact와 `observer → target` 방향성 Relation으로 기록됩니다.

## 주요 기능

- 기본 고양이 6마리와 마을 장소 7개
- 06:00~23:30, 30분 Tick 기반 2일 시뮬레이션
- Agent별 성격·역할·말투·일일 계획
- 같은 장소에 모인 2~3명의 결정적 Encounter 생성
- Ollama 기반 로컬 대화와 구조화 출력 인터페이스
- `knower`와 `owner`가 구분된 비대칭 Memory
- 친밀도·경계도를 가진 방향성 Relation
- 먹이, 편지, 마을 사건, Topic 개입
- Agent 관점 Markdown·JSON 리포트
- 한국어·영어 UI
- Ollama가 없어도 실행 가능한 결정적 fallback 시뮬레이션

## 화면

| 화면 | 기능 |
|---|---|
| Setup | Backend, SQLite, Ollama, 모델 상태와 언어 확인 |
| Village | 시뮬레이션 생성, 30분 진행, 고양이와 최근 대화 관찰 |
| Agent Detail | 프로필, 계획, Memory, 방향성 Relation 조회 |
| Relations | `A → B`와 `B → A`를 구분한 관계 변화 확인 |
| Report | 선택 Agent 관점의 Markdown·JSON 리포트 생성 |

## 아키텍처

```text
React + Vite (127.0.0.1:5173)
              |
              | /api proxy
              v
FastAPI (127.0.0.1:8000+)
       |                 |
       v                 v
SQLite              Ollama
local file      localhost:11434
```

시뮬레이션 파이프라인:

```text
Planning
   ↓
Encounter
   ↓
Conversation
   ↓
Fact Extraction
   ↓
Memory
   ↓
Relation Reflection
```

모든 사용자 데이터는 기본적으로 로컬 SQLite에 저장됩니다. FastAPI와 Vite는 loopback 주소에만
바인딩되며, AI 요청은 로컬 Ollama로만 전송됩니다.

## 요구 사항

- Windows 10/11, macOS 또는 Linux
- Python 3.10 이상
- Node.js 20 이상
- npm
- Ollama (AI 대화 기능 사용 시)
- VS Code 권장

## 빠른 시작: Windows + VS Code

### 1. 저장소 열기

VS Code에서 프로젝트 루트 폴더를 엽니다.

```powershell
cd C:\path\to\myoyeon
code .
```

### 2. Ollama 모델 설치

```powershell
ollama pull qwen2.5:7b
```

Ollama 없이도 fallback 데모는 실행할 수 있지만 AI 추론 요청은 실패합니다.

### 3. Python 환경 준비

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".\backend[dev]"
```

PowerShell 실행 정책 오류가 발생하면 현재 터미널에만 적용합니다.

```powershell
Set-ExecutionPolicy -Scope Process Bypass
```

### 4. 프론트엔드 설치

```powershell
npm install --prefix frontend
```

### 5. 실행

```powershell
.\scripts\dev.ps1
```

실행 후 다음 주소를 엽니다.

```text
http://127.0.0.1:5173
```

`8000` 포트가 이미 사용 중이면 개발 스크립트가 `8001`, `8002` 순서로 빈 백엔드 포트를
자동 선택하고 Vite 프록시도 해당 포트에 연결합니다.

스크립트 터미널에서 Enter를 누르면 개발 서버가 종료됩니다.

## 수동 실행

### 백엔드

```powershell
.\.venv\Scripts\Activate.ps1
python scripts\seed_database.py
cd backend
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

### 프론트엔드

새 VS Code 터미널에서:

```powershell
cd frontend
npm run dev
```

## 사용 순서

1. Setup 화면에서 Backend와 SQLite 상태를 확인합니다.
2. Village 화면에서 **2일 시뮬레이션 생성**을 누릅니다.
3. **30분 진행**을 눌러 Round와 방향성 Relation을 생성합니다.
4. Relations 화면에서 고양이별 친밀도와 경계도를 확인합니다.
5. Report 화면에서 Agent를 선택하고 Markdown 또는 JSON을 내려받습니다.

기존 실행 중인 시뮬레이션이 있으면 생성 버튼은 해당 실행을 이어받습니다.

## 환경 변수

필요하면 `.env.example`을 참고해 프로젝트 루트에 `.env`를 만듭니다.

| 변수 | 기본값 | 설명 |
|---|---|---|
| `OLLAMA_BASE_URL` | `http://localhost:11434` | Ollama REST 주소 |
| `MODEL_NAME` | `qwen2.5:7b` | 사용할 로컬 모델 |
| `LLM_TIMEOUT_SECONDS` | `120` | AI 호출 제한 시간 |
| `SIMULATION_SEED` | `42` | 결정적 시뮬레이션 seed |
| `MAX_ROUNDS_PER_DAY` | `12` | 일일 최대 Round |
| `MAX_MEMORIES_PER_AGENT` | `30` | Agent별 Memory 상한 |
| `HOST` | `127.0.0.1` | Backend 바인딩 주소 |
| `PORT` | `8000` | Backend 기본 포트 |
| `UI_LANGUAGE` | `ko` | UI 언어 |
| `DIALOGUE_LANGUAGE` | `ko` | 대사 언어 |

`DB_URL`을 생략하면 항상 프로젝트 루트의 `data/myoyeon.db`를 사용합니다.

## 테스트와 검사

### Backend

```powershell
cd backend
..\.venv\Scripts\python.exe -m ruff check app tests
..\.venv\Scripts\python.exe -m mypy app
..\.venv\Scripts\python.exe -m pytest
```

### Frontend

```powershell
cd frontend
npm run build
npm test
npm audit
```

현재 기준:

- Backend tests: 10 passed
- Frontend tests: 2 passed
- Ruff: passed
- mypy: passed
- npm audit: 0 vulnerabilities

## API

개발 서버 실행 후:

- Swagger UI: `http://127.0.0.1:<backend-port>/docs`
- OpenAPI JSON: [`docs/api/openapi.json`](docs/api/openapi.json)
- Health: `GET /api/health`
- Agents: `GET /api/agents`
- Simulations: `POST /api/simulations`
- Relations: `GET /api/relations`
- Reports: `GET /api/reports/{agent_id}`

## 데이터와 보안

- 기본 DB: `data/myoyeon.db`
- 외부 AI API를 사용하지 않음
- Backend와 Frontend를 localhost에만 노출
- `.env`, SQLite DB, 로그, 모델, 생성 리포트를 Git에서 제외
- INFO 로그에 대화 원문이나 민감 입력을 기록하지 않음

## 문제 해결

### Ollama 연결 실패

```powershell
ollama serve
ollama pull qwen2.5:7b
.\.venv\Scripts\python.exe scripts\check_ollama.py
```

### 포트가 이미 사용 중인 경우

`dev.ps1`은 백엔드 포트를 자동 변경합니다. 프론트 포트 `5173`이 사용 중이면 기존 Vite 서버를
종료한 뒤 다시 실행합니다.

```powershell
Get-NetTCPConnection -LocalPort 5173 -State Listen
```

### 버튼을 눌러도 반응이 없는 경우

- 브라우저에서 `Ctrl+F5`를 눌러 최신 프론트 코드를 불러옵니다.
- 화면에 표시되는 오류 메시지를 확인합니다.
- `http://127.0.0.1:<backend-port>/docs`가 열리는지 확인합니다.

## 프로젝트 구조

```text
myoyeon/
├─ backend/
│  ├─ app/
│  │  ├─ api/            # FastAPI routes
│  │  ├─ llm/            # Ollama adapter and structured output
│  │  ├─ models/         # SQLAlchemy models
│  │  ├─ schemas/        # Pydantic schemas
│  │  ├─ services/       # Application services
│  │  ├─ simulation/     # Clock, scheduling and encounter rules
│  │  └─ seed/           # Default agents, places and memories
│  └─ tests/
├─ frontend/
│  └─ src/
│     ├─ api/
│     ├─ features/
│     ├─ pages/
│     └─ styles/
├─ docs/
├─ scripts/
└─ data/                 # Local SQLite database, Git ignored
```

## 문서

- [요구사항 명세 복원본](docs/requirements/myoyeon-srs.md)
- [시스템 아키텍처](docs/architecture/system-overview.md)
- [데이터 모델](docs/architecture/data-model.md)
- [인수 테스트 계획](docs/test/acceptance-test-plan.md)
- [OpenAPI 스냅샷](docs/api/openapi.json)

## 개발 상태

현재 버전은 로컬 실행과 핵심 시뮬레이션 흐름을 검증하기 위한 MVP입니다. Ollama 어댑터와
구조화 출력 경계가 구현되어 있으며, 기본 fallback 시뮬레이션으로 Planning, Encounter,
Conversation, Relation 및 Report 전체 UI/API 흐름을 실행할 수 있습니다.

