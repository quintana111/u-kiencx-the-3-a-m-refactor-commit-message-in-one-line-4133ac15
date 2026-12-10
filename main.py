"""Write one 3 a.m. refactor commit message to /output/entry.txt.

Gate: the output is UTF-8 text, 1-160 characters, a single sentence
with no trailing newline. The program writes that fixed line to the
output path resolved in this order: MAKEFUN_OUTPUT_DIR env var,
OUTPUT_PATH env var, a directory/file argument, then the default
/output/entry.txt. Deterministic, standard library only, no clock,
randomness or network.
"""

import os
import sys

ENTRY = "Simplified the database schema at 3 a.m. by deleting the tables we never use; the app is faster now, and the backup was only a suggestion anyway."


def _script_path():
    try:
        return os.path.realpath(__file__)
    except NameError:
        return None


def resolve_output_path(argv):
    """Resolve the output file path from env, argv, then the default."""
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    if out_dir:
        return os.path.join(os.path.expanduser(out_dir), "entry.txt")
    out_path = (os.environ.get("OUTPUT_PATH") or "").strip()
    if out_path:
        return os.path.expanduser(out_path)
    script = _script_path()
    for arg in argv[1:]:
        if not arg:
            continue
        if script is not None and os.path.realpath(arg) == script:
            continue
        if os.path.isdir(arg):
            return os.path.join(arg, "entry.txt")
        return arg
    return os.path.join("/output", "entry.txt")


def main():
    if not ENTRY or ENTRY != ENTRY.strip() or "\n" in ENTRY:
        raise SystemExit("entry text must be a single non-empty line")
    path = resolve_output_path(sys.argv)
    script = _script_path()
    if script is not None and os.path.realpath(path) == script:
        raise SystemExit("refusing to overwrite the program itself")
    if os.path.isdir(path):
        raise SystemExit("output path is a directory")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
