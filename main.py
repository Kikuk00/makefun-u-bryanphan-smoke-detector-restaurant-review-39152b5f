import os

LINE = (
    "★★☆☆☆ I screamed for six minutes while you waved a dish towel "
    "at me like I was the problem. Your 'blackened' chicken was "
    "cremated — I've seen house fires with better plating."
)

assert 1 <= len(LINE) <= 180, len(LINE)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
