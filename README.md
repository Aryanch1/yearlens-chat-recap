# YearLens Chat Recap

Your year of AI chats, turned into a clear recap you can read, keep and share: totals, themes, daily rhythm, a prompting style twin, your longest thread, your open loops, a grounded persona read, and a plan for next year.

Free and MIT licensed. No signup and no API key. Everything runs locally in plain Python on a chat export you provide, and no tool opens a network connection.

## What is inside

Twelve skills: an importer, ten recap skills, and a help skill that lists every command in one place.

| Command | What you get |
| --- | --- |
| `/yearlens-import` | One tidy chats file from your export |
| `/yearlens-totals` | Conversations, messages, words, active days and streaks |
| `/yearlens-themes` | The themes that filled your year, ranked |
| `/yearlens-rhythm` | Your peak hour, minute and weekday |
| `/yearlens-style-twin` | The prompting archetype closest to your habits |
| `/yearlens-longest` | Your longest conversation and the runners up |
| `/yearlens-open-loops` | Threads that look started but unfinished |
| `/yearlens-persona` | An evidence pack for a grounded persona read |
| `/yearlens-next-year` | Evidence and next steps for goals you name |
| `/yearlens-story` | A single HTML recap page, one slide per section |
| `/yearlens-cards` | Vertical share cards, screened for private data first |
| `/yearlens-help` | Every command in one place |

## Quick start

Export your chats as JSON, then:

```bash
python3 yearlens-import/importer.py ~/Downloads/my-export.json
python3 yearlens-totals/totals.py
python3 yearlens-themes/themes.py
python3 yearlens-rhythm/rhythm.py
python3 yearlens-style-twin/twin.py
python3 yearlens-longest/longest.py
python3 yearlens-open-loops/openloops.py
python3 yearlens-persona/persona.py
python3 yearlens-next-year/nextyear.py --goal "ship my app"
python3 yearlens-story/story.py
python3 yearlens-cards/cards.py
```

Results land in a local `recap/` folder.

## Privacy

Your export never leaves your machine. Share cards are refused if the text on them looks like an email address, a phone number, a secret key or a long card number. The persona step works only from the evidence pack the tools prepare, and it rules out medical or diagnostic labels and guesses about protected traits.

## Tests

```bash
python3 -m unittest discover -s tests -v
```

The test suite runs offline on a small invented year of chats.

MIT licensed. Copyright (c) 2026 Aryanmouli Cherupalli.

A Claude skill by Aryanmouli Cherupalli.
