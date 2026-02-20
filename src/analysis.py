from bisect import bisect_left, bisect_right

import numpy as np


def count_coincidences(t_mu, t_sys, dt):
    t_mu = np.sort(t_mu)
    t_sys = np.sort(t_sys)
    count = 0
    for tm in t_mu:
        lo, hi = tm - dt, tm + dt
        i0 = bisect_left(t_sys, lo)
        i1 = bisect_right(t_sys, hi)
        if i1 > i0:
            count += 1
    return count


def time_shift_background(t_mu, t_sys, dt, shifts):
    obs = count_coincidences(t_mu, t_sys, dt)
    bg = []
    for s in shifts:
        if abs(s) < 1e-15:
            continue
        bg.append(count_coincidences(t_mu, t_sys + s, dt))
    return obs, np.asarray(bg)
