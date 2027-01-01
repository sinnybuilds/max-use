import assert from "node:assert/strict";
import { weekStart, weekly, streak, fmtMin, toCSV } from "./log.js";
const at = (y, m, d, h = 10) => new Date(y, m - 1, d, h).getTime();
// 2027-01-06 is a Wednesday; its week starts Mon 2027-01-04.
assert.equal(weekStart(at(2027, 1, 6)).getDate(), 4);
assert.equal(weekStart(at(2027, 1, 10)).getDate(), 4); // Sunday belongs to the same week
const s = [
  { module: "EE2211", start: at(2027, 1, 4), minutes: 25 },
  { module: "EE2211", start: at(2027, 1, 6), minutes: 50 },
  { module: "CG2027", start: at(2027, 1, 6, 15), minutes: 25 },
  { module: "CG2027", start: at(2027, 1, 3), minutes: 99 }, // previous week
];
const w = weekly(s, at(2027, 1, 7));
assert.equal(w.total, 100); assert.deepEqual(w.byModule, { EE2211: 75, CG2027: 25 });
assert.deepEqual(w.byDay, [25, 0, 75, 0, 0, 0, 0]);
assert.equal(streak(s, at(2027, 1, 6, 20)), 1);
assert.equal(streak(s, at(2027, 1, 4, 20)), 2); // Sun 3rd + Mon 4th
assert.equal(streak(s, at(2027, 1, 5, 8)), 2);  // nothing yet today: count up to yesterday
assert.equal(streak(s, at(2027, 1, 9)), 0);
assert.equal(fmtMin(95), "1h 35m"); assert.equal(fmtMin(25), "25m");
assert.match(toCSV([{ module: 'A "x"', start: at(2027, 1, 4, 9), minutes: 25 }]), /"2027-01-04","09:00","A ""x""","25",""/);
console.log("focus-log: all tests passed");
