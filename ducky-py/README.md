# ducky-py

A Python version of the Ducky task bot from CS2113, with the same commands (`todo`, `deadline /by`, `event /from /to`, `list`, `mark`, `unmark`, `delete`, `find`) plus `due` (upcoming deadlines, soonest first). Standard library only.

## Run
```bash
python3 -m ducky            # command-line chat
python3 -m ducky.web        # web chat at http://localhost:8000
python3 -m unittest discover -s tests
```
Tasks are saved to `data/ducky.json` (set `DUCKY_DATA` to change it). A corrupt save file is moved to `.bak` instead of crashing.

## Deploy the web version
- **Docker** (any VPS, a Raspberry Pi, or a NAS): `docker build -t ducky . && docker run -p 8000:8000 -v ducky-data:/data ducky`
- **Render / Railway / Fly.io**: point a new web service at this folder; it picks up the Dockerfile and the `PORT` variable.

The web version has no login, so anyone with the URL can edit the list. Keep it on your home network, or put it behind a password (e.g. Cloudflare Access) before exposing it publicly.
