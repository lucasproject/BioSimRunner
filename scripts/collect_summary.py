"""Utility that shows the freshest summary from the logged cycles."""
from pathlib import Path

LOG_FILE = Path("logs/metrics.log")


def tail(path: Path, lines: int = 5):
    with path.open("r", encoding="utf-8") as reader:
        content = reader.readlines()
    return content[-lines:]


def main() -> None:
    if not LOG_FILE.exists():
        print("No metrics log yet. Try running scripts/run_simulation.py first.")
        return

    latest = tail(LOG_FILE, lines=3)
    print("Latest entries:\n", "".join(latest))


if __name__ == "__main__":
    main()
