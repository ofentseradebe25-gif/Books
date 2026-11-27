# Methodist Hymn Book

A searchable hymn book website built with Flask and SQLite.

## Run it locally (VS Code)
1. Open this folder in VS Code.
2. In the terminal: `python -m venv venv`, activate it (`venv\Scripts\activate` on Windows, `source venv/bin/activate` on Linux/macOS), then `pip install -r requirements.txt -r requirements-dev.txt`.
3. Pick the venv as the interpreter (Ctrl+Shift+P, "Python: Select Interpreter").
4. Run `python init_db.py`, then `python -m flask --app app run --debug` and open http://127.0.0.1:5000.
   Or use Terminal > Run Task in VS Code (tasks are in `.vscode/tasks.json`).

## Put it on GitHub
```
git init
git add .
git commit -m "Hymn book site"
git branch -M main
git remote add origin https://github.com/<you>/<repo>.git
git push -u origin main
```

## Set up the Ubuntu server (once)
Copy `deploy/setup_server.sh` to the server, then:
```
sudo bash setup_server.sh https://github.com/<you>/<repo>.git
```
For a private repo, give the server a read-only deploy key on GitHub first, and use the SSH clone URL.
The setup script configures `methodisthyms.com` by default and obtains HTTPS certificates automatically.
Set `CERTBOT_EMAIL` before running it to receive certificate renewal notices:
`sudo CERTBOT_EMAIL=you@example.com bash setup_server.sh https://github.com/<you>/<repo>.git`

## Turn on automatic deploys
1. On your computer: `ssh-keygen -t ed25519 -f deploy_key -N ""`
2. Append `deploy_key.pub` to `/home/hymnbook/.ssh/authorized_keys` on the server (create the folder with mode 700 and the file with mode 600, owned by `hymnbook`).
3. In GitHub: Settings > Secrets and variables > Actions, add `SERVER_HOST` (server IP or domain), `SERVER_USER` (`hymnbook`) and `SERVER_SSH_KEY` (contents of `deploy_key`).
4. Delete the local `deploy_key` files. Every push to `main` now runs the tests and deploys.

## Adding hymns
Edit `data/hymns.json`, run `python init_db.py`, or just push: the deploy reloads the data.
The three sample hymns (public domain, first verse only) use placeholder numbers.
