"""Command-line interface for dev-journal."""

from __future__ import annotations

import argparse

from .journal import add_entry, load_entries, search_entries


def _print_entries(entries) -> None:
    if not entries:
        print("No entries found.")
        return
    for entry in entries:
        stamp = entry.when.strftime("%Y-%m-%d %H:%M")
        tags = f" [{', '.join(entry.tags)}]" if entry.tags else ""
        print(f"{stamp}{tags}  {entry.text}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="dev-journal",
        description="A tiny command-line journal for developers.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    add = sub.add_parser("add", help="add a journal entry")
    add.add_argument("text", help="what you learned or fixed")
    add.add_argument("--tag", action="append", default=[],
                     help="tag for the entry (repeatable)")

    listing = sub.add_parser("list", help="list recent entries")
    listing.add_argument("--limit", type=int, default=20)

    search = sub.add_parser("search", help="search entries by text or tag")
    search.add_argument("query", nargs="?", default="")
    search.add_argument("--tag", default=None)

    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "add":
        entry = add_entry(args.text, tags=args.tag)
        print(f"Saved: {entry.text}")
    elif args.command == "list":
        _print_entries(load_entries()[-args.limit:])
    elif args.command == "search":
        _print_entries(search_entries(args.query, tag=args.tag))
    return 0
