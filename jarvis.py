#!/usr/bin/env python3
"""A lightweight terminal AI assistant inspired by JARVIS."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import random
import textwrap
from dataclasses import dataclass, field
from pathlib import Path


WAKE_WORDS = {"jarvis", "hey jarvis", "ok jarvis"}


@dataclass
class Jarvis:
    """Small local assistant with personality and helpful utilities."""

    name: str = "JARVIS"
    memory_path: Path = field(default_factory=lambda: Path("jarvis_memory.json"))

    def __post_init__(self) -> None:
        self.memory = self._load_memory()

    def _load_memory(self) -> dict:
        if self.memory_path.exists():
            try:
                return json.loads(self.memory_path.read_text())
            except json.JSONDecodeError:
                return {"notes": [], "user_name": None}
        return {"notes": [], "user_name": None}

    def _save_memory(self) -> None:
        self.memory_path.write_text(json.dumps(self.memory, indent=2))

    def reply(self, user_input: str) -> str:
        text = user_input.strip()
        lowered = text.lower()

        if not text:
            return "Awaiting your command, sir."

        if lowered in {"exit", "quit", "shutdown"}:
            return "Powering down. Until next time."

        if lowered.startswith("my name is "):
            name = text[11:].strip().title()
            self.memory["user_name"] = name
            self._save_memory()
            return f"A pleasure, {name}. I will remember that."

        if "what is my name" in lowered or "who am i" in lowered:
            name = self.memory.get("user_name")
            if name:
                return f"You are {name}, of course."
            return "I do not yet know your name. You can tell me by saying: my name is ..."

        if lowered.startswith("remember "):
            note = text[9:].strip()
            if not note:
                return "What would you like me to remember?"
            self.memory["notes"].append(note)
            self._save_memory()
            return f"Stored in memory: {note}"

        if "what do you remember" in lowered or "show notes" in lowered:
            notes = self.memory.get("notes", [])
            if not notes:
                return "Your memory bank is currently empty."
            listed = "\n".join(f"{i + 1}. {item}" for i, item in enumerate(notes))
            return f"Here is what I remember:\n{listed}"

        if "time" in lowered:
            now = dt.datetime.now().strftime("%I:%M %p")
            return f"It is currently {now}."

        if "date" in lowered:
            today = dt.date.today().strftime("%A, %B %d, %Y")
            return f"Today is {today}."

        if "joke" in lowered:
            return random.choice(
                [
                    "Why do programmers prefer dark mode? Because light attracts bugs.",
                    "I would tell you a UDP joke, but you might not get it.",
                    "I tried to become a chef, but I kept overfitting the recipe.",
                ]
            )

        if lowered in WAKE_WORDS or "hello" in lowered or "hi" in lowered:
            return self._greeting()

        if "help" in lowered:
            return self.help_text()

        return (
            "I can handle quick utilities (time, date, notes, identity, jokes). "
            "Say 'help' for commands."
        )

    def _greeting(self) -> str:
        name = self.memory.get("user_name")
        if name:
            return f"Good to see you again, {name}. How may I assist?"
        return "Hello. I am JARVIS, your personal assistant."

    def help_text(self) -> str:
        return textwrap.dedent(
            """
            Available commands:
              - my name is <name>
              - what is my name
              - remember <note>
              - what do you remember
              - time
              - date
              - joke
              - help
              - exit
            """
        ).strip()


def run_cli() -> None:
    parser = argparse.ArgumentParser(description="Terminal JARVIS assistant")
    parser.add_argument(
        "--once",
        metavar="MESSAGE",
        help="Send one message and print the assistant's reply.",
    )
    parser.add_argument(
        "--memory-file",
        default=os.environ.get("JARVIS_MEMORY", "jarvis_memory.json"),
        help="Path to the assistant memory file.",
    )
    args = parser.parse_args()

    assistant = Jarvis(memory_path=Path(args.memory_file))

    if args.once is not None:
        print(assistant.reply(args.once))
        return

    print("JARVIS online. Type 'help' to view commands. 'exit' to quit.")
    while True:
        try:
            user_input = input("You> ")
        except (EOFError, KeyboardInterrupt):
            print("\nPowering down. Until next time.")
            break

        response = assistant.reply(user_input)
        print(f"JARVIS> {response}")
        if user_input.strip().lower() in {"exit", "quit", "shutdown"}:
            break


if __name__ == "__main__":
    run_cli()
