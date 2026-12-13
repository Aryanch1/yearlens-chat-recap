---
name: yearlens-persona
description: Prepare an evidence pack from the numbers so a language model can write a grounded persona read: a type, habits and blind spots, each tied to evidence. Use when the user asks for their YearLens recap, says help, or asks what this skill does.
---

# yearlens-persona: Persona Read

Prepare an evidence pack from the numbers so a language model can write a grounded persona read: a type, habits and blind spots, each tied to evidence.

## Help

Say "help" or ask what this skill does and this page is the answer: it covers persona read as part of the YearLens Chat Recap pack. The full command list lives in the yearlens-help skill.

## Run

```bash
python3 yearlens-persona/persona.py --help
```

All tools are plain Python 3.8 or newer, need no extra packages, and never open a network connection. Your chats stay on your machine.

## Input and output

Tools read and write a local `recap/` folder. Run yearlens-import first so `recap/chats.json` exists, then run the other tools in any order. Each tool writes a small JSON result (or, for story and cards, an HTML or SVG file) into that same folder.
