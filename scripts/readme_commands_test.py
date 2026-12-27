#!/usr/bin/env python3
"""Every command file under commands/ is named in the README, run in `make ci`.

A command counts as listed when its file name appears in backticks (`name.gohtml`), so
one name inside another (bootstrap, gematria_bootstrap) doesn't count for both.
"""
import argparse
import glob
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--readme", default=os.path.join(ROOT, "README.md"))
    args = parser.parse_args()

    with open(args.readme, encoding="utf-8") as f:
        readme = f.read()
    names = sorted(
        os.path.basename(p)
        for p in glob.glob(os.path.join(ROOT, "commands", "*", "*.gohtml"))
    )
    if not names:
        print("readme_commands test: no command files found", file=sys.stderr)
        return 1
    missing = [n for n in names if f"`{n}`" not in readme]
    if missing:
        print(
            f"readme_commands test FAILED: not listed in {args.readme}: "
            + ", ".join(missing),
            file=sys.stderr,
        )
        return 1
    print(f"readme_commands test OK ({len(names)} commands listed)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
