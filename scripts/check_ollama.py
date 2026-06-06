import argparse
import json
import urllib.error
import urllib.request


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url", default="http://localhost:11434")
    parser.add_argument("--model", default="qwen2.5:7b")
    args = parser.parse_args()
    try:
        with urllib.request.urlopen(f"{args.base_url.rstrip('/')}/api/tags", timeout=5) as response:
            payload = json.load(response)
    except (urllib.error.URLError, TimeoutError) as exc:
        print(f"Ollama 연결 실패: {exc}")
        print("Ollama를 실행한 뒤 다시 시도하세요.")
        return 2
    models = [item.get("name") for item in payload.get("models", [])]
    if args.model not in models:
        print(f"모델 없음: {args.model}")
        print(f"설치 명령: ollama pull {args.model}")
        return 3
    print(f"준비 완료: {args.model}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

