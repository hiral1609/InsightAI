import { AxiosError } from "axios";
import { describe, expect, it } from "vitest";
import { getErrorMessage } from "./api";

describe("getErrorMessage", () => {
  it("extracts detail string from AxiosError response", () => {
    const err = new AxiosError("Request failed", "400", undefined, undefined, {
      status: 400,
      statusText: "Bad Request",
      headers: {},
      config: {} as never,
      data: { detail: "Unsupported file format" },
    });
    expect(getErrorMessage(err)).toBe("Unsupported file format");
  });

  it("extracts message from standard Error", () => {
    expect(getErrorMessage(new Error("Network offline"))).toBe("Network offline");
  });
});
