"""Your fridge writes your dating profile, in one line.

Construction: the fridge inventories its owner the way only an
appliance can — three mustards, one optimistic wilted spinach — then
turns the mystery leftovers into the dating call to action, so the
punchline is both specific to a fridge and a real profile trope.
"""

import os

LIMIT = 200

ENTRY = (
    "Single, keeps three mustards and one wilted spinach for optimism; "
    "swipe right if you'll eat the mystery leftovers before they unionize."
)


def entry_path():
    """Choose $MAKEFUN_OUTPUT_DIR, else /output, else the cwd."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return os.path.join(override, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return "./entry.txt"


def main():
    assert 1 <= len(ENTRY) + 1 <= LIMIT, f"{len(ENTRY) + 1} chars, limit {LIMIT}"
    assert "\n" not in ENTRY
    path = entry_path()
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
