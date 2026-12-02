"""Write the entry's one-line horoscope for a programmer."""

import os

line = (
    "Mercury is in retrograde, but your bug is in production: "
    "today the stars align, the tests pass, and someone else gets paged."
)
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)
print(line)
