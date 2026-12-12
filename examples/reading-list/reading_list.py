"""List titles from a small JSON reading list."""

import argparse
import json
from pathlib import Path


def titles_for(entries):
    return [entry["title"] for entry in entries]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="path to a JSON reading list")
    args = parser.parse_args(argv)

    entries = json.loads(args.file.read_text(encoding="utf-8"))
    for title in titles_for(entries):
        print(title)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
