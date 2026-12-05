import os

ENTRY = "Candle, $3 \u2014 the sun's light takes eight minutes to get here, so when it finally goes dark, this little flame is the only light that takes orders from you."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
