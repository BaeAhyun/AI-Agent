# 시스템 개요

```text
React/Vite (127.0.0.1:5173)
          |
          | /api proxy
          v
FastAPI (127.0.0.1:8000) ---- SQLite (local file)
          |
          | single inference queue
          v
Ollama (localhost:11434)
```

시뮬레이션 파이프라인은
`Planning → Encounter → Conversation → Fact Extraction → Memory → Relation Reflection` 순서다.
Ollama 구조화 출력은 schema로 검증하며 1회 repair 후에도 실패하면 Round의 실패 상태와 원문을
남긴다. 현재 MVP는 Ollama가 없어도 결정적 fallback 계획과 대화로 UI/API 흐름을 검증할 수 있다.

신뢰 경계는 사용자 기기다. 애플리케이션은 외부 AI API를 호출하지 않으며 FastAPI와 Vite는
기본적으로 loopback 주소에만 바인딩된다.

