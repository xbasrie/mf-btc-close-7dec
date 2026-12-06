import os

TEXT = "Bitcoin closes 7 December at $44,350: price is pinned under the $43,886 24-hour high with buyers absorbing every dip, so the daily close prints just above it."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
