# Transistor Circuit Calculator

Quick checks for tutorial answers:
- **MOSFET** (square law with λ): operating region, V_ov, I_D, g_m, r_o and common-source gain −g_m(R_D‖r_o)/(1+g_m R_S).
- **BJT**: g_m = I_C/V_T, r_π = β/g_m, r_o = V_A/I_C and CE gain.
- **RC filter**: f_c, τ, and low-pass / high-pass magnitude and phase at a test frequency.

Inputs take scientific notation (`200e-6`, `5e3`). Logic is in `calc.js`; tests in `calc.test.mjs` (`node calc.test.mjs`).

Always double-check against your lecture conventions (e.g. whether k'n includes the ½).

## Deploy
Static files only. Use the repo-level GitHub Pages workflow, or Netlify Drop / Cloudflare Pages with this folder. Serve it over HTTP (not `file://`) because it uses an ES module.
