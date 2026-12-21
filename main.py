#!/usr/bin/env python3
"""Write the one-line snooze excuse entry to entry.txt.

The entry is a fixed, deterministic line chosen by the blind tournament
recorded in TOURNAMENT.md. It is validated against the bounty gate
(UTF-8 text, 1-200 characters, not only whitespace) and against the
judge brief's shape (one short sentence asking an alarm for five more
minutes), then written atomically so a reader never sees a partial file.
"""

import os
import tempfile
from pathlib import Path

ENTRY = (
    "Five more minutes, please — whoever set you last night was an "
    "optimistic stranger, and I don't take orders from strangers."
)

MAX_CHARS = 200
SENTENCE_ENDINGS = ".!?"


def validate(entry: str) -> None:
    """Fail loudly if the entry would not pass the gate or the brief."""
    if not entry or not entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if any(ord(char) < 0x20 or ord(char) == 0x7F for char in entry):
        raise ValueError("entry must be a single line with no control characters")
    if len(entry) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters; limit is {MAX_CHARS}"
        )
    # One sentence: exactly one sentence-ending mark, and it ends the line.
    endings = [char for char in entry if char in SENTENCE_ENDINGS]
    if len(endings) != 1 or entry[-1] not in SENTENCE_ENDINGS:
        raise ValueError("entry must be a single sentence ending in . ! or ?")
    entry.encode("utf-8")  # must be encodable as UTF-8


def output_directory() -> Path:
    """OUTPUT_DIR wins, then MAKEFUN_OUTPUT_DIR, else /output."""
    configured = os.environ.get("OUTPUT_DIR") or os.environ.get(
        "MAKEFUN_OUTPUT_DIR"
    )
    return Path(configured) if configured else Path("/output")


def write_atomically(directory: Path, entry: str) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    destination = directory / "entry.txt"
    data = entry.encode("utf-8")

    # Unique temp file in the same directory, so os.replace is atomic
    # (same filesystem) and concurrent runs cannot collide.
    fd, temp_name = tempfile.mkstemp(
        dir=directory, prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        # Set the final mode before the rename, so entry.txt is never
        # visible with the temp file's restrictive default permissions.
        os.chmod(temp_name, 0o644)
        os.replace(temp_name, destination)
    except BaseException:
        # Never leave a stray temp file behind on failure.
        try:
            os.unlink(temp_name)
        except FileNotFoundError:
            pass
        raise

    # Flush the directory entry too, so the rename itself is durable.
    dir_fd = os.open(directory, os.O_RDONLY)
    try:
        os.fsync(dir_fd)
    finally:
        os.close(dir_fd)
    return destination


def main() -> None:
    validate(ENTRY)
    write_atomically(output_directory(), ENTRY)


if __name__ == "__main__":
    main()
