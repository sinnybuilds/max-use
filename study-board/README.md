# Study Deadline Board

A single-page tracker for module deadlines. Add a module, what's due and when; it sorts by due date and colours anything within 3 days or overdue. Data stays in your browser (`localStorage`). You can export JSON (backup / move devices) or an `.ics` file to import into Google Calendar or Apple Calendar.

## Deploy
It's one HTML file with no build step, so any static host works:
- **GitHub Pages**: covered by the repo-level workflow.
- **Netlify Drop**: drag the `study-board` folder onto https://app.netlify.com/drop.
- **Cloudflare Pages**: new project → upload assets → this folder.
- **Phone**: open the deployed URL and "Add to Home Screen".

## Ideas to extend
- Auto-import deadlines from the Canvas calendar feed (Canvas → Calendar → Calendar Feed gives an .ics URL).
- Weekly "what's due" email via a GitHub Actions cron.
