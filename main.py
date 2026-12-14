import os

ENTRY = "I force-pushed to main because the tests passed in my head, and honestly, Friday-you was going to break it anyway."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
print(ENTRY)
