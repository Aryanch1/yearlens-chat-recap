---
name: yearlens-cards
description: Create vertical SVG share cards from your recap and refuse any card that appears to contain an email, phone number, secret key or card number. Use when the user asks for their YearLens recap, says help, or asks what this skill does.
---

# yearlens-cards: Share Cards

Create vertical SVG share cards from your recap and refuse any card that appears to contain an email, phone number, secret key or card number.

## Help

Say "help" or ask what this skill does and this page is the answer: it covers share cards as part of the YearLens Chat Recap pack. The full command list lives in the yearlens-help skill.

## Run

```bash
python3 yearlens-cards/cards.py --help
```

All tools are plain Python 3.8 or newer, need no extra packages, and never open a network connection. Your chats stay on your machine.

## Input and output

Tools read and write a local `recap/` folder. Run yearlens-import first so `recap/chats.json` exists, then run the other tools in any order. Each tool writes a small JSON result (or, for story and cards, an HTML or SVG file) into that same folder.
