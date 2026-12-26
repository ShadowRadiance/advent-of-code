import argparse
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

YEAR = 2026
# AoC's automation guidelines ask for a User-Agent identifying your repo/contact
USER_AGENT = "https://github.com/ShadowRadiance (megan)"

SOLUTION_TEMPLATE = """class Solver:
    def __init__(self, data: str)  -> None:
        self.data = data.splitlines()

    def part_a(self) -> str:
        raise NotImplementedError("Part A not implemented yet")


    def part_b(self) -> str:
        raise NotImplementedError("Part B not implemented yet")
"""

TEST_TEMPLATE = '''import pytest

from solutions.{day_str} import Solver

EXAMPLE_INPUT = """\\
""".strip("\\n")


def test_part_a():
    assert Solver(EXAMPLE_INPUT).part_a() == "None"


@pytest.mark.skip(reason="Part B not started yet")
def test_part_b():
    assert Solver(EXAMPLE_INPUT).part_a() == "None"
'''


def load_session_cookie() -> str | None:
    if token := os.environ.get("AOC_COOKIE"):
        return token.strip()

    env_path = Path(".env")
    if env_path.exists():
        for line in env_path.read_text().splitlines():
            line = line.strip()
            if line.startswith("AOC_COOKIE="):
                val = line.split("=", 1)[1].split("#", 1)[0]
                return val.strip().strip('"').strip("'")
    return None


def download_input(day: int, dest: Path) -> None:
    if dest.exists() and dest.stat().st_size > 0:
        print(f"  [skip] {dest} already exists")
        return

    session = load_session_cookie()
    if not session:
        print("  [warn] No AOC_COOKIE found in .env or environment; skipping download.")
        return

    url = f"https://adventofcode.com/{YEAR}/day/{day}/input"
    req = urllib.request.Request(
        url,
        headers={
            "Cookie": f"session={session}",
            "User-Agent": USER_AGENT,
        },
    )

    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            content = resp.read().decode("utf-8")
            dest.write_text(content)
            print(f"  [ok]   Downloaded {dest}")
    except urllib.error.HTTPError as e:
        print(
            f"  [err]  HTTP {e.code} downloading input (is your AOC_COOKIE valid / puzzle unlocked?)"
        )
    except urllib.error.URLError as e:
        print(f"  [err]  Network error downloading input: {e.reason}")


def scaffold_day(day: int) -> None:
    pyproject = Path("pyproject.toml")
    if pyproject.exists():
        text = pyproject.read_text()
        if "[tool.pytest.ini_options]" not in text:
            pyproject.write_text(
                text.rstrip() + '\n\n[tool.pytest.ini_options]\npythonpath = ["."]\n'
            )
            print("  [ok]   Added pytest pythonpath to pyproject.toml")

    day_str = f"day{day:02d}"
    print(f"Scaffolding {day_str}...")

    # Ensure directories exist
    Path("inputs").mkdir(exist_ok=True)
    solutions_dir = Path("solutions")
    solutions_dir.mkdir(exist_ok=True)
    (solutions_dir / "__init__.py").touch(exist_ok=True)
    tests_dir = Path("tests")
    tests_dir.mkdir(exist_ok=True)

    # 1. Create solution file (never overwrite existing work)
    sol_path = solutions_dir / f"{day_str}.py"
    if sol_path.exists():
        print(f"  [skip] {sol_path} already exists")
    else:
        sol_path.write_text(SOLUTION_TEMPLATE)
        print(f"  [ok]   Created {sol_path}")

    # 2. Create test file (never overwrite existing tests)
    test_path = tests_dir / f"test_{day_str}.py"
    if test_path.exists():
        print(f"  [skip] {test_path} already exists")
    else:
        test_path.write_text(TEST_TEMPLATE.format(day_str=day_str))
        print(f"  [ok]   Created {test_path}")

    # 3. Download real puzzle input
    input_path = Path("inputs") / f"{day_str}.txt"
    download_input(day, input_path)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Scaffold an Advent of Code day and download input."
    )
    parser.add_argument(
        "day",
        type=int,
        choices=range(1, 13),
        metavar="1..12",
        help="day number (1 to 12)",
    )
    args = parser.parse_args()
    scaffold_day(args.day)
    return 0


if __name__ == "__main__":
    sys.exit(main())
