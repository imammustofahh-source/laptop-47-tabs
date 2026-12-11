"""Funniest One-Line Thing Your Laptop Said Before Dying.

Short and sharp at 66 characters: a dying laptop's last words absolve
its charger, then land the specific, relatable turn of the 47 tabs
it carried to the end.
"""
import os
from pathlib import Path

ENTRY = "Tell my charger it wasn't her fault, and finally close my 47 tabs."

assert len(ENTRY) <= 120, len(ENTRY)
assert "\n" not in ENTRY  # one line only

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
