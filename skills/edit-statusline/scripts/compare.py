#!/usr/bin/env python3
"""Compare the statusLine payload Claude Code sends now with example.json.

Usage: compare.py [EXAMPLE] [CURRENT]
  EXAMPLE  default: example.json next to this script (redacted past payload)
  CURRENT  default: ~/.claude/statusline-last-input.json (raw latest payload,
           written by statusline-command.sh on every redraw)

Only the key structure is compared, not the values: example.json is redacted,
and values change on every redraw anyway. Prints
  - added / removed / type-changed key paths,
  - value-dependent differences (a null on one side) separately,
  - the paths statusline-command.sh reads that are absent now (the gauge or tag
    built from them shows nothing),
  - the situational keys, whose absence says nothing about removal.
"""
import json
import os
import re
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
EXAMPLE = os.path.join(HERE, "example.json")
CURRENT = os.path.expanduser("~/.claude/statusline-last-input.json")
SCRIPT = os.path.join(HERE, "statusline-command.sh")

# Present only in some situations (inside a git repo, a worktree, an agent
# session, vim mode, an open PR). Missing on one side is not a removal.
SITUATIONAL = ("agent", "pr", "vim", "worktree",
               "workspace.git_worktree", "workspace.repo")
# Objects whose keys are data, not schema (one key per miss cause seen so far).
# Not descended into.
DYNAMIC = {"prompt_cache.miss_causes"}


def kind(v):
    if v is None:
        return "null"
    return {dict: "object", list: "array", str: "string", bool: "bool",
            int: "number", float: "number"}[type(v)]


def paths(o, prefix=""):
    """{path: kind} for every key, nested objects included."""
    out = {}
    if isinstance(o, dict):
        for k, v in o.items():
            p = f"{prefix}.{k}" if prefix else k
            out[p] = kind(v)
            if p not in DYNAMIC:
                out.update(paths(v, p))
    return out


def situational(p):
    return any(p == s or p.startswith(s + ".") for s in SITUATIONAL)


def value_dependent(p, a, b):
    """True if p (present in a only) or its type change is explained by a
    value being null on one side -- e.g. prompt_cache.last_miss_cause is null
    until the first cache miss, then an object."""
    if p in a and p in b:
        return "null" in (a[p], b[p])
    parts = p.split(".")
    return any(b.get(".".join(parts[:i])) == "null"
               for i in range(1, len(parts)))


def used_paths():
    """Key paths the status line script reads (from its jq program)."""
    try:
        src = open(SCRIPT, encoding="utf-8").read()
    except OSError:
        return []
    m = re.search(r"jq -r '(.*?)'", src, re.S)
    if not m:
        return []
    found = re.findall(r"(?<![\w\]])\.([a-z_]+(?:\.[a-z_]+)*)", m.group(1))
    return sorted(set(found))


def main():
    ex_path = sys.argv[1] if len(sys.argv) > 1 else EXAMPLE
    cur_path = sys.argv[2] if len(sys.argv) > 2 else CURRENT
    ex = json.load(open(ex_path, encoding="utf-8"))
    cur = json.load(open(cur_path, encoding="utf-8"))
    pe, pc = paths(ex), paths(cur)

    age = int(time.time() - os.path.getmtime(cur_path))
    print(f"example: {ex_path}  (version {ex.get('version', '?')})")
    print(f"current: {cur_path}  (version {cur.get('version', '?')}, "
          f"written {age}s ago)")

    def show(title, items):
        print(f"\n## {title}: {len(items)}")
        for line in items:
            print("  " + line)

    added = [p for p in sorted(pc) if p not in pe]
    removed = [p for p in sorted(pe) if p not in pc]
    changed = [p for p in sorted(pc) if p in pe and pc[p] != pe[p]]
    noise = ([p for p in added if value_dependent(p, pc, pe)]
             + [p for p in removed if value_dependent(p, pe, pc)]
             + [p for p in changed if value_dependent(p, pc, pe)])
    added = [p for p in added if p not in noise]
    removed = [p for p in removed if p not in noise]
    changed = [p for p in changed if p not in noise]

    def fmt(p, d):
        tag = "  (situational)" if situational(p) else ""
        return f"{p}  [{d[p]}]{tag}"

    show("added (in current only)", [fmt(p, pc) for p in added])
    show("removed (in example only)", [fmt(p, pe) for p in removed])
    show("type changed", [f"{p}  [{pe[p]} -> {pc[p]}]" for p in changed])
    show("value-dependent (null on one side; not a schema change)",
         [f"{p}  [{pe.get(p, '-')} -> {pc.get(p, '-')}]" for p in noise])

    missing = [p for p in used_paths() if p not in pc]
    show("read by statusline-command.sh but absent now",
         [p + ("  (situational)" if situational(p) else "") for p in missing])


if __name__ == "__main__":
    main()
