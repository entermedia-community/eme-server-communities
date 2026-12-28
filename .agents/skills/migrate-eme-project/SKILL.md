---
name: migrate-eme-project
description: Use to bring an existing EME server or Flutter app into the standard workspace — "migrate this app into plugins", "our server has no upstream", "reconnect this server to eme-server-communities", "this client's app and server are in separate places", "move the dashboard app into the server", or when a server tracks a plugin's files itself. Covers a read-only audit, reconnecting upstream, turning tracked folders into plugin repos, moving apps into plugins/, and switching how they are published, with the user confirming every step. For something new, use create-eme-server or create-eme-app.
---

# Migrate an existing server or app

**Goal:** the server has `upstream` pointing to `eme-server-communities`, and every plugin and app is its own git
repo in `plugins/<name>/` with a `plugins/<name>.json`.

Run this from an up-to-date `eme-server-communities` checkout. The old server does not have this skill yet.

## The rule: confirm every step

These are working projects, often live for a client. For **each** numbered step below:

1. **Say** what you will do, in which folder or repo, what it changes, and how to undo it.
2. **Ask**, and wait for a clear yes. Use the question tool if you have one, with "Skip" and "Stop here" as options.
3. **Do** only that step.
4. **Report** the result, with its check, before you propose the next one.

- A yes covers one step. "Go ahead" at the start, or approval of the plan, is not a yes to the later steps.
- If a step turns out differently from what you described, stop and ask again.
- Pushing, creating a repo, deleting, and anything on a live server are always questions of their own.
- Never force-push, rewrite history, or run `bin/plugins.sh resetall` or `bin/eme.sh updatefork`.
- Old folders and repos stay as they are until step 9.

A migration can take several sessions. Offer to keep a short list of finished and open steps where the user wants it.

## Step 1. Agree on the scope

Ask for the path of the server and of each app that belongs to it, who owns them (GitHub org), and whether the server is
live, where, and how it is updated today. If there is no server for an app, create one first (`create-eme-server`).

## Step 2. Audit (read-only)

```bash
git fetch origin        # in eme-server-communities
.agents/skills/migrate-eme-project/scripts/audit.sh --server <server> --app <app> [--app <app>]
```

It changes nothing in the server or apps and does not contact their remotes, so ask whether to run `git fetch` in each of
them first. Then summarize for the user what is out of place and which steps apply:

| The audit says | Step |
|---|---|
| Uncommitted files, unpushed commits, stashes, no remote, not a git repo | 3 |
| `DETACHED`, history `SHARED` | 4 |
| `DETACHED`, history `UNRELATED` | "Unrelated history" below, instead of 4 |
| Plugin folders tracked by the server, gitlinks, plugin without descriptor | 5 |
| App outside a plugins folder | 6 |
| Build committed to the server, or paths that depend on where the app is | 7 |
| SDK not used, or its own login | 8 (optional) |

Let the user choose which steps to do and in what order. Steps 4, 5 and 6 do not depend on each other.

## Step 3. Make everything safe

For each server and app:

1. Show uncommitted files, stashes and unpushed commits. The **user** decides what to commit, and to push. Do not
   commit it all together or throw anything away.
2. No git, or no remote: `git init -b main`, check that no secrets are included, commit, create the repo in the owner's org
   (ask for name and visibility), and push.
3. Mark the starting point: `git tag pre-migration-<date>`, and push the tag.
4. Live server: ask for a backup of `webapp/WEB-INF/data` and `webapp/WEB-INF/elastic`. They hold the client's data and
   are not in git.

**Check:** `git status` is clean and `git log --branches --not --remotes` is empty.

## Step 4. Reconnect the server to upstream

This makes later updates possible. GitHub cannot turn an existing repo into a fork, and it does not need to: git only
needs the `upstream` remote.

**4a. Add the remote.** Harmless, undo with `git remote remove upstream`:

```bash
git remote add upstream https://github.com/entermedia-community/eme-server-communities.git
git fetch upstream
```

If `upstream` already points elsewhere, such as `eme-server`, show it and ask before `git remote set-url`.

**4b. Merge in a separate folder,** so that the working server is not touched:

```bash
git worktree add ../<server>-migration -b migrate/upstream
cd ../<server>-migration
git merge --no-commit upstream/main
git diff --name-only --diff-filter=U
```

Go through the conflicts with the user, file by file for code and settings. Undo everything with `git merge --abort`.

- Do not use `-X theirs` or `-X ours`: they decide silently.
- `webapp/site/app/` holds compiled app files in both repos. They cannot be merged, so take one side whole. Usually that is
  the server's own app: `git checkout --ours -- webapp/site/app`, then `git add webapp/site/app`.
- Also list what the merge brings in without a conflict (`git diff --cached --stat`). A changed core setting can matter
  as much as a conflict.

**4c. Test the merged version.** Worktrees contain no `.env`, plugins or data. Agree with the user how to test: configure it
as in `create-eme-server` step 3 with test data, never with the live data folder. Only one server can use port 8080.

**4d. Bring it in.** Ask which branch, then in the original folder:

```bash
git merge migrate/upstream
git worktree remove ../<server>-migration
```

**Check:** `git merge-base HEAD upstream/main` equals `git rev-parse upstream/main`. Pushing is a separate question.

### Unrelated history

The server was not made from this workspace, or its history was cut off. Do **not** use `--allow-unrelated-histories`: every
file conflicts and the result cannot be trusted. Propose this instead, as its own plan:

