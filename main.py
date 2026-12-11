import os

# entry for make.fun revised after reading it back
ENTRY = 'It works on my machine — this machine has never met a user, never seen production, and is, technically, a museum of good intentions.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
