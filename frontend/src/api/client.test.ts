import { afterEach, describe, expect, it, vi } from "vitest";

import { ApiClientError, api } from "./client";

afterEach(() => {
  vi.restoreAllMocks();
});

describe("api client", () => {
  it("unwraps successful responses", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn().mockResolvedValue(
        new Response(
          JSON.stringify({
            success: true,
            data: { ready: true },
            error: null,
            request_id: "request-1"
          }),
          { status: 200, headers: { "Content-Type": "application/json" } }
        )
      )
    );

    await expect(api<{ ready: boolean }>("/api/test")).resolves.toEqual({ ready: true });
  });

  it("converts API errors without retrying", async () => {
    const fetchMock = vi.fn().mockResolvedValue(
      new Response(
        JSON.stringify({
          success: false,
          data: null,
          error: { code: "not_found", message: "missing" },
          request_id: "request-2"
        }),
        { status: 404, headers: { "Content-Type": "application/json" } }
      )
    );
    vi.stubGlobal("fetch", fetchMock);

    await expect(api("/api/missing")).rejects.toBeInstanceOf(ApiClientError);
    expect(fetchMock).toHaveBeenCalledTimes(1);
  });
});

