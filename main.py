"""Entry runner for the "One Sentence, One Unpopular Truth" competition.

Reads the single-sentence entry from ``line.txt`` alongside this script and
writes an exact byte-for-byte copy to ``entry.txt`` inside ``MAKEFUN_OUTPUT_DIR``
(defaulting to ``/output``) with world-readable ``0644`` permissions.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the target output directory from the environment or default."""
    # Fall back to /output when MAKEFUN_OUTPUT_DIR is unset or empty.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy ``line.txt`` deterministically to ``entry.txt`` in the output dir."""
    # Anchor to main.py's directory because the grader runs from another cwd.
    source_path = Path(__file__).resolve().parent / "line.txt"
    entry_bytes = source_path.read_bytes()

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "entry.txt"
    output_path.write_bytes(entry_bytes)
    # Ensure the grader can read the output file regardless of process umask.
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
