import type { ApiResponse } from "./types";

export class ApiClientError extends Error {
  constructor(
    message: string,
    public readonly status: number,
    public readonly code = "request_failed",
    public readonly requestId?: string
  ) {
    super(message);
  }
}

export async function api<T>(
  path: string,
  init: RequestInit = {},
  timeoutMs = 15_000
): Promise<T> {
  const controller = new AbortController();
  const timer = window.setTimeout(() => controller.abort(), timeoutMs);
  try {
    const response = await fetch(path, {
      ...init,
      signal: controller.signal,
      headers: {
        "Content-Type": "application/json",
        ...init.headers
      }
    });
    const rawBody = await response.text();
    let payload: ApiResponse<T> | undefined;
    try {
      payload = JSON.parse(rawBody) as ApiResponse<T>;
    } catch {
      if (!response.ok) {
        throw new ApiClientError(
          rawBody.trim() || response.statusText || "백엔드 요청에 실패했습니다.",
          response.status,
          "invalid_server_response",
          response.headers.get("x-request-id") ?? undefined
        );
      }
      throw new ApiClientError(
        "백엔드가 올바른 JSON 응답을 반환하지 않았습니다.",
        response.status,
        "invalid_server_response"
      );
    }
    if (!response.ok || !payload.success) {
      throw new ApiClientError(
        payload.error?.message ?? response.statusText,
        response.status,
        payload.error?.code,
        payload.request_id
      );
    }
    return payload.data;
  } catch (error) {
    if (error instanceof DOMException && error.name === "AbortError") {
      throw new ApiClientError("요청 시간이 초과되었습니다.", 408, "timeout");
    }
    throw error;
  } finally {
    window.clearTimeout(timer);
  }
}
