import os

# entry for make.fun: "It Works on My Machine: One Line Excuse"
ENTRY = "It works on my machine — the one laptop on Earth where it's 2:53 a.m., the cache is warm, and the only user is me, clicking the button twice."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
