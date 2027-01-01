# What you've been working on (updated 1 Jan 2027)

Pulled together from your recent Claude Code sessions, your GitHub repos, your Canvas Sync folder and the Friday max-use nights.

## Personal projects (sinnybuilds)
Everything below runs on GitHub Pages or locally, with no Claude account needed to use it or keep developing it.

| Project | What it does | Where | Status |
|---|---|---|---|
| **Collections site** | Gallery of your Lego, K-pop merch, McDonald's toys and other collectibles, one themed page per category, search, wishlist, a swipe sorter for matching merch to shop listings, and a pixel room that shows items on shelves. Fed by a Google Sheet that syncs every 4 hours. | [`sinnybuilds/collections`](https://github.com/sinnybuilds/collections) · [live](https://sinnybuilds.github.io/collections/) | Live since 27 Dec 2026 |
| **Brickfig (Lego builder)** | Turns photos (front/right/back/left, or many in any order) or a 3D scan of a figurine into a brick model: nano, LEGO bricks or plates, with a 3D viewer, step-by-step instructions, parts CSV and LDraw file. Can design with your own brick list first. Python package that also runs in the browser. | [`sinnybuilds/ml-lego`](https://github.com/sinnybuilds/ml-lego) · [live](https://sinnybuilds.github.io/ml-lego/) | Live; multi-photo + own-bricks update in PR 2 |
| **What can I build?** | Enter the bricks and colours you own and get letters and mini flowers you can build right now, with instructions. Shares its brick list (CSV `Part,Color,Quantity`) with Brickfig. | `ml-lego` repo, page `/build/` | PR 3, goes live at `/ml-lego/build/` when merged |
| **Max-night tools** (this repo) | Six small study tools, listed below. | [`sinnybuilds/max-use`](https://github.com/sinnybuilds/max-use) | Pages needs turning on (README step 2) |


## Coursework, semester 1 AY2026/27 (Canvas Sync folder)
- **EE2211** – Introduction to Machine Learning
- **CG2027** – Transistor-level circuits
- **CS2113** – Software Engineering & OOP (Java)
- **UTC2706**, **TPC**, **OSA1006** – other modules this semester

## School coding work (2026)
| Thread of work | Where | Last seen |
|---|---|---|
| **Ducky** chatbot (CS2113 individual project, renamed from Duke). Echo/exit, input validation, delete, exceptions tag, Storage, shadowJar build, OOP refactor into Command/Parser/Storage | `wunicorn21/ip` | Sep–Oct 2026 |
| CS2113 team project | `AY2627S1-CS2113-W14-3/tp` (fork `wunicorn21/tp`) | Nov 2026 |
| SEDU Java coding-standard skill for Claude | Claude Code session | Aug 2026 |
| Code quality refactors | Claude Code sessions | Aug–Sep 2026 |
| `inzygame` (game) | `wunicorn21/inzygame` | Dec 2026 |
| Personal site | `wunicorn21/wunicorn21.github.io` | Oct 2026 |
| Practice repos: circus, contacts, lender, teppanyaki-sausages | GitHub | Aug–Sep 2026 |

## Patterns worth noting
- Most work is Java + Gradle, built in small tagged increments (A-Exceptions, A-MoreOOP...).
- You already have a GitHub Pages site, so static web apps are the easiest thing to deploy.

## Ideas backlog (built ones marked ✅)
1. ✅ **Study Deadline Board** – one-page tracker for module deadlines, saved in the browser.
2. ✅ **EE2211 Regression Playground** – click points, fit polynomial / ridge regression, see the closed-form maths.
3. ✅ **CG2027 Circuit Calculator** – MOSFET operating region, small-signal gm/ro, CS amp gain, RC filter.
4. ✅ **ducky-py** – a Python take on the Ducky task bot, with a CLI and tests.
5. ✅ **Focus Log** – focus timer that logs time per module, weekly chart, streak, CSV export. *(1 Jan 2027)*
6. ✅ **GPA & S/U Planner** – NUS GPA, best modules to S/U, target planner, honours class. *(1 Jan 2027)*
7. Flashcards from Canvas PDFs (needs PDF parsing in the browser, e.g. pdf.js).
8. Link `inzygame` from your personal site with a play-in-browser build.
9. One shared "My bricks" page that Brickfig, What can I build? and the collections site's Lego page all read from.
10. Brick price/part finder: paste a parts CSV, get Rebrickable links for each part to order what's missing.
