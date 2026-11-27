# Methodist hymn book website

Flask + SQLite site. Hymns live in `data/hymns.json`; `init_db.py` loads them into `hymns.db`.

## Commands (run from the repo root, with the venv active)
- Set up: `python -m venv venv`, activate it, then `pip install -r requirements.txt -r requirements-dev.txt`
- Load hymns: `python init_db.py`
- Run locally: `python -m flask --app app run --debug` (http://127.0.0.1:5000)
- Test: `python -m pytest`

## Layout
- `app.py` routes: `/`, `/hymn/<number>`, `/health`
- `templates/`, `static/style.css` front end (no JavaScript, no external fonts or CDNs)
- `deploy/` Ubuntu server files: `setup_server.sh` (one-time), `hymnbook.service`, `nginx-hymnbook.conf`
- `.github/workflows/deploy.yml` runs tests on every push and PR, and deploys to the server on push to `main`

## Rules
- Run `python -m pytest` before committing; keep it passing.
- Never commit secrets, SSH keys, or `*.db` files. Deploy secrets live in GitHub repository secrets: `SERVER_HOST`, `SERVER_USER`, `SERVER_SSH_KEY`.
- Only add hymn texts that are public domain or that we have permission to publish. Hymn numbers in `data/hymns.json` are placeholders until the real hymnal numbering is added.
- Add hymns by editing `data/hymns.json` (verses separated by a blank line, i.e. `\n\n`), then run `python init_db.py`.
