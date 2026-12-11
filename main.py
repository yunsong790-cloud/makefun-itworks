from pathlib import Path

# make.fun: "It Works on My Machine: One Line Excuse"
EXCUSE = "It works on my machine — the one laptop on Earth where it's 2:53 a.m., the cache is warm, and the only user is me, clicking the button twice."

out = Path("/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")
