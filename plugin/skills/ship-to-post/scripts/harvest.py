#!/usr/bin/env python3
"""Summarise what shipped in a git repository, as raw material for posts.

  python3 harvest.py [--repo .] [--since "7 days ago" | --since-ref v0.3.0] [--json]

Prints a digest: totals, releases (tags), pull requests, the areas of the code
that moved, CHANGELOG additions and every commit with its size. Every number
in the digest is counted from git, so a post may cite it. Standard library only.
"""
import argparse, json, re, subprocess, sys
from collections import Counter

NOISE = re.compile(r"^(wip|fixup!|squash!|typo|fix typo|format|lint|bump |chore\(deps\)|merge branch)", re.I)
PR = re.compile(r"(?:pull request |\()#(\d+)\)?")
TRAILER = re.compile(r"^[A-Za-z-]+-by: .*$|^Change-Id: .*$", re.M | re.I)


def git(repo, *args):
    r = subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"git {' '.join(args)}: {r.stderr.strip()}")
    return r.stdout


def commits(repo, rng):
    out = git(repo, "log", *rng, "--no-merges", "--date=short",
              "--pretty=format:%x1e%h%x1f%ad%x1f%an%x1f%s%x1f%b%x1f", "--numstat")
    res = []
    for chunk in out.split("\x1e")[1:]:
        sha, date, author, subject, body, stat = chunk.split("\x1f")
        files, add, rem = [], 0, 0
        for line in stat.strip().splitlines():
            a, d, path = line.split("\t", 2)
            files.append(path)
            add += int(a) if a.isdigit() else 0
            rem += int(d) if d.isdigit() else 0
        res.append({"sha": sha, "date": date, "author": author, "subject": subject.strip(),
                    "body": " ".join(TRAILER.sub("", body).split())[:300], "files": files, "added": add,
                    "removed": rem, "noise": bool(NOISE.match(subject.strip()))})
    return res


def area(path):
    parts = path.split("/")
    return parts[0] if len(parts) == 1 else "/".join(parts[:2]) if parts[0] in ("src", "lib", "app", "packages", "apps") else parts[0]


def harvest(repo, since, since_ref):
    rng = [f"{since_ref}..HEAD"] if since_ref else [f"--since={since}"]
    cs = commits(repo, rng)
    head = git(repo, "rev-parse", "--short", "HEAD").strip()
    merges = git(repo, "log", *rng, "--merges", "--pretty=format:%s").splitlines()
    prs = sorted({int(m) for s in merges + [c["subject"] for c in cs] for m in PR.findall(s)})
    if since_ref:
        tags = git(repo, "tag", "--merged", "HEAD", "--no-merged", since_ref, "--sort=creatordate").split()
    else:
        tags = [t for t, d in (l.split("\t") for l in git(repo, "for-each-ref", "refs/tags", "--sort=creatordate",
                f"--format=%(refname:short)\t%(creatordate:unix)").splitlines() if l)
                if cs and int(d) >= int(git(repo, "log", "-1", "--format=%at", cs[-1]["sha"]).strip())]
    changelog = []
    first = cs[-1]["sha"] if cs else None
    if first:
        base = since_ref or (first + "^" if git(repo, "rev-list", "--parents", "-n1", first).split()[1:] else None)
        if base:
            for name in ("CHANGELOG.md", "CHANGES.md", "HISTORY.md"):
                diff = git(repo, "diff", f"{base}..HEAD", "--", name)
                changelog += [l[1:].strip() for l in diff.splitlines() if l.startswith("+") and not l.startswith("+++") and l[1:].strip()]
    areas = Counter(area(f) for c in cs for f in c["files"])
    return {
        "repo": git(repo, "rev-parse", "--show-toplevel").strip().rsplit("/", 1)[-1],
        "range": f"{since_ref}..{head}" if since_ref else f"since {since} .. {head}",
        "from": cs[-1]["date"] if cs else "", "to": cs[0]["date"] if cs else "",
        "totals": {"commits": len(cs), "authors": len({c["author"] for c in cs}),
                   "files_changed": len({f for c in cs for f in c["files"]}),
                   "lines_added": sum(c["added"] for c in cs), "lines_removed": sum(c["removed"] for c in cs)},
        "releases": tags, "pull_requests": prs,
        "areas": areas.most_common(8), "changelog": changelog[:40], "commits": cs,
    }


def markdown(d):
    t = d["totals"]
    if not t["commits"]:
        return f"# Nothing committed in {d['repo']} ({d['range']})\n\nWiden the range with --since or --since-ref."
    out = [f"# Shipped in {d['repo']} ({d['range']}, {d['from']} to {d['to']})", "",
           f"{t['commits']} commits by {t['authors']} author(s), {t['files_changed']} files changed, "
           f"+{t['lines_added']} / -{t['lines_removed']} lines.", ""]
    if d["releases"]:
        out += ["## Releases", *[f"- {r}" for r in d["releases"]], ""]
    if d["pull_requests"]:
        out += ["## Pull requests", ", ".join(f"#{n}" for n in d["pull_requests"]), ""]
    if d["areas"]:
        out += ["## Areas that moved (files touched)", *[f"- {a}: {n}" for a, n in d["areas"]], ""]
    if d["changelog"]:
        out += ["## CHANGELOG additions", *[f"- {l.lstrip('-* ')}" for l in d["changelog"]], ""]
    out += ["## Commits (newest first; [noise] = unlikely post material)"]
    for c in d["commits"]:
        out.append(f"- {c['sha']} {c['date']} {'[noise] ' if c['noise'] else ''}{c['subject']} "
                   f"({len(c['files'])} files, +{c['added']}/-{c['removed']})")
        if c["body"] and not c["noise"]:
            out.append(f"  {c['body']}")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--repo", default=".")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--since", default="7 days ago", help='git date, e.g. "7 days ago" or 2027-01-18')
    g.add_argument("--since-ref", help="tag or commit: everything after it")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    d = harvest(a.repo, a.since, a.since_ref)
    print(json.dumps(d, indent=2) if a.json else markdown(d))


if __name__ == "__main__":
    main()
