---
name: login-chm-again
description: Rejoin chm (cross-host-msg) with the same server, room and name this session joined with before. Use when the user says to log in to chm again / rejoin chm / chm に再ログイン, e.g. after the session was resumed or the chm client stopped.
---

# login-chm-again

Run `chm client start` again with the same `<name>`, `--server` and `--room` (and `--key-file`,
if it had one) as this session's last join. Take them from the earlier `chm client start`
command, or its `Joined the chm server <server> as <name> in room <room>` line, in this
conversation. If they are not there, ask the user; do not guess.
