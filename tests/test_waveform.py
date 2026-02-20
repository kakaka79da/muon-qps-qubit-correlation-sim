import numpy as np

from src.waveform import detect_spikes, make_time_axis, synth_waveform


def test_make_time_axis_shape_and_step():
    t = make_time_axis(T=0.001, fs=10_000)
    assert len(t) == 10
    assert np.isclose(t[1] - t[0], 1 / 10_000)


def test_synth_waveform_injects_positive_pulse():
    t = make_time_axis(T=0.001, fs=1_000_000)
    x = synth_waveform(
        t,
        event_times=np.array([0.0005]),
        amp=2.0,
        noise_sigma=0.0,
        rng=np.random.default_rng(0),
    )

    assert np.max(x) > 0.1


def test_detect_spikes_finds_known_peak():
    t = make_time_axis(T=0.01, fs=10_000)
    x = np.zeros_like(t)
    x[30] = 20.0

    events_t, thr, sigma = detect_spikes(t, x, k=5.0, dead_time=200e-6)

    assert len(events_t) == 1
    assert np.isclose(events_t[0], t[30])
    assert thr >= 0.0
    assert sigma >= 0.0


def test_detect_spikes_negative_polarity():
    t = make_time_axis(T=0.01, fs=10_000)
    x = np.zeros_like(t)
    x[40] = -15.0

    events_t, _, _ = detect_spikes(t, x, k=4.0, dead_time=200e-6, polarity="negative")

    assert len(events_t) == 1
    assert np.isclose(events_t[0], t[40])
