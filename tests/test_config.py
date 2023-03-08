"""Smoke checks for BioConfig helpers."""
from src import BioConfig


def test_default_config_values() -> None:
    config = BioConfig.default()
    assert config.energy_per_agent == 6.5
    assert config.lifespan_days == 24
    assert 0.05 <= config.mutation_rate <= 0.15 or config.mutation_rate == 0.08


def test_tweak_changes_lifespan() -> None:
    base = BioConfig.default()
    member = base.tweak()
    assert member.lifespan_days != base.lifespan_days or member.reproduction_threshold != base.reproduction_threshold
