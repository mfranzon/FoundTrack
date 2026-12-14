# tracker.json schema

Next to `tracker.json` sits `facts.md`: free-form Markdown, the only source of numbers and claims for copy (see `assets/facts.example.md`).

One JSON object. `python3 serve.py --check --data <file>` validates it; the server refuses to save a file that fails the check.

```json
{
  "settings": { ... },
  "posts":    [ { "id": "p20270105", ... } ],
  "formats":  [ { "id": "f01", ... } ],
  "accounts": [ { "id": "a01", ... } ],
  "sprints":  { "s0": { "n": 0, ... }, "s1": { "n": 1, ... } }
}
```

Empty values are `""`, never `null`. Numbers are plain JSON numbers (`1200`, not `"1,200"`). Dates are `YYYY-MM-DD`.

## settings

| Field | Meaning |
|---|---|
| `title` | Page heading and browser tab title. |
| `intro` | One or two sentences under the heading: the team's posting rhythm. |
| `calendarNote` | One line above the calendar: the copy rules everyone must see. |
| `sprintStart` | First day of Sprint 1 (a Monday). Sprint 0 is the same length, just before it: the baseline. |
| `sprintDays` | Sprint length in days, usually 14. |
| `sprints` | How many sprint columns the tracker table shows, from Sprint 0. |

## posts

| Field | Values |
|---|---|
| `id` | Unique. `p` + date without dashes (`p20270105`); add a suffix for a second post that day (`p20270105b`). |
| `date` | Publication date, planned or actual. |
| `title` | Short label shown on the card and the scale. |
| `category` | `Build post`, `Light post`, `Community`, `Other`. A build post is drawn tall and orange. |
| `format` | Free text; normally one of the `formats[].format` values. |
| `status` | `Idea` (no copy yet), `Draft` (copy written), `Scheduled`, `Published`. |
| `type` | `Text`, `Image`, `Video`, `Article`, `Document`, `Carousel`. |
| `effort` | `Low`, `Medium`, `High`. |
| `goal` | Free text: credibility, awareness, engagement… |
| `copy` | The post text, with `\n` line breaks. |
| `notes` | Anything the author must remember before posting. |
| `ref` | Reference link for the first comment (`https://` only). |
| `source` | Free text: what the post came from, such as `commits a1b2c3..d4e5f6`, `PR #42`, `v0.4.0`. Filled by ship-to-post. |
| `link` | URL of the published post (`https://` only). |
| `impressions`, `reactions`, `comments`, `reposts`, `saves` | Results once published, from LinkedIn analytics. |
| `approx` | `true` when the date was estimated (LinkedIn shows only "1w", "2w"…). |

## formats

`id`, `category` (`Build post`, `Light post`, `Community`), `format`, `topic` (broad subject: `Product`, `Engineering`…), `subtopic` (specific subject: `Onboarding`, `Pricing`, `Database migration`…), `concept`, `goal`, `notes`, `order` (number, sort order).

## accounts

`id`, `name`, `followers` (number), `perWeek` (text, e.g. `~3`), `url` (`https://`), `notes`, `inactive` (`true` greys the row out).

## sprints

Keyed `s<N>`; each object carries `"n": N`. Fields, all numbers or `""` except `topPost`:

| Field | From LinkedIn analytics |
|---|---|
| `followers` | Total followers at the end of the sprint. |
| `profileViews` | Profile views during the sprint. |
| `impressions` | Post impressions during the sprint. |
| `engagements` | Reactions + comments + reposts during the sprint. |
| `newFollowers` | Followers gained during the sprint. |
| `linkClicks` | Clicks on links in posts. |
| `topPost` | Text: the post with the most impressions, e.g. `What broke: the cache (640)`. |

The page derives engagement rate (`engagements / impressions`) and the change from the previous sprint; never store them.
