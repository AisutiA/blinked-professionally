"""Write the blinked-professionally excuse to the required text path."""

from pathlib import Path

line = "Boss, sorry—I woke at seven, blinked professionally, and opened my eyes at nine to my alarm applauding itself."
output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(line, encoding="utf-8")
