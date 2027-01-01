// Pure helpers for the focus timer and time log (no DOM), so they can be tested in Node.

/** Start of the ISO week (Monday 00:00 local) containing `d`. */
export function weekStart(d) {
  const x = new Date(d); x.setHours(0, 0, 0, 0);
  x.setDate(x.getDate() - ((x.getDay() + 6) % 7));
  return x;
}

/** Sessions: [{ module, start (ms), minutes }]. Returns { total, byModule: {mod: minutes}, byDay: [7 numbers Mon..Sun] } for the week of `ref`. */
export function weekly(sessions, ref = Date.now()) {
  const from = weekStart(ref).getTime(), to = from + 7 * 864e5;
  const byModule = {}, byDay = Array(7).fill(0);
  let total = 0;
  for (const s of sessions) {
    if (s.start < from || s.start >= to) continue;
    total += s.minutes;
    byModule[s.module] = (byModule[s.module] || 0) + s.minutes;
    byDay[(new Date(s.start).getDay() + 6) % 7] += s.minutes;
  }
  return { total, byModule, byDay };
}

/** Consecutive days (ending today or yesterday) with at least `min` minutes logged. */
export function streak(sessions, now = Date.now(), min = 1) {
  const perDay = new Map();
  for (const s of sessions) {
    const k = new Date(s.start).toDateString();
    perDay.set(k, (perDay.get(k) || 0) + s.minutes);
  }
  const day = new Date(now); day.setHours(12, 0, 0, 0);
  if ((perDay.get(day.toDateString()) || 0) < min) day.setDate(day.getDate() - 1);
  let n = 0;
  while ((perDay.get(day.toDateString()) || 0) >= min) { n++; day.setDate(day.getDate() - 1); }
  return n;
}

export const fmtMin = m => (m >= 60 ? `${Math.floor(m / 60)}h ${Math.round(m % 60)}m` : `${Math.round(m)}m`);

export function toCSV(sessions) {
  const q = v => `"${String(v).replace(/"/g, '""')}"`;
  return ["Date,Start,Module,Minutes,Note", ...sessions.map(s => {
    const d = new Date(s.start), p = n => String(n).padStart(2, "0");
    return [`${d.getFullYear()}-${p(d.getMonth() + 1)}-${p(d.getDate())}`, `${p(d.getHours())}:${p(d.getMinutes())}`, s.module, s.minutes, s.note || ""].map(q).join(",");
  })].join("\n");
}
