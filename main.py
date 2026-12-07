"""Best One-Line Roast of AI Agents — entrypoint.

Reads the single-line roast from text.txt next to this script and writes it
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR when set).
"""

import os
import shutil
import sys


def resolve_output_dir():
    """Resolve the output directory: MAKEFUN_OUTPUT_DIR, then /output, then the
    directory containing this script."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return os.path.dirname(os.path.abspath(__file__))


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "text.txt")
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")

    with open(src, "rb") as f:
        data = f.read()

    # Validate the entry: UTF-8 text of 1 to 160 characters, not only whitespace.
    # The trailing newline is not part of the entry, so strip it before measuring.
    text = data.decode("utf-8")
    if not text.strip():
        raise SystemExit("entry.txt must not be only whitespace")
    if not 1 <= len(text.rstrip("\n")) <= 160:
        raise SystemExit("entry must be 1 to 160 characters")

    if os.path.abspath(src) == os.path.abspath(dst):
        return 0

    with open(dst, "wb") as f:
        f.write(data)

    # Verify the copy landed byte-identical.
    with open(dst, "rb") as f:
        if f.read() != data:
            raise SystemExit("entry.txt copy verification failed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
