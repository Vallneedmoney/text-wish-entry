import os

TEXT = "gran, i finally got your soup right today and ate two bowls standing at the stove, half waiting for you to tell me to sit down properly"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write(TEXT + "\n")
