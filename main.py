"""The Funniest Lazy One-Liner — entry by kiko719.

The laziest move of all: delegate today's work to tomorrow, and
tomorrow delegates it straight back — with interest. The loop never
ends, and neither does the nap.

Prints the line to stdout and writes it to entry.txt (plus answer.txt)
in the output directory (MAKEFUN_OUTPUT_DIR, or /output when unset).
Stdlib only, deterministic, exit 0.
"""

import os
import sys

LINE = (
    "I delegated today's work to tomorrow, but tomorrow delegated "
    "it straight back to me \u2014 with interest."
)


def write_outputs(out_dir: str, text: str) -> None:
    """Write the line to entry.txt and answer.txt in out_dir."""
    os.makedirs(out_dir, exist_ok=True)
    for name in ("entry.txt", "answer.txt"):
        with open(os.path.join(out_dir, name), "w", encoding="utf-8") as fh:
            fh.write(text)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    text = LINE + "\n"
    write_outputs(out_dir, text)
    sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
