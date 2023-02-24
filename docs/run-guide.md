# Running BioSimRunner Manually

1. Install Python3 if you need it; the code lives in `src/` and only relies on the stdlib.
2. `python scripts/run_simulation.py --tag trial-1 --iterations 5` will write a cycle log to `logs/cycles.txt`.
3. Check `logs/metrics.log` to see a timestamped record from the helper in `src/utils/logger.py`.
4. Tweak `src/simulation/config.py` or call `BioConfig.tweak()` from the CLI to explore parameter drift.
5. Commit new notes in `docs/experiment-plan.md` whenever you want to remember why you changed the knobs.
