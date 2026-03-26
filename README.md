# TIPE: Gravitational Assists and Parker Solar Probe

Archive repository for a university TIPE project on the theoretical reconstruction of the Parker Solar Probe trajectory.

The project studies how repeated Venus gravity assists can be used to send a spacecraft onto an extreme solar orbit using mostly Keplerian astrodynamics. Starting from a simplified mission specification, the report asks three main questions:

- why a direct transfer toward the target perihelion is unrealistic without gravity assists
- why multiple Venus flybys are needed
- how far a mainly theoretical model can go in reproducing the real mission

The analysis is organized around four parts:

- Keplerian astrodynamics and a velocity-orbit diagram used as the main geometric tool
- gravity assists modeled as elastic Rutherford-type deflections during Venus encounters
- resonant and non-resonant orbit sequences used to plan repeated returns to Venus
- numerical simulations compared against JPL / NASA trajectory data

One of the main conclusions of the report is that reaching a perihelion near `0.046 AU` cannot be done realistically with a direct impulsive maneuver alone: the required `delta-v` would be on the order of `21 km/s`. The study then shows that the maximum turning angle available at Venus is limited, making several flybys necessary. Resonant orbits alone are too slow to satisfy the mission time constraint, so the trajectory is completed using a mix of resonant and non-resonant transfers. The final theoretical reconstruction is then compared with Python simulations and published mission data to assess the model's accuracy.

## Repository structure

```text
tipe/
  docs/                  Report, slides, and LaTeX source
  scripts/               Small standalone scripts worth exposing directly
  legacy/old_experiments/Original exploratory Python work
  data/sample/           Placeholder for lightweight sample data
```

## Archive status

This repository is primarily an archive of the report and the original exploratory code. It is organized for readability, but it is not a fully reproducible software project.

## What is included

- [`docs/rapport.pdf`](docs/rapport.pdf): main written report
- [`docs/beamer.pdf`](docs/beamer.pdf): presentation slides
- [`docs/rapport.tex`](docs/rapport.tex): LaTeX source kept for archival purposes
- [`scripts/mass_velocity.py`](scripts/mass_velocity.py): a small standalone plotting script
- [`legacy/old_experiments/python`](legacy/old_experiments/python): original exploratory scripts and generated CSV files

## License

This repository is published under the MIT License. See [`LICENSE`](LICENSE).
