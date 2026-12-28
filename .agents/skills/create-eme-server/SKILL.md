---
name: create-eme-server
description: Use when someone wants a new EME server project or repo — "create a new eme-server", "set up a server for client X", "start a server for our new brand", "fork this for a reseller". Covers official (branch in this repo) versus client/reseller (fork in the client's own GitHub org), the eme-server-<clientbrand> naming, cloning, .env, plugins, first start, and pulling in later updates. Not for hosting: use deploy-eme-server to put an existing server online, and create-eme-app for a Flutter app.
---

# Create a new eme-server

Every server starts from this repo, `entermedia-community/eme-server-communities`. The result is a local
folder `eme-server-<clientbrand>` that runs on `http://localhost:8080` and has its own place in git.

## 1. Settle two things with the user

**Who owns it?** This decides where it lives:

| | Official EME server | Client or reseller |
|---|---|---|
| Git | Branch `<clientbrand>` in this repo | Fork in the client's own GitHub org |
| Repo | `entermedia-community/eme-server-communities` | `<org>/eme-server-<clientbrand>` |
| Working branch | `<clientbrand>` | `main` |
| Local folder | `eme-server-<clientbrand>` | `eme-server-<clientbrand>` |

**What is the brand?** Lowercase letters and digits, words joined by hyphens: "Impact Bank" is
`impactbank` or `impact-bank`. Tell the user the full name and let them change it.

Then check that the name is free. Stop and ask if any of these finds something:

```bash
BRAND=<clientbrand>
SOURCE=https://github.com/entermedia-community/eme-server-communities.git
ls -d ../eme-server-$BRAND 2>/dev/null                   # local folder
git ls-remote --heads $SOURCE $BRAND                     # official: branch
gh repo view <org>/eme-server-$BRAND --json url          # client: repo ("Could not resolve" = free)
```

## 2. Create it in git

Creating a branch or repo on GitHub is visible to others. Show the user the exact name and owner and get
a yes before you push or fork. Run these from the folder that should contain the new server.

### Official: a branch

```bash
git clone $SOURCE eme-server-$BRAND
cd eme-server-$BRAND
git checkout -b $BRAND origin/main
git push -u origin $BRAND        # after the user's yes
```

### Client or reseller: a fork

1. **The org.** Check with `gh api orgs/<org>`. If it does not exist, the user has to create it at
   https://github.com/organizations/plan. `gh` cannot. They also need permission to create repos in it.
2. **Privacy.** Ask whether the client's code may be public. A fork of a public repo is always public:
   ```bash
   gh repo view entermedia-community/eme-server-communities --json visibility
   ```
3. **Public is fine:**
   ```bash
   gh repo fork entermedia-community/eme-server-communities --org <org> \
     --fork-name eme-server-$BRAND --default-branch-only --clone=false
   git clone https://github.com/<org>/eme-server-$BRAND.git
   cd eme-server-$BRAND
   git remote add upstream $SOURCE
   ```
   **It must be private:** make a separate private repo with the same history. Updates work the same way,
   but GitHub does not show it as a fork.
   ```bash
   gh repo create <org>/eme-server-$BRAND --private
   git clone --single-branch --branch main $SOURCE eme-server-$BRAND
   cd eme-server-$BRAND
   git remote rename origin upstream
   git remote add origin https://github.com/<org>/eme-server-$BRAND.git
   git push -u origin main
   ```

## 3. Configure the folder

From the new folder:

```bash
[ -f .env ] || cp .env.default .env
bin/plugins.sh pull                      # clones every plugin in plugins/*.json
[ -f webapp/site/_site.xconf ] || cp webapp/system/templates/webapp/site/_site.xconf webapp/site/
```

- **`.env` for local work** keeps `INSTANCE=localhost` from `.env.default`; `bin/start.sh` uses it to run
  through VS Code instead of Docker. `.env` holds secrets and is ignored by git.
- **Official servers: add `BRANCH=<clientbrand>` to `.env`**, on every machine. Without it
  `bin/eme.sh update` switches the folder to `main` and `branchpush` pushes to `main`.
- `plugins.sh` needs `jq`.
- `webapp/site/_site.xconf` holds the site's settings and is missing from a fresh clone.

Client plugins or a client copy of a core plugin: see the `add-server-plugin` skill.

## 4. Start and check

Open the folder in VS Code (`code workspace.code-workspace`), then:

```bash
bin/start.sh
curl -s -o /dev/null -w '%{http_code}\n' http://localhost:8080/site/mediadb/   # 302 = up, 404 = still starting
```

If another EME server already uses port 8080 or the same `remoteControl.port` in
`workspace.code-workspace`, only one can run at a time. Ask before stopping the other.

To log in and call the API, follow `mediadb-auth`.

## 5. Save the setup

Commit only what belongs to this server (`git status` first; never `.env`), and ask before pushing.

## Pulling in later updates

```bash
git status && bin/plugins.sh status                # both must be clean
git fetch origin && git merge origin/main          # official: on branch <clientbrand>
git fetch upstream && git merge upstream/main      # client
bin/plugins.sh update                              # drops unpushed plugin commits, hence the status check
```

Resolve conflicts with the user, keeping the server's own changes. **Do not use `bin/eme.sh updatefork`
here:** it adds a different upstream (`eme-server`) when there is none, and settles every conflict in favor
of the upstream, which silently drops the server's changes.

## Next steps

- An app for this server: `plugins/eme-app-sdk/.agents/skills/create-eme-app/SKILL.md`.
- Put it online: `deploy-eme-server`. Its clone step uses the plain `eme-server` repo, so clone **this**
  server's repo there instead (official: add `--branch <clientbrand>`, and `BRANCH` in `.env`).
