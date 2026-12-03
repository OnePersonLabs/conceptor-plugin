/** First-order low-pass filter with the given cutoff. */
export function lowPass(cutoffHz: number) {
  let y = 0;
  return (x: number, dt: number) => {
    const rc = 1 / (2 * Math.PI * cutoffHz);
    const a = dt / (rc + dt);
    y += a * (x - y);
    return y;
  };
}
