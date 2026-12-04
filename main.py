"""Planet Earth v2.0 patch-note entry.

Writes one deadpan changelog line to /output/entry.txt.
"""

import os

NOTE = (
    "Fixed: oceans now load at 100% instead of buffering at the shoreline. "
    "Known issue: users keep raising the thermostat and filing it as weather."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(NOTE + "\n")


if __name__ == "__main__":
    main()
