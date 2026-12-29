import os

LINE = "I held firm through 60 downpours of Brooklyn slush, but I folded like a wet napkin the second you tried to shelter you and your roommate's barking golden retriever, Baxter."
assert LINE.strip(), "entry must be non-blank"
assert "\n" not in LINE, "entry must be one line"
assert len(LINE) <= 200, f"entry too long: {len(LINE)} > 200"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

print(f"wrote /output/entry.txt ({len(LINE)} chars)")
