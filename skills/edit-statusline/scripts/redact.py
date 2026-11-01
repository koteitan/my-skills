#!/usr/bin/env python3
"""Redact a statusLine payload so it can be committed as example.json.

Usage: redact.py [INPUT] > example.json
  INPUT  default: ~/.claude/statusline-last-input.json

Every string that identifies the user, a session, a path or a repository is
replaced with "...". The key structure is kept as is (compare.py relies on it).
Strings that survive are listed on stderr: read them, and redact by hand any
that is personal (a new field this script does not know about yet).
"""
import json
import os
import re
import sys

INPUT = os.path.expanduser("~/.claude/statusline-last-input.json")
R = "..."

# Redacted by key name, wherever it appears.
KEYS = {"session_id", "prompt_id", "transcript_path", "cwd", "scratchpad_dir",
        "session_name", "current_dir", "project_dir", "added_dirs",
        "git_worktree", "original_cwd", "path", "url", "name", "branch",
        "original_branch", "host", "owner"}
# Redacted whole, every string below them.
SUBTREES = {"workspace.repo", "worktree", "pr"}
# Strings kept although their key is in KEYS: identify nothing personal.
KEEP = {"model.display_name", "output_style.name", "agent.name"}

UUID = re.compile(r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$",
                  re.I)


def looks_personal(s):
    return (s.startswith(("/", "~")) or "/home/" in s or "://" in s
            or UUID.match(s) is not None)


def redact(o, path="", under=False):
    if isinstance(o, dict):
        out = {}
        for k, v in o.items():
            p = f"{path}.{k}" if path else k
            hide = (under or p in SUBTREES or k in KEYS) and p not in KEEP
            out[k] = redact(v, p, hide)
        return out
    if isinstance(o, list):
        return [redact(v, path, under) for v in o]
    if isinstance(o, str):
        return R if under or looks_personal(o) else o
    return o


def strings(o, path=""):
    if isinstance(o, dict):
        for k, v in o.items():
            yield from strings(v, f"{path}.{k}" if path else k)
    elif isinstance(o, list):
        for v in o:
            yield from strings(v, path + "[]")
    elif isinstance(o, str) and o != R:
        yield path, o


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else INPUT
    out = redact(json.load(open(src, encoding="utf-8")))
    json.dump(out, sys.stdout, indent=2, ensure_ascii=False)
    sys.stdout.write("\n")
    print("strings kept (check none is personal):", file=sys.stderr)
    for p, s in strings(out):
        print(f"  {p} = {s}", file=sys.stderr)


if __name__ == "__main__":
    main()
