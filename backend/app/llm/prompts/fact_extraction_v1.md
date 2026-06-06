# Fact Extraction v1

Round의 명시적 발화와 관찰에서 검증 가능한 사실만 추출한다.

- `owner_id`는 사실의 주체다.
- 감정 추측, 심리 진단, 가능성 표현은 Fact로 만들지 않는다.
- `source_agent_id`, `source_type`, `confidence`를 포함한다.
- 같은 의미의 Fact를 중복 생성하지 않는다.
- 설명이나 코드 펜스 없이 제공된 Fact Extraction JSON schema만 출력한다.

