#!/usr/bin/env python3
"""Install this repo as an agent skill.

Usage:
    python scripts/install.py                  # all targets (claude, codex, gemini, grok)
    python scripts/install.py --target codex   # one target
    python scripts/install.py --copy           # copy instead of symlink
    python scripts/install.py --dry-run        # print what would happen
    python scripts/install.py --repo PATH      # use another checkout of this repo

Targets (as of December 2026):
    claude  ~/.claude/skills/life-bargaining-handbook-us   Claude Code (user scope)
    codex   ~/.agents/skills/life-bargaining-handbook-us   OpenAI Codex CLI / IDE / app (user scope)
    gemini  ~/.gemini/skills/life-bargaining-handbook-us   Gemini CLI (enable experimental.skills)
    grok    ~/.claude/skills/life-bargaining-handbook-us   Grok Build reads Claude Code skills + AGENTS.md

The repo root is the skill folder: SKILL.md sits at its root with criteria/, protocols/ and code-maps/ beside it.
"""
import argparse
import os
import shutil
import sys

NAME = "life-bargaining-handbook-us"
HOME = os.path.expanduser("~")
TARGETS = {
    "claude": os.path.join(HOME, ".claude", "skills", NAME),
    "codex": os.path.join(HOME, ".agents", "skills", NAME),
    "gemini": os.path.join(HOME, ".gemini", "skills", NAME),
    "grok": os.path.join(HOME, ".claude", "skills", NAME),
}
NOTES = {
    "claude": "Claude Code: user scope. Project scope = <project>/.claude/skills/",
    "codex": "Codex: user scope. Project scope = <project>/.agents/skills/ ; AGENTS.md is auto-loaded in the repo",
    "gemini": "Gemini CLI: enable experimental.skills; `gemini skills install <git-url>` does the same thing",
    "grok": "Grok Build: reads Claude Code skills and AGENTS.md; one-off session = grok --rules \"$(cat SKILL.md)\"",
}


def ignore_git(dirpath, names):
    return [n for n in names if n in (".git", "__pycache__")]


def install(repo, dest, copy_mode, dry_run, force):
    if os.path.islink(dest):
        if os.path.realpath(dest) == os.path.realpath(repo):
            return "already linked"
        if not force:
            return "exists (other link; use --force)"
        if not dry_run:
            os.unlink(dest)
    elif os.path.exists(dest):
        if not force:
            return "exists (use --force to replace)"
        if not dry_run:
            shutil.rmtree(dest)

    if dry_run:
        return "would " + ("copy to " if copy_mode else "symlink to ") + dest

    os.makedirs(os.path.dirname(dest), exist_ok=True)
    if copy_mode:
        shutil.copytree(repo, dest, ignore=ignore_git)
        return "copied"
    try:
        os.symlink(repo, dest, target_is_directory=True)
        return "linked"
    except (OSError, NotImplementedError):
        shutil.copytree(repo, dest, ignore=ignore_git)
        return "linked fails on this OS -> copied"


def main():
    ap = argparse.ArgumentParser(description="Install life-bargaining-handbook-us as an agent skill")
    ap.add_argument("--target", default="all", choices=["all"] + sorted(TARGETS))
    ap.add_argument("--copy", action="store_true", help="copy instead of symlink")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--repo", default=None, help="path to this repo (default: parent of scripts/)")
    a = ap.parse_args()

    repo = os.path.abspath(a.repo or os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    if not os.path.isfile(os.path.join(repo, "SKILL.md")):
        print("Not a checkout of the handbook (no SKILL.md in %s)" % repo)
        sys.exit(1)

    targets = sorted(TARGETS) if a.target == "all" else [a.target]
    seen = {}
    for t in targets:
        dest = TARGETS[t]
        if dest in seen:  # claude and grok share the same folder
            print("[%s] -> same folder as %s (%s)  — %s" % (t, seen[dest], dest, NOTES[t]))
            continue
        seen[dest] = t
        res = install(repo, dest, a.copy, a.dry_run, a.force)
        print("[%s] %s -> %s  (%s)  — %s" % (t, res, dest, dest if not os.path.islink(dest) else os.path.realpath(dest), NOTES[t]))
    print("\nDone. Restart the agent, then ask a question in plain language.")


if __name__ == "__main__":
    main()
