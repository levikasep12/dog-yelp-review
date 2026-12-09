"""A dog's one-line Yelp review: dropped cheese, rated by dog logic.

The dog rates the best restaurant in the house. The verdict runs on
smell and snacks, the five stars are the joke's frame, and the last
clause re-reads the whole review: the reviewer is already planning
tomorrow's reservation under the table.
"""

import os

ENTRY = (
    "★★★★★ Dropped cheese: fell from the sky, smelled like heaven, "
    "gone in one bite, and I will be under this table tomorrow in "
    "case the sky serves seconds."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
