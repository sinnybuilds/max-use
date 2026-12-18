// Square-law MOSFET model (NMOS; PMOS uses magnitudes). Units: V, A, ohms.
export function mosfet({ vgs, vds, vth, kn, wl, lambda = 0 }) {
  const k = kn * wl;                 // k = µnCox·W/L
  const vov = vgs - vth;
  if (vov <= 0) return { region: "cutoff", id: 0, vov, gm: 0, ro: Infinity };
  if (vds < vov) {
    const id = k * (vov * vds - vds * vds / 2);
    return { region: "triode", id, vov, gm: k * vds, ro: 1 / (k * (vov - vds)) };
  }
  const id = 0.5 * k * vov * vov * (1 + lambda * vds);
  const ro = lambda > 0 ? 1 / (lambda * 0.5 * k * vov * vov) : Infinity;
  return { region: "saturation", id, vov, gm: 2 * id / vov, ro };
}
export const parallel = (a, b) => (a === Infinity ? b : b === Infinity ? a : (a * b) / (a + b));
export function csGain({ gm, ro, rd, rs = 0 }) {
  // Common-source with degeneration, ignoring ro in the source branch.
  return -gm * parallel(rd, ro) / (1 + gm * rs);
}
export const rcCutoff = (r, c) => 1 / (2 * Math.PI * r * c);
export const bjt = ({ ic, beta, va = Infinity, vt = 0.025 }) => ({ gm: ic / vt, rpi: beta * vt / ic, ro: va / ic });
export function si(v, unit) {
  if (!isFinite(v)) return "∞ " + unit;
  if (v === 0) return "0 " + unit;
  const p = [[1e9,"G"],[1e6,"M"],[1e3,"k"],[1,""],[1e-3,"m"],[1e-6,"µ"],[1e-9,"n"],[1e-12,"p"]];
  const [m, s] = p.find(([m]) => Math.abs(v) >= m) || p[p.length - 1];
  return (v / m).toPrecision(4).replace(/\.?0+$/, "") + " " + s + unit;
}
