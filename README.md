# Max-night projects

Small, working projects built during Friday max-use nights. See [OVERVIEW.md](OVERVIEW.md) for what they're based on and the ideas backlog.

| Project | What it is | Deploy |
|---|---|---|
| [study-board](study-board/) | Module deadline tracker with .ics export | Static (GitHub Pages) |
| [ml-playground](ml-playground/) | Interactive polynomial / ridge regression (EE2211) | Static |
| [circuit-calc](circuit-calc/) | MOSFET/BJT small-signal and RC calculator (CG2027) | Static |
| [ducky-py](ducky-py/) | Python version of the Ducky task bot, CLI + web | Python / Docker |

## Deploy everything static in one go (GitHub Pages)
1. Push this folder to a new GitHub repo (`main` branch).
2. In the repo go to **Settings → Pages → Build and deployment → Source** and pick **GitHub Actions**.
3. The workflow in `.github/workflows/pages.yml` runs the tests and publishes the three web apps plus a landing page at `https://<your-username>.github.io/<repo>/`.

Free GitHub accounts need the repo to be **public** for Pages. If you want it private, use Netlify or Cloudflare Pages instead (see each project's README).

## Run locally
```bash
python3 -m http.server 8080   # then open http://localhost:8080
```
(`circuit-calc` uses an ES module, so open it through a server rather than double-clicking the file.)
