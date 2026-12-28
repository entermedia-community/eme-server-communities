---
name: add-server-plugin
description: Use when adding, creating, swapping or syncing a plugin of an eme-server — "add plugin X", "create a plugin for this client", "use our fork of the catalog plugin", "pull the plugins", "push plugin changes", or a question about plugins/*.json and bin/plugins.sh. Covers the descriptor format, every plugins.sh command and which ones discard work, the webapp symlink, and the skeleton of a client plugin. Flutter apps are registered the same way, but create them with create-eme-app.
---

# Server plugins

A plugin is a git repo checked out in `plugins/<name>/` that extends the server. The server repo does not
contain its files, only a descriptor that says where to get them:

`plugins/<name>.json`

```json
{
	"repo": "https://github.com/<org>/eme-plugin-<name>.git",
	"branch": "main"
}
```

- The file name is the folder name. Every `plugins/*.json` is a plugin; there is no other list.
- `branch` is optional and defaults to `main`.
- `plugins/<name>/` must be in the server's `.gitignore`. `plugins.sh` adds it when it clones.
- Flutter apps (`eme-app-*`) and `eme-app-sdk` use the same format.

## Syncing: `bin/plugins.sh`

Every command works on **all** plugins and first clones the missing ones.

| Command | What it does | Risk |
|---|---|---|
| `status` (default) | Shows uncommitted changes and differences from the last fetch | None |
| `pull` | Clones missing plugins; fast-forwards the others | None, but see below |
| `update` | Resets to the remote branch; skips plugins with uncommitted changes | **Drops commits you have not pushed** (old HEAD kept as a `pre-update-*` tag) |
| `push "message"` | Commits **everything** in every changed plugin, then pushes | Publishes unrelated work. Check `status` first |
| `resetall` | Resets every plugin to the remote | **Deletes uncommitted changes for good** |

**Getting new versions.** Plugins are cloned without history (`--depth=1`), so once a plugin has new commits on
GitHub, `pull` usually stops with "refusing to merge unrelated histories" or "Cannot fast-forward". Nothing is
lost. Run `status` *before* fetching anything: if it reports nothing for a plugin, there is no work of your own in it and
`update` is safe. If it reports a difference, look at that plugin with git first.

Run `resetall` only when the user asks for it by name and has seen the output of `status`. To push one
plugin, use git inside its folder: `cd plugins/<name> && git status`.

## Add an existing plugin

1. Write `plugins/<name>.json`.
2. `bin/plugins.sh pull`, which clones it, ignores it in git and links it.
3. If it has `code/`, see "Java code" below, then `bin/restart.sh`.
4. Commit the descriptor and `.gitignore` in the **server** repo.

A plugin with an `html/` folder is served at `/<name>/` through the link
`webapp/<name> -> ../plugins/<name>/html`, which `plugins.sh` makes. No `html/`, no link.

## Create a plugin for a client

Name the repo `eme-plugin-<clientbrand>` and the folder `<clientbrand>`. It belongs in the same GitHub org as
the server. Client code goes here rather than in the core plugins, so that core updates stay easy.

```
plugins/<clientbrand>/
  README.md
  code/org/<company>/<clientbrand>/   Java classes
  html/src/plugin.xml                 their beans
  html/                               pages, _site.xconf, data
```

`html/src/plugin.xml`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<beans projectname="<clientbrand>" depends="finder">

	<bean id="AcmeOrderModule" class="org.acme.acme.orders.AcmeOrderModule" scope="prototype">
		<property name="moduleManager">
			<ref bean="moduleManager" />
		</property>
	</bean>

</beans>
```

Follow the server's `AGENTS.md`: no Groovy, logic in beans and not in static methods.

Then `git init -b main` in the folder, commit, create the GitHub repo and push (ask the user first), and add
the descriptor. Add the descriptor only once the repo exists, or `plugins.sh` fails for everyone else.

**Java code:** `bin/compile.sh` finds every `plugins/*/code` by itself. VS Code does not, so also add a line to
the server's `.classpath`, next to the others:

```xml
<classpathentry kind="src" path="plugins/<clientbrand>/code"/>
```

## Use a client's copy of a core plugin

Do this only when a client plugin cannot do the job, because the copy has to be kept up to date by hand.
Fork the plugin into the client's org, then point the **existing** descriptor at it, keeping its name:
`plugins/catalog.json` gets `"repo": "https://github.com/<org>/eme-plugin-catalog.git"`.

`plugins.sh` does not change the remote of a folder that is already cloned. In each existing checkout, with a
clean `git status`:

```bash
cd plugins/catalog
git remote set-url origin https://github.com/<org>/eme-plugin-catalog.git
git fetch origin && git status
```

## Remove a plugin

Delete the descriptor and the `webapp/<name>` link. Before deleting `plugins/<name>/`, check it for
uncommitted and unpushed work and ask the user.
