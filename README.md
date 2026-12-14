# FoundTrack

**You ship every week. You post never.** FoundTrack turns what a technical founder ships into LinkedIn posts, keeps them to a weekly sprint, and holds every draft to their git history and a facts file. It runs in Claude Code, locally. Open source, MIT.

![FoundTrack dashboard: followers, impressions, upcoming posts and a timeline of build and light posts](docs/dashboard.png)

**Using it?** Read [`plugin/README.md`](plugin/README.md): install, setup and everyday use.

## What's here

| Path | What it is |
|---|---|
| `plugin/` | The **foundtrack** Claude Code plugin: dashboard and tracker (`foundtrack`), git history → drafts (`ship-to-post`), 30-day programme (`first-sprint`). |
| `.claude-plugin/marketplace.json` | Marketplace listing the plugin. |

## Try it locally

```sh
claude --plugin-dir ./plugin
```

Then ask Claude: "Set up FoundTrack in this repo", "What can I post from this week?", "What's my task today?".

![Scrolling through the dashboard: editorial calendar, results and sprint tracker](docs/tour.gif)

*Demo data for a made-up company.*

Without Claude:

```sh
python3 serve.py            # in a tracker folder: dashboard on http://127.0.0.1:8765
python3 serve.py --check    # validate tracker.json
python3 plugin/skills/ship-to-post/scripts/harvest.py --since "7 days ago"   # git digest
```

Python 3.8+, standard library only.
