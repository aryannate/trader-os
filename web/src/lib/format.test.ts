import { describe, expect, it } from "vitest";

import { formatIndian } from "./format";

describe("formatIndian", () => {
  it("groups thousands, lakhs and crores the Indian way", () => {
    expect(formatIndian(1222.4)).toBe("1,222.40");
    expect(formatIndian(1234567.891)).toBe("12,34,567.89");
    expect(formatIndian(123456789)).toBe("12,34,56,789.00");
  });

  it("keeps two decimals and the sign", () => {
    expect(formatIndian(0)).toBe("0.00");
    expect(formatIndian(-39.5)).toBe("-39.50");
  });
});
