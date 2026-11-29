import { describe, expect, it } from "vitest";
import { formatBytes, formatCompactCurrency, formatCurrency } from "./formatters";

describe("formatters", () => {
  it("formats currency and compact currency", () => {
    expect(formatCurrency(1250)).toBe("$1,250");
    expect(formatCompactCurrency(1500000)).toBe("$1.50M");
    expect(formatCompactCurrency(4200)).toBe("$4.2K");
  });

  it("formats file sizes", () => {
    expect(formatBytes(512)).toBe("512 B");
    expect(formatBytes(2048)).toBe("2.0 KB");
  });
});
