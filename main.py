#!/usr/bin/env python3
"""Write the one-line 3-ingredient recipe entry."""

import os
from pathlib import Path

ENTRY = (
    "Dried spaghetti, eggs, Parmesan: whisk yolks and cheese, toss steaming "
    "pasta off-heat with starchy water until silky and glossy, rest one "
    "minute, twirl high."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(f"Entry must be 1..160 characters, got {len(ENTRY)}")
    if "\n" in ENTRY:
        raise ValueError("Entry must be exactly one line")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY, encoding="utf-8")

    written = output_path.read_text(encoding="utf-8")
    if written != ENTRY:
        raise RuntimeError("Round-trip verification failed")
    if written.endswith("\n"):
        raise RuntimeError("Entry must not have a trailing newline")

    print(f"Wrote {len(ENTRY)} characters to {output_path}")


if __name__ == "__main__":
    main()
