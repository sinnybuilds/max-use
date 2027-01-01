# Max-night projects

Small, working projects built during Friday max-use nights. See [OVERVIEW.md](OVERVIEW.md) for what they're based on and the ideas backlog.

| Project | What it is | Deploy |
|---|---|---|
| [study-board](study-board/) | Module deadline tracker with .ics export | Static (GitHub Pages) |
| [ml-playground](ml-playground/) | Interactive polynomial / ridge regression (EE2211) | Static |
| [circuit-calc](circuit-calc/) | MOSFET/BJT small-signal and RC calculator (CG2027) | Static |
| [gpa-calc](gpa-calc/) | GPA, S/U helper and target planner (NUS 5-point scale) | Static |
| [focus-log](focus-log/) | Focus timer with a per-module weekly time log and CSV export | Static |
| [ducky-py](ducky-py/) | Python version of the Ducky task bot, CLI + web | Python / Docker |

## Deploy everything static in one go (GitHub Pages)
1. This repo (`sinnybuilds/max-use`) is already public, which free accounts need for Pages.
2. In the repo go to **Settings → Pages → Build and deployment → Source** and pick **GitHub Actions**.
3. The workflow in `.github/workflows/pages.yml` runs the tests and publishes the five web apps plus a landing page at https://sinnybuilds.github.io/max-use/.

Free GitHub accounts need the repo to be **public** for Pages. If you want it private, use Netlify or Cloudflare Pages instead (see each project's README).

## Run locally
```bash
python3 -m http.server 8080   # then open http://localhost:8080
```
(`circuit-calc`, `gpa-calc` and `focus-log` use ES modules, so open them through a server rather than double-clicking the file.)

## Tests
```bash
node circuit-calc/calc.test.mjs
node gpa-calc/gpa.test.mjs
node focus-log/log.test.mjs
cd ducky-py && python3 -m unittest discover -s tests
```
The Pages workflow runs these before every deploy.

## Working on this without Claude
Everything here is plain HTML, CSS and JavaScript (plus one stdlib-only Python app). There is no build step, no account, no API key and no Claude dependency. Edit a file, refresh the browser, push to `main`, and GitHub Pages redeploys. Each project's logic lives in a small `.js` file with a matching test, so you can change the maths and check it with `node`.
