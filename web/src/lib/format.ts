const indian2dp = new Intl.NumberFormat("en-IN", {
  minimumFractionDigits: 2,
  maximumFractionDigits: 2,
});

/** Format a number with Indian digit grouping and two decimals: 1234567.8 -> "12,34,567.80". */
export function formatIndian(value: number): string {
  return indian2dp.format(value);
}
