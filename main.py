import csv
import os

import numpy as np

from config import output
from src import analysis, events


def main():
    os.makedirs(output.OUTDIR, exist_ok=True)

    t_mu = events.generate_muon_times()
    t_sys, t_bg, t_corr = events.generate_system_events(muon_times=t_mu)

    # Keep these for debug/inspection workflows.
    _ = (t_bg, t_corr)

    shifts = np.linspace(
        -output.SHIFTS["min_shift"],
        output.SHIFTS["min_shift"],
        output.SHIFTS["n"],
    )

    with open(os.path.join(output.OUTDIR, "dt_scan_results.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["dt_us", "obs", "bg_mean", "bg_std"])
        for dt in output.DT_LIST:
            obs, bg = analysis.time_shift_background(t_mu, t_sys, dt, shifts)
            w.writerow([dt * 1e6, float(obs), float(np.mean(bg)), float(np.std(bg))])

    print("Done.")


if __name__ == "__main__":
    main()
