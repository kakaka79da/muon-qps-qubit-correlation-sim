import csv
from pathlib import Path

import numpy as np

from src.analysis import count_coincidences, time_shift_background


def test_count_coincidences_manual_case():
    t_mu = np.array([1.0, 2.0, 3.0])
    t_sys = np.array([0.9, 2.2, 4.0])

    c = count_coincidences(t_mu, t_sys, dt=0.15)
    assert c == 1


def test_count_coincidences_counts_per_muon_not_per_hit():
    t_mu = np.array([1.0])
    t_sys = np.array([0.99, 1.01, 1.02])

    c = count_coincidences(t_mu, t_sys, dt=0.03)
    assert c == 1


def test_time_shift_background_excludes_zero_shift_and_shape():
    t_mu = np.array([0.5, 1.0, 1.5])
    t_sys = np.array([0.5, 1.0, 1.5])
    shifts = np.array([-1.0, 0.0, 1.0])

    obs, bg = time_shift_background(t_mu, t_sys, dt=1e-3, shifts=shifts)

    assert obs == 3
    assert bg.shape == (2,)


def test_main_smoke_writes_csv(tmp_path, monkeypatch):
    import main as main_module

    outdir = tmp_path / "outputs"

    monkeypatch.setattr(main_module.output, "OUTDIR", str(outdir))
    monkeypatch.setattr(main_module.output, "DT_LIST", [2e-6, 5e-6])
    monkeypatch.setattr(
        main_module.output,
        "SHIFTS",
        {
            "n": 5,
            "min_shift": 0.5,
            "max_frac": 0.10,
        },
    )
    monkeypatch.setattr(
        main_module.events, "generate_muon_times", lambda: np.array([0.1, 0.2, 0.3])
    )
    monkeypatch.setattr(
        main_module.events,
        "generate_system_events",
        lambda muon_times: (
            np.array([0.1, 0.20001, 0.8]),
            np.array([0.1, 0.8]),
            np.array([0.20001]),
        ),
    )

    main_module.main()

    csv_path = Path(outdir) / "dt_scan_results.csv"
    assert csv_path.exists()

    with open(csv_path, newline="") as f:
        rows = list(csv.reader(f))

    assert rows[0] == ["dt_us", "obs", "bg_mean", "bg_std"]
    assert len(rows) == 3
