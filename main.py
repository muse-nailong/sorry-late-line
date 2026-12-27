import os

ENTRY = "Sorry I'm late — I read your message, composed twelve perfect replies in my head, and sent none of them like a professional."

assert len(ENTRY) <= 160
assert "\n" not in ENTRY

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

print(ENTRY)
