// NUS-style grade points (5-point scale). Check against the Registrar's grade legend.
export const POINTS = { "A+": 5, A: 5, "A-": 4.5, "B+": 4, B: 3.5, "B-": 3, "C+": 2.5, C: 2, "D+": 1.5, D: 1, F: 0 };
// Grades that earn units but never count towards GPA.
export const NON_GPA = ["S", "U", "CS", "CU", "IP", "EXE", "W"];
export const EARNS_UNITS = g => g in POINTS ? g !== "F" : ["S", "CS", "EXE"].includes(g);

/** mods: [{ units, grade, su? }] ; su=true means the module was S/U'd (pass→S, fail→U). */
export function summarise(mods) {
  let gUnits = 0, gPoints = 0, earned = 0;
  for (const m of mods) {
    const units = Number(m.units) || 0;
    let grade = m.grade;
    if (m.su && grade in POINTS) grade = POINTS[grade] >= 2 ? "S" : "U"; // S = C or better
    if (EARNS_UNITS(grade)) earned += units;
    if (grade in POINTS) { gUnits += units; gPoints += units * POINTS[grade]; }
  }
  return { gpa: gUnits ? gPoints / gUnits : NaN, gpaUnits: gUnits, earned };
}

/** Average grade point needed over `futureUnits` to finish at `target`. */
export function needed(current, target, futureUnits) {
  const { gpa, gpaUnits } = current;
  if (!futureUnits) return NaN;
  const base = gpaUnits ? gpa * gpaUnits : 0;
  return (target * (gpaUnits + futureUnits) - base) / futureUnits;
}

/** Which graded modules (up to `count`) to S/U for the highest GPA. Only C or better can become S. */
export function bestSU(mods, count) {
  const idx = mods.map((_, i) => i).filter(i => !mods[i].su && mods[i].grade in POINTS && POINTS[mods[i].grade] >= 2);
  let best = { gpa: summarise(mods).gpa, pick: [] };
  if (idx.length > 18) return best; // keep the search small
  const visit = (start, pick) => {
    if (pick.length) {
      const g = summarise(mods.map((m, i) => (pick.includes(i) ? { ...m, su: true } : m))).gpa;
      if (g > best.gpa + 1e-12) best = { gpa: g, pick: [...pick] };
    }
    if (pick.length === count) return;
    for (let k = start; k < idx.length; k++) visit(k + 1, [...pick, idx[k]]);
  };
  visit(0, []);
  return best;
}

// Honours bands for cohorts from AY2021/22 onwards (check your own faculty rules).
export function honours(gpa) {
  if (!(gpa >= 0)) return "";
  if (gpa >= 4.5) return "Honours (Highest Distinction)";
  if (gpa >= 4.0) return "Honours (Distinction)";
  if (gpa >= 3.5) return "Honours (Merit)";
  if (gpa >= 3.0) return "Honours";
  if (gpa >= 2.0) return "Pass";
  return "Below graduation minimum (2.00)";
}
