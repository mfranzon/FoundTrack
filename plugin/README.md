# FoundTrack

Turn what you ship into LinkedIn posts, from Claude Code. FoundTrack drafts posts from your git history, keeps your posting plan in one JSON file with a local dashboard, coaches you through your first 30 days, and holds every draft to a facts file so nothing you post contradicts what's true.

![FoundTrack dashboard](../docs/dashboard.png)

It comes with three skills:

- **foundtrack**: the tracker, dashboard and facts file.
- **ship-to-post**: reads your commits, PRs and releases and drafts posts from them.
- **first-sprint**: a 30-day programme, one small task a day, with a weekly review.

Everything runs on your machine. Nothing is sent to LinkedIn: you publish posts yourself.

## Install

In Claude Code:

```
/plugin marketplace add mfranzon/FoundTrack
/plugin install foundtrack@foundtrack
```

Or from a local clone:

```sh
claude --plugin-dir /path/to/FoundTrack/plugin
```

Needs Python 3.8+ (standard library only) for the dashboard server.

## Set up a tracker

In the project you want to post about, ask Claude:

> Set up FoundTrack in this repo

Claude asks for a folder (default `./foundtrack`), when Sprint 1 starts, the sprint length, and one sentence each on what the product is, who it's for and how often you want to post. It then creates:

```
foundtrack/
├── index.html      # the dashboard
├── serve.py        # local server and validator
├── tracker.json    # your plan: posts, sprints, settings (commit this)
└── facts.md        # the only source of numbers and claims for posts (commit this)
```

Add `tracker.json.bak` to `.gitignore`; the server writes it as a backup on every save.

## Fill in `facts.md`

Drafts only use numbers and claims written here. One fact per line, with the date you checked it and its source:

```md
## Numbers

- 2027-01-15 · Active users: 412 (source: analytics dashboard)

## Not public

- Customer names without permission, revenue, funding talks
```

If a number isn't in `facts.md`, Claude writes the line without it rather than guessing. Anything under **Not public** never appears in a post.

## Use it

Ask Claude in plain words. Some examples:

| You say | What happens |
|---|---|
| "What can I post from this week?" | Reads your git history, proposes up to three posts, drafts the ones you pick |
| "Draft a post from the v0.2.0 release" | Drafts from everything since that tag |
| "What's my task today?" | Gives you today's step in the 30-day programme |
| "Do my weekly review" | Reviews the week's posts and figures, plans the next |
| "Open the FoundTrack dashboard" | Starts the server and gives you http://127.0.0.1:8765 |
| "Plan a post about the new export feature for Thursday" | Adds an `Idea` to `tracker.json` |
| "Draft the copy for Thursday's post" | Writes the copy, moves it to `Draft` |
| "I published it: 3,200 impressions, 41 reactions, 9 comments" | Marks it `Published` and records the stats |
| "Here's my LinkedIn analytics export, close Sprint 2" | Fills the sprint's figures from the file |

![Scrolling through the dashboard: editorial calendar, results and sprint tracker](../docs/tour.gif)

*Demo data for a made-up product.*

The dashboard and the file stay in sync: edits on the page save to `tracker.json`, and edits Claude makes to the file show up when you return to the tab.

## Without Claude

From the tracker folder:

```sh
python3 serve.py              # dashboard on http://127.0.0.1:8765
python3 serve.py --port 8766  # if 8765 is taken
python3 serve.py --check      # validate tracker.json; prints OK when valid
```

To see the git digest that drafts are written from, run this in your product's repository:

```sh
python3 /path/to/FoundTrack/plugin/skills/ship-to-post/scripts/harvest.py --since "7 days ago"
python3 .../harvest.py --since-ref v0.2.0   # everything after a tag
```

Opening `index.html` directly as a file won't work: the page needs the server to load and save data.

The full data format is in [`skills/foundtrack/reference/schema.md`](skills/foundtrack/reference/schema.md).

## Licence

MIT. See [LICENSE](LICENSE).
