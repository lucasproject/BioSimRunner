"""Tiny helpers for dumping runner metrics into log files."""
from datetime import datetime
from pathlib import Path
from typing import Mapping

LOG_ROOT = Path("logs")


def _ensure_root() -> None:
    LOG_ROOT.mkdir(parents=True, exist_ok=True)


def record_batch(tag: str, metrics: Mapping[str, float]) -> Path:
    """Append a timestamped log line so experiments can be browsed later."""
    _ensure_root()
    target = LOG_ROOT / "metrics.log"
    entry = (
        f"{datetime.utcnow().isoformat()} | {tag} | "
        + ", ".join(f"{name}={value}" for name, value in metrics.items())
        + "\n"
    )
    with target.open(\"a\", encoding=\"utf-8\") as writer:
        writer.write(entry)
    return target
