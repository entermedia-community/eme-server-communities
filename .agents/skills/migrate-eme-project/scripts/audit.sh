#!/usr/bin/env bash
# Reports what a migration has to deal with. Read-only: it does not fetch, and
# compares histories in a temporary repo, so nothing is written to the servers
# or apps it looks at.
#   audit.sh --server PATH [--app PATH]...
# The upstream is origin/main of the eme-server-communities checkout that holds
# this script; run `git fetch origin` there first.
set -euo pipefail

usage() { echo "Usage: $0 --server PATH [--app PATH]..." >&2; exit 1; }
WORKSPACE="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../.." && pwd)"
SERVER="" APPS=()
while [ $# -gt 0 ]; do
  [ $# -ge 2 ] || usage
  case "$1" in
    --server) SERVER="$(cd "$2" && pwd)" ;;
    --app) APPS+=("$(cd "$2" && pwd)") ;;
    *) usage ;;
  esac
  shift 2
done
[ -n "$SERVER" ] || [ ${#APPS[@]} -gt 0 ] || usage

export GIT_OPTIONAL_LOCKS=0   # `git status` must not refresh the index
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

is_repo() { [ "$(git -C "$1" rev-parse --show-toplevel 2>/dev/null)" = "$(cd "$1" && pwd -P)" ]; }
objects() { (cd "$1" && cd "$(git rev-parse --git-path objects)" && pwd -P); }

repo_state() {
  local dir="$1"
  if ! is_repo "$dir"; then echo "  git: NOT A GIT REPO"; return; fi
  # Remote addresses can contain a password: never print it.
  git -C "$dir" remote -v | awk '/\(fetch\)/ {print "  remote " $1 ": " $2}' | sed 's#//[^/@]*@#//#'
  [ -n "$(git -C "$dir" remote)" ] || echo "  remote: NONE, exists only on this computer"
  echo "  branch: $(git -C "$dir" branch --show-current || true)"
  echo "  uncommitted files: $(git -C "$dir" status --porcelain | wc -l | tr -d ' ')"
  echo "  commits on no remote (as last fetched): $(git -C "$dir" log --oneline --branches --not --remotes | wc -l | tr -d ' ')"
  echo "  stashes: $(git -C "$dir" stash list | wc -l | tr -d ' ')"
  [ "$(git -C "$dir" rev-parse --is-shallow-repository)" = false ] || echo "  history: SHALLOW, run git fetch --unshallow before comparing"
}

if [ -n "$SERVER" ]; then
  echo "SERVER $SERVER"
  repo_state "$SERVER"
  if is_repo "$SERVER"; then
    git -C "$SERVER" remote -v | grep -q 'eme-server-communities' ||
      echo "  DETACHED: no remote points to eme-server-communities"

    git init -q --bare "$TMP/compare"
    { objects "$SERVER"; objects "$WORKSPACE"; } > "$TMP/compare/objects/info/alternates"
    ours="$(git -C "$SERVER" rev-parse HEAD)"
    theirs="$(git -C "$WORKSPACE" rev-parse origin/main)"
    cd "$TMP/compare"
    if base="$(git merge-base "$ours" "$theirs")"; then
      echo "  history: SHARED, last common commit $(git log -1 --format='%h %ad' --date=short "$base")"
      echo "  own commits since: $(git rev-list --count "$theirs..$ours"); missing from upstream: $(git rev-list --count "$ours..$theirs")"
      status=0
      git merge-tree --write-tree --name-only --no-messages "$ours" "$theirs" > "$TMP/merge" 2>"$TMP/merge.err" || status=$?
      case "$status" in
        0) echo "  trial merge: no conflicts" ;;
        1) echo "  trial merge: $(sed 1d "$TMP/merge" | wc -l | tr -d ' ') files in conflict"
           # Counted per folder: committed builds conflict in every file.
           sed 1d "$TMP/merge" | awk -F/ '{print (NF > 3 ? $1 "/" $2 "/" $3 "/..." : $0)}' | sort | uniq -c | head -40 ;;
        *) echo "  trial merge: not possible: $(head -1 "$TMP/merge.err")" ;;
      esac
    else
      echo "  history: UNRELATED to eme-server-communities"
    fi
    cd "$SERVER"
    tracked="$(git ls-files plugins | grep -Ev '^plugins/[^/]*\.json$|/\.DS_Store$' | cut -d/ -f1-2 | sort | uniq -c || true)"
    [ -z "$tracked" ] || printf '  plugin folders tracked by the server repo (files):\n%s\n' "$tracked"
    links="$(git ls-files -s | awk '$1 == 160000 {print "    " $4}')"
    [ -z "$links" ] || printf '  nested repos recorded without their content (gitlinks):\n%s\n' "$links"
  fi
  cd "$SERVER"
  for dir in plugins/*/; do
    [ -d "$dir" ] || continue
    name="$(basename "$dir")"
    [ -f "plugins/$name.json" ] || echo "  plugin without descriptor: plugins/$name"
  done
  for file in plugins/*.json; do
    [ -f "$file" ] || continue
    [ -d "${file%.json}/.git" ] || echo "  descriptor without checkout: $file"
  done
  [ -f plugins/eme-app-sdk.json ] || echo "  plugins/eme-app-sdk.json: MISSING"
  for page in webapp/site/*/; do
    if [ -f "$page/main.dart.js" ]; then
      name="${page%/}"
      if [ -L "$name" ]; then kind="link to $(readlink "$name")"
      elif is_repo "$SERVER" && [ -n "$(git ls-files "$name/main.dart.js")" ]; then kind="build COMMITTED to the server repo"
      else kind="copied build"; fi
      echo "  published app: $name ($kind)"
    fi
  done
