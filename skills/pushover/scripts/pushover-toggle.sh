#!/bin/bash
# pushover-toggle.sh on|off|status|list
# Turn Pushover notifications (~/bin/claude-pushover, run by the Stop and
# Notification hooks) on or off for the Claude Code project of the session that runs this.
# The project is the directory that holds the session's transcript,
# ~/.claude/projects/<project>/<session_id>.jsonl (e.g. -home-koteitan-claude).
# The flag is one file per project: ~/.claude/state/pushover/projects/<project>.
# claude-pushover sends only while that file exists.
dir="$HOME/.claude/state/pushover/projects"
case "${1:-status}" in
  list)
    found=0
    for f in "$dir"/*; do
      [ -e "$f" ] || continue
      echo "on: ${f##*/} ($(head -1 "$f"))"; found=1
    done
    [ "$found" = 1 ] || echo "pushover: on in no project"
    exit 0 ;;
  on|off|status) ;;
  *) echo "usage: pushover-toggle.sh on|off|status|list" >&2; exit 2 ;;
esac
sid="${CLAUDE_CODE_SESSION_ID:-}"
if [ -z "$sid" ]; then
  echo "pushover-toggle: CLAUDE_CODE_SESSION_ID is not set (run this from Claude Code's Bash tool)" >&2
  exit 1
fi
project=
for t in "$HOME"/.claude/projects/*/"$sid".jsonl; do
  [ -e "$t" ] && { project=${t%/*}; project=${project##*/}; break; }
done
if [ -z "$project" ]; then
  echo "pushover-toggle: no transcript ~/.claude/projects/*/$sid.jsonl" >&2
  exit 1
fi
flag="$dir/$project"
case "$1" in
  on)  mkdir -p "$dir" && echo "since $(date '+%F %T'), cwd $PWD" > "$flag" ;;
  off) rm -f "$flag" ;;
esac
if [ -e "$flag" ]; then
  echo "pushover: on (project $project, $(head -1 "$flag"))"
else
  echo "pushover: off (project $project)"
fi
