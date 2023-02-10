"""Runner that cycles through generations using BioConfig settings."""
from dataclasses import dataclass
from typing import Dict
from random import random

from .config import BioConfig


@dataclass
class BatchMetrics:
    """Collects the handful of metrics tracked in each run."""
    survival_rate: float
    average_energy: float
    trait_shift: float


class BioSimRunner:
    """Minimal runner that records metric trends from config batches."""

    def __init__(self, config: BioConfig) -> None:
        self.config = config
        self.history = []  # type: list[BatchMetrics]

    def run_cycle(self) -> BatchMetrics:
        """Run one batch and store the metrics for later reflection."""
        metrics = BatchMetrics(
            survival_rate=round(0.4 + 0.6 * random(), 3),
            average_energy=round(self.config.energy_per_agent * (0.8 + 0.4 * random()), 2),
            trait_shift=round((random() - 0.5) * self.config.mutation_rate, 3),
        )
        self.history.append(metrics)
        return metrics

    def summarize(self) -> Dict[str, float]:
        """Surface a few headline numbers for quick reminders."""
        if not self.history:
            return {}

        avg_survival = sum(item.survival_rate for item in self.history) / len(self.history)
        avg_energy = sum(item.average_energy for item in self.history) / len(self.history)
        return {
            "cycles": len(self.history),
            "avg_survival_rate": round(avg_survival, 3),
            "avg_energy": round(avg_energy, 2),
        }
