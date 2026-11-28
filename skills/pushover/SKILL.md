---
name: pushover
description: Turn Pushover mobile notifications on or off for this Claude Code project (all sessions started in the same directory), or report whether they are on. Notifications are off by default; once on, the phone is notified when a turn ends waiting for the human (the final reply does not end with 🤖) or when Claude asks for permission. Use when the user says /pushover on|off|status|list, "pushover をオンにして", "pushover をオフにして", "通知をオンにして", "スマホに通知して", or asks whether / where pushover is on.
---

# pushover

Run the toggle script with `on`, `off`, `status` or `list`, then tell the user the lines it prints.

```bash
~/.claude/skills/pushover/scripts/pushover-toggle.sh on
```

- Take the subcommand from the user's words. A bare `/pushover` with nothing else means `on`.
  `list` prints every project that is on.
- The project is the directory that holds this session's transcript,
  `~/.claude/projects/<project>/<session_id>.jsonl` (e.g. `-home-koteitan-claude` for a session
  started in `~/claude`). The script finds it from `$CLAUDE_CODE_SESSION_ID`, so run it with the
  Bash tool of a session in the project that should notify.
- `on` writes `~/.claude/state/pushover/projects/<project>`; `off` removes it.

## What gets sent

`~/bin/claude-pushover` runs on every Stop and Notification hook. It takes the project from the hook's
`transcript_path` and sends only when that project's flag file exists and the turn is the human's:

| hook | sent when |
|------|-----------|
| Stop | the final reply does not end with 🤖 |
| Notification | `notification_type` is `permission_prompt` or `elicitation_dialog` |

This is the same rule as the wezterm visual bell (`~/.claude/hooks/wezterm-attn.sh`), except that the
bell also lights on `agent_completed`, `auth_success` and `push_notification`. Neither of them reacts
to `idle_prompt`.

So the waiting mark decides it: end with 👤 when waiting for the human (notified), with 🤖 when
waiting for agents or processes (not notified).

## Scope

- Per project. It stays on across `/clear`, restarts and new sessions in the same directory, until `off`.
- Every session of that project notifies, including other sessions running at the same time and agent
  team teammates started there. Subagents have no Stop hook of their own.
- A session started in a subdirectory is a different project.
