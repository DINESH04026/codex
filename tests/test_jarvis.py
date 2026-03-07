from pathlib import Path

from jarvis import Jarvis


def test_name_memory(tmp_path: Path):
    memory_file = tmp_path / "memory.json"
    bot = Jarvis(memory_path=memory_file)

    response = bot.reply("my name is tony")
    assert "Tony" in response
    assert bot.reply("what is my name") == "You are Tony, of course."


def test_note_memory(tmp_path: Path):
    memory_file = tmp_path / "memory.json"
    bot = Jarvis(memory_path=memory_file)

    bot.reply("remember Build the suit")
    response = bot.reply("what do you remember")
    assert "Build the suit" in response


def test_help_and_unknown(tmp_path: Path):
    memory_file = tmp_path / "memory.json"
    bot = Jarvis(memory_path=memory_file)

    help_response = bot.reply("help")
    assert "Available commands" in help_response

    unknown = bot.reply("launch orbital platform")
    assert "Say 'help'" in unknown
