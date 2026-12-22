import os

LINE = (
    "Three percent left: enough to say goodbye, "
    "not enough to survive your 47-minute voice note."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
