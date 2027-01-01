# Focus Log

A focus timer (Pomodoro-style) that records what you worked on.

- Type the module or task, press **Start**. When a focus block ends it beeps, logs the minutes and rolls into a break. **Skip** or **Reset** mid-block still logs the time you did.
- Focus and break lengths are adjustable (default 25/5).
- **This week**: total minutes, a Monday–Sunday bar chart, minutes per module, and your day streak.
- **Log**: the last 30 sessions, add time you forgot to track, delete mistakes.
- **Export CSV** (`Date,Start,Module,Minutes,Note`) for a spreadsheet, or **Backup/Restore JSON** to move devices.
- The timer survives a page refresh, and the tab title shows the countdown. Allow notifications if you want a pop-up when a block ends.

Data stays in your browser (`localStorage` keys starting with `focus-log.`).

## Files
- `log.js`: week totals, streak and CSV helpers (no DOM), `log.test.mjs`: tests (`node log.test.mjs`)
- `index.html`: the page

## Deploy
Covered by the repo-level GitHub Pages workflow, or any static host. Serve it over HTTP rather than `file://` because it uses an ES module. On a phone, open the deployed page and use "Add to Home Screen".

## Ideas to extend
- Colour each module and show a stacked weekly chart.
- Weekly goal per module with a progress ring.
