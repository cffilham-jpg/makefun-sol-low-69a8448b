"""Write the $57.42 SOL call anchored to the $58.68 low and December 6 shelf."""

import os
from pathlib import Path
import tempfile


ENTRY = "$57.42 — SOL's $58.68 intraday low cracks, stops under $58.50 flush into the $56.49 Dec 6 shelf."


def output_directory() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured is not None:
        directory = Path(configured)
        directory.mkdir(parents=True, exist_ok=True)
        return directory

    for directory in (Path("/output"), Path("out")):
        try:
            directory.mkdir(parents=True, exist_ok=True)
            with tempfile.TemporaryFile(dir=directory):
                pass
            return directory
        except OSError:
            continue
    return Path(tempfile.mkdtemp(prefix="makefun-sol-low-"))


def main() -> None:
    if not ENTRY.strip() or len(ENTRY.splitlines()) != 1 or len(ENTRY) > 180:
        raise ValueError("Entry must be non-blank, single-line, and at most 180 characters")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("Entry cannot contain a newline")
    destination = output_directory() / "entry.txt"
    destination.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
