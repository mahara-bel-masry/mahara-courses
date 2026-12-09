set -eu
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null
export GIT_AUTHOR_NAME=Farag GIT_AUTHOR_EMAIL=farag@example.com
export GIT_COMMITTER_NAME=Farag GIT_COMMITTER_EMAIL=farag@example.com
DAY=1
stamp() { DAY=$((DAY+1)); export GIT_AUTHOR_DATE="2026-01-$(printf '%02d' $DAY)T10:00:00+0200" GIT_COMMITTER_DATE="2026-01-$(printf '%02d' $DAY)T10:00:00+0200"; }
commit() { stamp; printf '%s\n' "$3" > "$2"; git add "$2"; git commit -q -m "$1"; }
newrepo() { rm -rf "$1"; mkdir -p "$1"; cd "$1"; git init -q -b main; DAY=1; }
