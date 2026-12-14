---
name: ship-to-post
description: Draft LinkedIn posts from what a founder actually shipped, read from their git history, and add them to their FoundTrack tracker. Use when the user asks to turn commits, a release, a PR or "this week's work" into posts, or says they have nothing to post about.
---

# Ship to post

A technical founder's best material is already in their repository. This skill reads it, picks what is worth a post, and writes drafts into `tracker.json`, with every number traceable to git or to `facts.md`.

Needs a FoundTrack tracker (the `foundtrack` skill finds or sets one up) and a git repository. The script `scripts/harvest.py` (standard-library Python) prints the digest.

## 1. Harvest

Run, in the product's repository:

```sh
python3 <this skill>/scripts/harvest.py --since "7 days ago"
```

Use `--since-ref <tag>` for "since the last release", `--since <date>` for a sprint, `--repo <path>` when the tracker lives elsewhere. Several repositories: run it once per repo. "Nothing committed": say so and offer a wider range, or a light post instead (see `first-sprint`).

## 2. Pick

From the digest, choose up to three candidates. Good material, best first:

1. A release or a CHANGELOG line a user would care about.
2. A fix with a story: a bug, a wrong assumption, a revert, a rewrite (`What broke`).
3. A choice between options: a migration, a dependency swapped, something deleted (`Decision log`).
4. A visible feature with something to screenshot (`Shipped this week`).

Skip `[noise]` commits, dependency bumps, and refactors with nothing a reader can feel. For each candidate, show the user one line (what happened, which format, which commits) and ask which to draft. When a commit message is too thin to tell the story, ask the founder one question about it ("What made you rewrite the cache?"); their answer is the post.

## 3. Draft

Write each chosen post into `tracker.json` following the `foundtrack` skill's rules (schema, voice, `--check`), plus:

- `status` `Draft`, `category` `Build post` unless it is plainly a light post, `format` from the tracker's formats, `date` the next free slot in the founder's rhythm.
- `source`: the commits, PR or tag it came from (`commits 04662b0..2823b87`, `PR #42`, `v0.2.0`).
- Numbers: only from the digest (commit counts, lines, files, PR and release names) or from `facts.md`. Line counts impress nobody outside engineering: prefer what changed for the user. A performance or usage number that only appears in a commit message is a claim, not a fact: ask the founder to confirm it and add it to `facts.md` before using it.
- Never expose what the repo knows but readers shouldn't: customer names, internal hostnames, security fixes before they are released, anything under "Not public" in `facts.md`. Private repo names count too unless `facts.md` names the product.
- Shape: line 1 is the result or the surprise, alone. Then what you were trying to do, what you did, what you saw. Then what broke or what's next. Close on a question builders can answer from experience. 120 to 250 words.
- In `notes`, suggest the visual: which screen to capture, or which diff or terminal output to show.

Done when the drafts are in `tracker.json`, `serve.py --check` prints `OK`, and you have listed each draft in one line with its date.
