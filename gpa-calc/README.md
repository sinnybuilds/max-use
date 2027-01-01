# GPA & S/U Planner

For the NUS 5-point scale (A+/A = 5.0, A− = 4.5 … D = 1.0, F = 0).

- **Modules table**: semester, code, units, grade and an S/U tick box. S, U, CS, CU, IP, EXE and W don't count towards GPA; S, CS and EXE still earn units.
- **S/U helper**: say how many S/U options you have left and it tries every combination of your C-or-better modules to find the one that gives the highest GPA. Suggested modules are highlighted.
- **Target planner**: enter a target GPA and how many graded units you have left, and it shows the average you need (and roughly which grade that is).
- **Honours class** using the bands for AY2021/22 cohorts onward (4.50 Highest Distinction, 4.00 Distinction, 3.50 Merit, 3.00 Honours, 2.00 Pass).

Data is saved in your browser (`localStorage`, key `gpa-calc-v1`). Export/import CSV with columns `Sem,Code,Units,Grade,SU` to back it up or move it to another device.

> Rules change. Check the [NUS Registrar grade legend](https://www.nus.edu.sg/registrar/docs/default-source/administrative-policies-procedures/transcript-information-grade-legend.pdf) and [graduation requirements](https://www.nus.edu.sg/registrar/academic-information-policies/undergraduate-students/continuation-and-graduation-requirements) for your own cohort. To change the scale or bands, edit `POINTS` and `honours()` in `gpa.js`.

## Files
- `gpa.js`: all the maths (no DOM), `gpa.test.mjs`: tests (`node gpa.test.mjs`)
- `index.html`: the page

## Deploy
Covered by the repo-level GitHub Pages workflow. Or serve the folder with any static host (Netlify Drop, Cloudflare Pages). Use a local server (`python3 -m http.server`) rather than opening the file directly, because it loads `gpa.js` as a module.
