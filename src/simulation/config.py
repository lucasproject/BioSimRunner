"""Configuration helpers for BioSimRunner experiments."""
from dataclasses import dataclass
from random import uniform


@dataclass
class BioConfig:
    """Holds the knobs used to drive each simulation batch."""

    energy_per_agent: float
    lifespan_days: int
    reproduction_threshold: float
    mutation_rate: float
    environment_cycles: int

    @classmethod
    def default(cls) -> "BioConfig":
        """Return the first-ever config snapshot we can iterate from."""
        return cls(
            energy_per_agent=6.5,
            lifespan_days=24,
            reproduction_threshold=3.2,
            mutation_rate=0.08,
            environment_cycles=5,
        )

    def tweak(self) -> "BioConfig":
        """Produce a lightly randomized sibling config to test sensitivity."""
        return BioConfig(
            energy_per_agent=uniform(5.0, 8.5),
            lifespan_days=int(uniform(18, 32)),
            reproduction_threshold=uniform(2.5, 4.0),
            mutation_rate=round(uniform(0.05, 0.15), 3),
            environment_cycles=int(uniform(4, 7)),
        )
