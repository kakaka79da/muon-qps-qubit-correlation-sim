# Muon ↔ QPS / Qubit Correlated Simulation Template

This repository is a reusable simulation template for studying time correlations between
cosmic-ray (muon) events and quantum-system anomalies (quantum phase slips or qubit errors).

It is designed for fast fork/clone usage with modular configuration, analysis functions,
unit tests, and CI checks.

## Features

- Poisson-based muon/background event generation
- Optional muon-correlated anomaly injection with delay + jitter
- Coincidence counting and time-shift background estimation
- Parameterized Δt scan and CSV export
- Unit tests + GitHub Actions CI + pre-commit hooks

## Repository Structure

```text
config/                 # Simulation parameters
src/                    # Core modules (events, waveform, analysis)
tests/                  # Unit and smoke tests
outputs/                # Auto-generated result files (ignored by git)
main.py                 # Entry point for DT scan simulation
```

## Quickstart

```bash
git clone https://github.com/<you>/muon-qps-qubit-correlation-sim.git
cd muon-qps-qubit-correlation-sim
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt -r requirements-dev.txt
python main.py
```

After running, this file is generated:

- `outputs/dt_scan_results.csv`

## How It Works

1. Generate muon timestamps using a Poisson process.
2. Generate system events as `background + correlated` components.
3. Count coincidences within `±Δt` for each muon event.
4. Estimate accidental background using time-shifted system event sets.
5. Save scan results (`obs`, `bg_mean`, `bg_std`) to CSV.

## Testing and Quality

Run tests:

```bash
pytest
```

Run lint:

```bash
ruff check .
```

Run format:

```bash
ruff format .
```

Optional pre-commit setup:

```bash
pre-commit install
pre-commit run --all-files
```

## Output Format

`outputs/dt_scan_results.csv` columns:

- `dt_us`: coincidence half-window in microseconds
- `obs`: observed coincidence count
- `bg_mean`: mean of time-shift background counts
- `bg_std`: standard deviation of time-shift background counts

## Citation and Disclaimer

- This repository is a simulation/analysis template for research prototyping.
- It is not a detector calibration package and does not replace experimental validation.
- Please cite relevant cosmic-ray correlated error/QP poisoning literature in publications.

## Suggested GitHub Topics

- `quantum`
- `simulation`
- `cosmic-ray`
- `statistics`
- `python`

## License

Apache License 2.0. See `LICENSE`.

## 👨‍🔬 Authors

**Byeongjin Kwon** (@kakaka79da)  
Muon–QPS correlation modeling, statistical simulation framework

**Minho Kang** (@kakaka79da)  
Quantum system architecture, experimental design and research direction

This project is intended for research use and academic development.
