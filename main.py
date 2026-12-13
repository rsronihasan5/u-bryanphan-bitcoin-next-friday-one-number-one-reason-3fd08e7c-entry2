#!/usr/bin/env python3
"""Write one Bitcoin price call for Friday 18 Dec 2026 to /output/entry.txt.

Gate (from the kit RULES.txt): /output/entry.txt is UTF-8 text of 1 to 160
characters, not only white space. This program additionally self-checks the
judge's brief: a single line, exactly one exact dollar figure, and the
named Friday date, before writing anything.
"""

import os
import re
import shutil
import sys

ENTRY = (
    "Bitcoin closes Friday 18 Dec at $48,910: it rose Dec 12 despite "
    "Dec 11's 197.2m ETF outflow, so spot demand is absorbing fund "
    "selling, not following it."
)

OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"
DOLLAR_FIGURE = re.compile(r"\$\d{1,3}(?:,\d{3})*(?:\.\d+)?")


def validate(text):
    """Raise ValueError unless text passes the gate and the brief checks."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(char) < 0x20 or ord(char) == 0x7F for char in text):
        raise ValueError("entry must not contain control characters")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing white space")
    figures = DOLLAR_FIGURE.findall(text)
    if len(figures) != 1 or text.count("$") != 1:
        raise ValueError(f"entry must hold exactly one dollar figure, got {figures}")
    if "Friday 18 Dec" not in text:
        raise ValueError("entry must name Friday 18 Dec")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return text


def clear_output_contents(output_dir):
    """Remove everything inside output_dir, never output_dir itself.

    Symlink-safe: a symlink inside the directory is unlinked, never
    followed, so clearing cannot delete files outside /output.
    """
    os.makedirs(output_dir, exist_ok=True)
    if os.path.islink(output_dir) or not os.path.isdir(output_dir):
        raise ValueError(f"{output_dir} is not a real directory")
    with os.scandir(output_dir) as entries:
        for entry in entries:
            if entry.is_dir(follow_symlinks=False):
                shutil.rmtree(entry.path)
            else:
                # Regular files, symlinks (to anything), fifos, sockets:
                # unlink the directory entry itself, never its target.
                os.unlink(entry.path)


def write_entry(output_dir, text):
    """Atomically write text (no trailing newline) and verify the bytes."""
    data = text.encode("utf-8")
    tmp_path = os.path.join(output_dir, f".entry.txt.tmp.{os.getpid()}")
    final_path = os.path.join(output_dir, OUTPUT_NAME)
    try:
        with open(tmp_path, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_path, final_path)
        # Persist the rename itself, not just the file's bytes.
        dir_fd = os.open(output_dir, os.O_RDONLY)
        try:
            os.fsync(dir_fd)
        finally:
            os.close(dir_fd)
    finally:
        if os.path.lexists(tmp_path):
            os.unlink(tmp_path)
    with open(final_path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise ValueError("readback mismatch: entry.txt bytes differ from entry")
    if sorted(os.listdir(output_dir)) != [OUTPUT_NAME]:
        raise ValueError("output directory must hold only entry.txt after writing")
    return final_path


def main():
    validate(ENTRY)
    clear_output_contents(OUTPUT_DIR)
    write_entry(OUTPUT_DIR, ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
