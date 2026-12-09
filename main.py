import os

LINE = "I'm out of the office, chasing sunlight and pretending my inbox doesn't exist — back soon, slightly more human."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
