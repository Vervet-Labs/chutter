"""Command-line entry point."""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence
from pathlib import Path

from chutter import __version__


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="chutter",
        description="Find exploitable attack paths in your infrastructure-as-code.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    scan = sub.add_parser("scan", help="scan an infrastructure directory")
    scan.add_argument("path", type=Path, help="directory containing Terraform or Kubernetes files")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "scan":
        if not args.path.is_dir():
            print(f"chutter: {args.path} is not a directory", file=sys.stderr)
            return 2
        print(f"chutter: scanning {args.path} (not implemented yet)")
        return 0
    return 1  # pragma: no cover


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
