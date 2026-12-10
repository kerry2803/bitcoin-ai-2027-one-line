import os

ENTRY = "I'd bet 60-40 that by Dec 2027 at least one agent platform makes AI agents stake bitcoin that gets slashed when they overspend — collateral, not a cap."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

# read-back guard: the file must hold exactly the entry, one line, 1-200 chars
with open("/output/entry.txt", encoding="utf-8") as f:
    back = f.read()
assert back == ENTRY and "\n" not in back and 1 <= len(back) <= 200
