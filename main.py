"""One-line recipe for the perfect grilled cheese."""

import os

ENTRY = "Mayo edge-to-edge on two sourdough slices, grated sharp cheddar and Gruyere with Dijon inside, cook low, covered, 3 min per side till mahogany and molten, then rest 1 min for the pull."


def main():
    assert ENTRY.strip()
    print(ENTRY)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
