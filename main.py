"""The snooze defence rests; the dreams got their extension."""
from pathlib import Path

line = (
    "I didn't snooze my alarm; I gave my dreams a nine-minute "
    "performance review and they begged for an extension."
)

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(line + "\n", encoding="utf-8")
