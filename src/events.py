import numpy as np

from config.general import BACKGROUND_RATE, MUON_RATE, SIM_TIME
from config.physics import DELAY_SCALE, JITTER_SIGMA, P_CORRELATED


def poisson_times(rate, T, rng):
    N = rng.poisson(rate * T)
    t = rng.random(N) * T
    t.sort()
    return t


def generate_muon_times(T=SIM_TIME, muon_rate=MUON_RATE, seed=0):
    rng = np.random.default_rng(seed)
    return poisson_times(muon_rate, T, rng)


def generate_system_events(
    T=SIM_TIME,
    base_rate=BACKGROUND_RATE,
    muon_times=None,
    p_correlated=P_CORRELATED,
    delay_dist="exp",
    delay_scale=DELAY_SCALE,
    jitter_sigma=JITTER_SIGMA,
    seed=1,
):
    if muon_times is None:
        muon_times = np.array([], dtype=float)

    rng = np.random.default_rng(seed)
    t_bg = poisson_times(base_rate, T, rng)

    correlated = []
    for tm in muon_times:
        if rng.random() < p_correlated:
            if delay_dist == "exp":
                delay = rng.exponential(delay_scale)
            else:
                delay = max(0.0, rng.normal(delay_scale, delay_scale * 0.3))
            jitter = rng.normal(0.0, jitter_sigma)
            ts = tm + delay + jitter
            if 0.0 <= ts < T:
                correlated.append(ts)

    t_corr = np.array(correlated, dtype=float)
    t_sys = np.sort(np.concatenate([t_bg, t_corr]))
    return t_sys, t_bg, t_corr