fi

for app in ${APPS[@]+"${APPS[@]}"}; do
  echo "APP $app"
  repo_state "$app"
  cd "$app"
  [ "$(basename "$(dirname "$app")")" = plugins ] || echo "  location: OUTSIDE a plugins folder"
  [[ "$(basename "$app")" =~ ^eme-app-[a-z0-9-]+$ ]] || echo "  folder name: not eme-app-<shortname>"
  if [ -f pubspec.yaml ]; then
    echo "  package: $(sed -n 's/^name: *//p' pubspec.yaml)"
    if grep -q '^  eme_app_sdk:' pubspec.yaml; then
      echo "  SDK:$(grep -A4 '^  eme_app_sdk:' pubspec.yaml | sed -nE 's/^ {4,6}(path|git|url|ref):/ \1:/p' | tr '\n' ' ')"
      grep -A1 '^  eme_app_sdk:' pubspec.yaml | grep -q 'path: \.\./eme-app-sdk *$' || echo "  SDK: not the standard path ../eme-app-sdk"
    else
      echo "  SDK: NOT USED"
    fi
    [ -d lib ] && { grep -rq 'EmeAuthView' lib && echo "  login: EmeAuthView" || echo "  login: its own"; }
  else
    echo "  NOT A FLUTTER APP (no pubspec.yaml)"
  fi
  if is_repo "$app"; then
    ignored="$(git status --porcelain --ignored | sed -n 's/^!! //p' | grep -Ev '(^|/)(build|\.dart_tool|\.idea|\.gradle|Pods|node_modules|ephemeral)/$|\.DS_Store$|\.iml$|\.flutter-plugins|GeneratedPluginRegistrant|local\.properties$|\.log$' || true)"
    [ -z "$ignored" ] || printf '  files git ignores, so a clone will not have them:\n%s\n' "$(printf '%s\n' "$ignored" | sed 's/^/    /')"
  fi
  paths="$(grep -nE '\.\./|/Users/|/home/|webapp/' ./*.sh ./*.code-workspace .vscode/*.json .github/workflows/* 2>/dev/null | cut -c1-140 || true)"
  [ -z "$paths" ] || printf '  paths that depend on where the app is:\n%s\n' "$(printf '%s\n' "$paths" | sed 's/^/    /')"
done
