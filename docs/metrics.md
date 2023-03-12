# Metrics Explained

- `survival_rate`: number of agents that lasted the full lifespan divided by the batch size.
- `average_energy`: mean energy on harvest days.
- `trait_shift`: small float noting how much mutation nudged the mean value.

The CLI writes these numbers to `logs/metrics.log` and `logs/cycles.txt` for later review.
