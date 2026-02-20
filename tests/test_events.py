import numpy as np

from src import events


def test_poisson_times_sorted_and_bounded():
    rng = np.random.default_rng(123)
    t = events.poisson_times(rate=2.0, T=10.0, rng=rng)

    assert np.all(np.diff(t) >= 0)
    assert np.all(t >= 0.0)
    assert np.all(t < 10.0)


def test_generate_muon_times_reproducible():
    t1 = events.generate_muon_times(T=100.0, muon_rate=0.8, seed=77)
    t2 = events.generate_muon_times(T=100.0, muon_rate=0.8, seed=77)
    t3 = events.generate_muon_times(T=100.0, muon_rate=0.8, seed=78)

    assert np.array_equal(t1, t2)
    assert not np.array_equal(t1, t3)


def test_generate_system_events_basic_consistency():
    muon_times = np.array([0.1, 0.2, 0.3, 0.4, 0.5])
    t_sys, t_bg, t_corr = events.generate_system_events(
        T=1.0,
        base_rate=5.0,
        muon_times=muon_times,
        p_correlated=1.0,
        delay_dist="exp",
        delay_scale=1e-6,
        jitter_sigma=0.0,
        seed=11,
    )

    assert np.all(np.diff(t_sys) >= 0)
    assert len(t_sys) == len(t_bg) + len(t_corr)
    assert len(t_corr) <= len(muon_times)
    assert np.all(t_sys >= 0.0)
    assert np.all(t_sys < 1.0)


def test_generate_system_events_without_muons():
    t_sys, t_bg, t_corr = events.generate_system_events(
        T=2.0,
        base_rate=3.0,
        muon_times=np.array([], dtype=float),
        p_correlated=1.0,
        seed=5,
    )

    assert len(t_corr) == 0
    assert np.array_equal(t_sys, np.sort(t_bg))
