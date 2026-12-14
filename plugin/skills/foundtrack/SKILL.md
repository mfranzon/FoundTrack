---
name: foundtrack
description: FoundTrack, a local LinkedIn content tracker for founders (index.html + tracker.json + facts.md) to plan posts, draft copy and record results. Use to set up a tracker, open it, add or edit planned posts, record a published post's stats, or close a sprint with its analytics.
---

# FoundTrack

A founder's LinkedIn plan as one data file and a page that edits it. `tracker.json` is the single source of truth: the page saves into it, and you edit it directly. `facts.md` beside it is the only source of numbers and claims for copy. The page needs the small local server in `assets/serve.py` (standard-library Python); opened as a plain file it cannot load the data.

Files in this skill: `assets/index.html` (the dashboard), `assets/serve.py` (server and `--check` validator), `assets/tracker.example.json` (starter data), `assets/facts.example.md` (starter facts file), `reference/schema.md` (every field and allowed value; read it before writing to `tracker.json`).

## Find the tracker

A tracker is a folder holding `index.html`, `serve.py` and `tracker.json`. Look in the current project first (`find . -name tracker.json -maxdepth 3`, then check it has a `posts` list). One found: use it. None: run **Set up**. Several: ask which.

## Set up

1. Ask for the folder (default `./foundtrack`), the date Sprint 1 starts (a Monday), the sprint length (default 7 days), and in one sentence each: what the product is, who it is for, and how often the founder wants to post.
2. Copy `assets/index.html` and `assets/serve.py` into the folder, `assets/tracker.example.json` to `tracker.json`, and `assets/facts.example.md` to `facts.md`.
3. Fill `settings` in `tracker.json` from step 1 (`intro` holds the rhythm). Fill the Product section of `facts.md` from step 1, and add any numbers the founder gives you, each with today's date and its source. If the project's README states facts (stack, licence, what it does), offer to copy them in.
4. If the folder is inside a git repository, suggest adding `tracker.json.bak` to `.gitignore`; `tracker.json` and `facts.md` are meant to be committed.
5. Keep or delete the two example posts and the example account, as the founder prefers. The 9 formats are a starting set for technical founders; edit them to fit.
6. Run `python3 serve.py --check`. Done when it prints `OK`.

## Open the dashboard

Run `python3 serve.py` in the tracker folder in the background and give the user http://127.0.0.1:8765. Port taken: `--port 8766`. The page saves every edit to `tracker.json` and keeps the previous version as `tracker.json.bak`; edits made to the file by hand show up when the user returns to the tab.

## Change the data

Edit `tracker.json` directly; the server does not need to run. Follow `reference/schema.md` for ids, enums and empty values. Done when `python3 serve.py --check` prints `OK`. Then tell the user what changed, in a line per post.

- **Plan a post**: add it with `status` `Idea`, or `Draft` once `copy` is written. A build post's copy opens on a result or a number, says what broke or what's next, and closes on a question readers can answer from experience.
- **Numbers and claims**: every number and every factual claim in `copy` comes from `facts.md` (or, for drafts made by the ship-to-post skill, from the git digest). When nothing there fits, write the line without a number and say so; never estimate. Anything under "Not public" in `facts.md` never appears in copy.
- **Voice**: write as the founder, first person, plain words. No hashtag blocks, no "I'm thrilled to announce", no emoji bullets, no engagement bait ("Agree?"). Links go in the first comment (`ref`), never in `copy`.
- **Record a published post**: set `status` to `Published`, add `link`, `impressions`, `reactions`, `comments`, `reposts` from LinkedIn analytics. Estimated dates get `approx: true`.
- **Close a sprint**: fill `sprints.s<N>` (`n`, `followers`, `profileViews`, `impressions`, `engagements`, `newFollowers`, `linkClicks`, `topPost`). Leave a figure `""` when LinkedIn doesn't show it; never estimate one.

## Get numbers from LinkedIn

Default: ask the user to paste figures, a screenshot, or the file LinkedIn's analytics page exports, and read the numbers from that.

Only when the user asks you to fetch them and a browser tool is available: read the user's own analytics pages (`linkedin.com/dashboard/`, `/analytics/creator/content/`, `/analytics/creator/audience/`, `/in/me/recent-activity/shares/`) in their own browser session. Tell them once that LinkedIn's terms discourage automated tools and that this is their choice. Reading is the whole job: never post, comment, react or change settings. A login or checkpoint page means stop and ask the user to resolve it. LinkedIn often shows a change as "54%" with no direction: record the absolute figures and work out the direction from them, never from the percentage.
