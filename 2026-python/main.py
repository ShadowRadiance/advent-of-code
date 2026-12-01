import argparse
import importlib
import sys
import textwrap
import time
from pathlib import Path


def parse_args():
    parser = argparse.ArgumentParser(
        description="Run Advent of Code solutions",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=textwrap.dedent("""\
            Examples:
              python main.py        # Run all scaffolded days and parts
              python main.py 1      # Run both parts of Day 1
              python main.py 1 a    # Run only Part A of Day 1
        """),
    )
    parser.add_argument(
        "day",
        nargs="?",
        type=int,
        choices=range(1, 13),
        metavar="1..12",
        help="day number (1 to 12)",
    )
    parser.add_argument(
        "part",
        nargs="?",
        choices=["a", "b"],
        help="part letter (a or b)",
    )
    return parser.parse_args()


def run_day(day: int, parts: list[str], explicit: bool = False) -> None:
    day_str = f"day{day:02d}"
    sol_path = Path("solutions") / f"{day_str}.py"
    input_path = Path("inputs") / f"{day_str}.txt"

    if not sol_path.exists():
        if explicit:
            print(f"[{day_str}] Solution module not found: {sol_path}")
        return

    if not input_path.exists():
        print(f"[{day_str}] Missing input file: {input_path}")
        return

    module = importlib.import_module(f"solutions.{day_str}")
    data = input_path.read_text().rstrip("\n")

    for part in parts:
        func = getattr(module, f"part_{part}", None)
        if func is None:
            continue

        start = time.perf_counter()
        try:
            result = func(data)
        except NotImplementedError:
            print(f"[{day_str} {part.upper()}] (not implemented)")
            continue

        elapsed_ms = (time.perf_counter() - start) * 1000
        print(f"[{day_str} {part.upper()}] {result}  ({elapsed_ms:.2f} ms)")


def main() -> int:
    args = parse_args()
    explicit = args.day is not None
    days = [args.day] if explicit else list(range(1, 13))
    parts = [args.part] if args.part is not None else ["a", "b"]

    for day in days:
        run_day(day, parts, explicit=explicit)

    return 0


if __name__ == "__main__":
    sys.exit(main())
