"""Write the pettiest line a program ever delivered to /output/entry.txt."""

import os

LINE = "I gave the app one star; it asked if I was sure I wanted to be that negative, then changed my rating to five and thanked me."

os.makedirs("/output", exist_ok=True)

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
