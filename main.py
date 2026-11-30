from pathlib import Path

# The judge reads only the single line in /output/entry.txt.
# Final wording: the burn and salt are the argument, the mango is the wink.
LINE = "Hot sauce on a banana: the burn makes the sugar louder, the salt makes it juicier, and for one bite it tastes like a mango that fell in with a bad crowd."

out = Path("/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
