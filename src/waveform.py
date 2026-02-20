import numpy as np


def make_time_axis(T, fs=2_000_000):
    n = int(T * fs)
    return np.arange(n) / fs


def synth_waveform(
    t,
    event_times,
    amp=1.0,
    tau_rise=0.5e-6,
    tau_fall=5e-6,
    noise_sigma=0.05,
    rng=None,
):
    if rng is None:
        rng = np.random.default_rng(0)
    x = rng.normal(0.0, noise_sigma, size=len(t))
    dt = t[1] - t[0]

    for te in event_times:
        idx0 = int(te / dt)
        if 0 <= idx0 < len(t):
            win = int(20 * tau_fall / dt)
            i1 = min(len(t), idx0 + win)
            tt = t[idx0:i1] - te
            pulse = amp * (1 - np.exp(-tt / tau_rise)) * np.exp(-tt / tau_fall)
            x[idx0:i1] += pulse
    return x


def detect_spikes(t, x, k=7.0, dead_time=20e-6, polarity="positive"):
    y = x - np.median(x)
    if polarity == "negative":
        y = -y
    sigma = 1.4826 * np.median(np.abs(y - np.median(y)))
    thr = k * sigma

    dt = np.median(np.diff(t))
    dead_samples = max(1, int(dead_time / dt))

    events = []
    i = 0
    n = len(y)
    while i < n:
        if y[i] > thr:
            j_end = min(n, i + dead_samples)
            j_peak = i + int(np.argmax(y[i:j_end]))
            events.append((t[j_peak], y[j_peak]))
            i = j_peak + dead_samples
        else:
            i += 1
    return np.array([e[0] for e in events]), thr, sigma
