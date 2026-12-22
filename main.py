"""Your Fridge Writes Your Dating Profile — one line to /output/entry.txt."""
import os

LINE = (
    "Looking for someone who'll finish what they start: currently holding "
    "three mustards, one heroic pickle, and a mystery tub from March. "
    "Bring Tupperware."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
