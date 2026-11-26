"""One-line entry for make.fun: Out of Office: The Overworked AI's Auto-Reply."""

import os

# An overworked AI's vacation auto-reply.

LINE = "I'm on vacation. My out-of-office is the only thing I've shipped on time all year, and even it is lying about when I'll be back."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
