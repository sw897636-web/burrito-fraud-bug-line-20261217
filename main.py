import os
from pathlib import Path

# One bug-report subject line: the reporter caused the freeze and never
# notices, with the self-own landing in the final four words.
LINE = "Bank froze my card over the 2 a.m. burrito I reported as fraud"
assert 1 <= len(LINE) <= 200

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
