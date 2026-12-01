"""One-Line Language Roast (make.fun bounty u-kiencx-one-line-language-roast-2f3f1500).

Writes a single roast line (max 160 characters) to entry.txt.

Pure standard library, deterministic, no network, no randomness.
"""

import os

ROAST = (
    "Go's error handling is just writing `if err != nil` "
    "until your fingers file a union complaint."
)

MAX_CHARS = 160


def validate(line):
    """Check one roast line against the bounty gate (1-160 chars)."""
    if "\n" in line or "\r" in line:
        raise ValueError("roast must be a single line")
    if not line.strip():
        raise ValueError("roast must not be only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "roast is %d characters, over the %d limit" % (len(line), MAX_CHARS)
        )
    return line


def main():
    """Write the roast line to entry.txt and validate it."""
    line = validate(ROAST.strip())

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    candidates = []
    if output_dir:
        candidates.append(output_dir)
    candidates.append("/output")
    candidates.append("out")

    last_error = None
    for directory in candidates:
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(line + "\n")
            print(line)
            print("wrote %d characters to %s" % (len(line), path))
            return
        except OSError as exc:  # pragma: no cover - fallback path
            last_error = exc
    raise OSError("could not write entry.txt: %s" % last_error)


if __name__ == "__main__":
    main()
