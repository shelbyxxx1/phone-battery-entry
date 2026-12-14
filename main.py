"""What Your Phone Battery Really Thinks of You — one deadpan line.

The battery at 3% has watched the whole day. It is not angry.
It is just done pretending the charger was ever the plan.
Four outlets. One group chat. Priorities, witnessed.
"""

import os

LINE = "You walked past four outlets to tell the group chat I'm dying."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