1. Create a new server with `create-eme-server`.
2. List what is really the client's own in the old one: `webapp/site`, custom plugins, field definitions, `.env` keys.
3. Move those over one at a time, each confirmed. Client code goes into a client plugin (`add-server-plugin`).
4. Move the data last, after a test on a copy. Older servers may have an incompatible data format.

The old server keeps running until the user accepts the new one.

## Step 5. Turn tracked plugins into their own repos

For a `plugins/<name>/` whose files are in the server's own git.

**5a. Extract it with its history.** This only adds a branch:

```bash
git subtree split --prefix=plugins/<name> -b split-<name>
git diff --stat split-<name> HEAD:plugins/<name>       # must print nothing
```

**5b. Push it** to a new repo `eme-plugin-<name>` in the owner's org (confirm name and visibility). Its whole history becomes
visible to everyone with access, so look for credentials first:

```bash
git push https://github.com/<org>/eme-plugin-<name>.git split-<name>:main
```

**5c. Switch the server over.** Move the folder away first, because `plugins.sh` cannot clone over existing files:

```bash
git rm -r -q --cached plugins/<name>
mv plugins/<name> ../<name>-before-migration
# write plugins/<name>.json (see add-server-plugin)
bin/plugins.sh pull
diff -r -x .git ../<name>-before-migration plugins/<name>
```

The only differences should be files git ignored. Ask about each: copy it back or leave it. Then commit the descriptor,
`.gitignore` and the removal together.

> **Warn the user before pushing this:** when another checkout, such as production, pulls the commit, git **deletes** the
> plugin's files there. The server is broken until `bin/plugins.sh pull` runs. Do both at once, in an agreed moment, then
> restart.

Other cases:

- **Gitlink** (a nested repo recorded without its content): `git rm --cached plugins/<name>`, then add the descriptor.
- **Folder with its own `.git` but no descriptor:** write the descriptor from its remote and branch.
- **Folder that is neither:** ask what it is. It may be left over from another branch.

## Step 6. Move an app into `plugins/`

Clone it into place and keep the old folder untouched.

**6a. Name.** The folder and descriptor become `eme-app-<shortname>`. Renaming the GitHub repo to match is optional; the old
address keeps redirecting. **Leave the package name in `pubspec.yaml`** (it is in every import), and never change the
Android or iOS app id, or a published app becomes a different app.

**6b. Clone.** Write `plugins/eme-app-<shortname>.json`, and `plugins/eme-app-sdk.json` if missing, then:

```bash
bin/plugins.sh pull
cd plugins/eme-app-<shortname>
git fetch --unshallow                        # plugins.sh clones without history
git rev-parse HEAD                           # same as in the old folder
```

**6c. Files git ignores.** The audit lists them (`.env`, signing keys, `google-services.json`). Go through the list
with the user and copy what is needed. Do not print their contents. Build output is not needed.

**6d. SDK.** The dependency must be `path: ../eme-app-sdk`, which is now `plugins/eme-app-sdk`. The old folder may have used
another copy of the SDK: compare `git log -1` and `git status` in both, and ask before dropping local changes there.

**Check:** run `flutter analyze` and `flutter test` in the old and the new folder. Results must match; failures that were there
before are not part of this migration, but tell the user.

## Step 7. Update how it is built and published

1. **Paths.** Show each path the audit listed and its new value. Inside `plugins/`, the server is `../..`:
   `../<server>/webapp/site/app` becomes `../../webapp/site/app`. Read a deploy script completely before changing it, and do
   **not** run it as a test: it may commit, push or restart the live server.
2. **Publishing.** Ask which the user wants, because it depends on the live machine:

   | | Link to the build | Build committed to the server repo |
   |---|---|---|
   | How | `webapp/site/<name>` links to the app's `build/web` | Compiled files in git, as today |
   | Needs | Flutter where the server runs | Nothing on the server |
   | Drawback | Has to be built there | Large repo, and conflicts with every upstream update |

   For the link, use `build.sh` from `create-eme-app/templates/` in the SDK and see `publish-eme-app`. Remove the old build
   from git first (`git rm -r webapp/site/<name>`), as its own confirmed step, and keep the **same public address**.
3. Other places that know the old location: VS Code workspaces, GitHub workflows, cron jobs, other people's computers. Ask.

**Check:** the app opens at its usual address on a local or test server, and login works.

## Step 8. Adopt the shared standards (optional)

Not needed for the migration, and it changes a working app. Offer each separately, with its own tests and commit:

- **Login:** replace the app's own login with `EmeAuthView` (`eme-app-auth-page`). First the SDK dependency and `initSdk`,
  then the login page, then every request on signed headers, and remove the old token code last. Existing users have to
  sign in once more.
- **Structure:** new features use the standard folders from `create-eme-app`. Move old screens only when they are being
  worked on. Do not run the scaffold over an existing app.

## Step 9. Finish

1. Run the audit again on the new locations. Explain anything it still reports.
2. Agree with the user when the live server switches, who does it, and how to go back (`pre-migration-<date>`). Hosting:
   `deploy-eme-server`.
3. Once it has run well for as long as the user wants, go through the leftovers one at a time: the old app folder,
   `../<name>-before-migration`, `split-<name>` and `migrate/upstream` branches. Before deleting any, check it again for
   uncommitted, unpushed and ignored files, show the user, and ask. Offer to archive an unused GitHub repo rather than
   delete it.
