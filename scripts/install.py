#!/usr/bin/env python3
"""Agent-WebKit installer: install / status / update skills.

Never overwrites an existing skill directory unless --force is given
(update implies replace of that one skill only).
"""
import argparse
import filecmp
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = ["muse-xkit", "muse-cnkit"]


def skill_src(name):
    return os.path.join(ROOT, "skills", name)


def same_tree(a, b):
    if not os.path.isdir(b):
        return False
    for dirpath, dirs, files in os.walk(a):
        dirs[:] = [d for d in dirs if d != "__pycache__"]
        for f in files:
            if f.endswith(".pyc"):
                continue
            src = os.path.join(dirpath, f)
            dst = os.path.join(b, os.path.relpath(src, a))
            if not os.path.exists(dst) or not filecmp.cmp(src, dst, shallow=False):
                return False
    return True


def do_install(names, target, force):
    rc = 0
    for name in names:
        dst = os.path.join(target, name)
        if os.path.exists(dst) and not force:
            print(f"skip {name}: {dst} already exists "
                  f"(use update, or install --force to overwrite)")
            rc = 1
            continue
        if os.path.exists(dst):
            shutil.rmtree(dst)
        shutil.copytree(skill_src(name), dst,
                        ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        print(f"installed {name} -> {dst}")
    return rc


def do_status(target):
    for name in SKILLS:
        dst = os.path.join(target, name)
        if not os.path.isdir(dst):
            print(f"{name}: not installed ({dst})")
        elif same_tree(skill_src(name), dst):
            print(f"{name}: installed, up to date")
        else:
            print(f"{name}: installed, differs from this repo version "
                  f"(run update {name} to replace)")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(prog="install.py", description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for cmd in ("install", "update"):
        p = sub.add_parser(cmd)
        p.add_argument("skill", nargs="?", choices=SKILLS)
        p.add_argument("--all", action="store_true")
        p.add_argument("--target", required=True,
                       help="agent skills directory")
        if cmd == "install":
            p.add_argument("--force", action="store_true",
                           help="overwrite existing skill directory")
    p = sub.add_parser("status")
    p.add_argument("--target", required=True)
    args = ap.parse_args(argv)
    target = os.path.expanduser(args.target)
    if args.cmd == "status":
        return do_status(target)
    names = SKILLS if args.all else ([args.skill] if args.skill else [])
    if not names:
        ap.error("name a skill or pass --all")
    os.makedirs(target, exist_ok=True)
    return do_install(names, target,
                      force=getattr(args, "force", False) or args.cmd == "update")


if __name__ == "__main__":
    sys.exit(main())
