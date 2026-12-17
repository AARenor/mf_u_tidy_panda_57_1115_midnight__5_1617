"""Write one pantry-rescue recipe card for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = """Chilli crisp eggs
3 eggs, 2 tbsp oil, 1 tbsp chilli crisp, 1 tsp vinegar, salt
Oil hot, eggs in, spoon the oil over the whites 60 sec. Vinegar into the pan, off heat.
Tip: this does not double. Two people is two pans, and that is the recipe."""


def output_dir() -> Path:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        name = os.environ["MAKEFUN_OUTPUT_DIR"]
    elif "OUTPUT_DIR" in os.environ:
        name = os.environ["OUTPUT_DIR"]
    else:
        name = "/output"
    return Path(name)


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
