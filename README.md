# JARVIS-style AI Assistant

A lightweight terminal assistant inspired by JARVIS.

## Features

- Friendly assistant personality
- Remembers your name
- Stores and recalls notes
- Quick utility commands (time, date, joke)
- Interactive mode and one-shot mode

## Run

```bash
python3 jarvis.py
```

Single command:

```bash
python3 jarvis.py --once "hello jarvis"
```

## Commands

- `my name is <name>`
- `what is my name`
- `remember <note>`
- `what do you remember`
- `time`
- `date`
- `joke`
- `help`
- `exit`

## Tests

```bash
python3 -m pytest -q
```
