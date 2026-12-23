
from datetime import date
from pathlib import Path
import re

START_DATE = date(2026, 12, 21)
TODAY = date.today()

DAY_NUMBER = (TODAY - START_DATE).days + 1

if DAY_NUMBER < 1:
    raise SystemExit("Journey has not started yet.")

README = Path("README.md")
content = README.read_text(encoding="utf-8")

badge = (
    "![Days in Motion]"
    "(https://img.shields.io/badge/"
    f"DAYS_IN_MOTION-DAY_{DAY_NUMBER}-8A2BE2"
    "?style=flat-square)"
)

pattern = (
    r"(<!-- JOURNEY-COUNTER:START -->)"
    r".*?"
    r"(<!-- JOURNEY-COUNTER:END -->)"
)

updated, count = re.subn(
    pattern,
    lambda match: (
        match.group(1) + "\n" + badge + "\n" + match.group(2)
    ),
    content,
    flags=re.DOTALL,
)

if count != 1:
    raise SystemExit("Journey counter markers not found or duplicated.")

README.write_text(updated, encoding="utf-8")
print(f"Journey updated: DAY {DAY_NUMBER}")
