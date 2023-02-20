"""Small CLI to iterate through the BioSimRunner cycles."""
import argparse
from pathlib import Path
from typing import Dict

from src import BioConfig, BioSimRunner
from src.utils.logger import record_batch


def _serialize_metrics(metrics: Dict[str, float]) -> str:
    return " | ".join(f"{key}={value}" for key, value in metrics.items())


def main() -> None:
    parser = argparse.ArgumentParser("Run a few BioSimRunner cycles")
    parser.add_argument("--tag", default="dry-run", help="Label for the current batch")
    parser.add_argument("--iterations", type=int, default=3)
    parser.add_argument("--output", type=Path, default=Path("logs/cycles.txt"))
    args = parser.parse_args()

    config = BioConfig.default()
    runner = BioSimRunner(config)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8") as writer:
        for cycle in range(args.iterations):
            metrics = runner.run_cycle()
            writer.write(f"Cycle {cycle + 1}: {_serialize_metrics(metrics.__dict__)}\n")
            record_batch(args.tag, metrics.__dict__)

    summary = runner.summarize()
    writer.write(f"Summary: {_serialize_metrics(summary)}\n")


if __name__ == "__main__":
    main()
