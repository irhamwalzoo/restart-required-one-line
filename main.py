import os

os.makedirs("/output", exist_ok=True)

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("Restart required: the update installed, your unsaved courage did not.")
