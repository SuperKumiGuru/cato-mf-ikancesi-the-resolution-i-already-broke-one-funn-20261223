# Entry: resolves to quit takeout but breaks it immediately with a $300 churbo gun and DoorDash dessert.
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

os.makedirs("/output", exist_ok=True)

# Resolution: stop ordering takeout. Broken by: buying a gimmick gadget and double-breaking it immediately.
line = ("Resolved to quit takeout in January; by Tuesday a $300 churbo gun was on my counter "
        "and I'd ordered cheesecake from DoorDash.")

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
