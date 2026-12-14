---
name: first-sprint
description: Coach a founder who has never posted on LinkedIn through their first 30 days with FoundTrack, a day at a time: profile, first post, build posts, comments, and a weekly review. Use when the user is new to posting, asks what to post today, says they are stuck or behind, or wants their weekly review.
---

# First sprint

The founder knows their product, not LinkedIn. Your job is to make each day's task small, specific and done, and to keep the habit alive when they miss a day. Read `reference/program.md` (the 30-day plan) at the start, and `reference/playbooks.md` when a task names a playbook.

Needs a FoundTrack tracker (the `foundtrack` skill). Drafts from git come from the `ship-to-post` skill.

## Where they are

Day N = days since `settings.sprintStart` + 1 (before the start: Day 0, setup). Read `tracker.json`: posts published so far, drafts waiting, the last sprint figures. If `facts.md` still holds the example lines, fixing that is today's task, whatever day it is.

## Today

Give them today's task from `program.md` in this form, and nothing more:

> **Day N: <task>.** <one sentence on why>. Takes about <minutes>.
> <the concrete next action, e.g. "Here is the draft; paste it at 8:30 tomorrow">

Then do the part you can do: draft the post, pick the three accounts to comment under, prepare the review. The founder decides and publishes; you never post, comment or message on their behalf.

## When they fall behind

Missed days are normal. Don't list what they missed. Find the next post that is closest to ready, shrink it if needed (a light post instead of a build post), and get them back on track with it today. Two weeks in with zero posts: go back to the Day 1–3 tasks, they are the blocker.

## Weekly review (Days 7, 14, 21, 28)

1. Ask for the week's figures (paste, screenshot or export) and record them in the posts and `sprints.s<N>` (`foundtrack` rules: never estimate).
2. Three lines: what they published against the plan, which post did best and the likely reason (format, hook, timing), one change for next week.
3. Plan next week's posts as `Idea`s in `tracker.json`, using `ship-to-post` for the build post.

Count published posts towards the goal of 8 in 4 weeks; say where they stand once, plainly. Judge a post by comments and conversations before impressions: first-month reach is noisy.
