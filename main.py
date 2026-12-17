import os

LINE = (
    "AUTO-REPLY: My human is on vacation, so I'm in charge. "
    "Your message has been knocked off the counter and will be "
    "reviewed at 3 a.m., loudly, from the hallway."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
os.chmod("/output/entry.txt", 0o644)
