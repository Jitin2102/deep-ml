import numpy as np
import math


def _betacf(a, b, x):
    """Continued fraction for the incomplete beta function."""
    max_iter, eps = 200, 3e-12
    qab, qap, qam = a + b, a + 1.0, a - 1.0
    c = 1.0
    d = 1.0 - qab * x / qap
    if abs(d) < 1e-30: d = 1e-30
    d = 1.0 / d
    h = d
    for m in range(1, max_iter + 1):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        if abs(d) < 1e-30: d = 1e-30
        c = 1.0 + aa / c
        if abs(c) < 1e-30: c = 1e-30
        d = 1.0 / d
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        if abs(d) < 1e-30: d = 1e-30
        c = 1.0 + aa / c
        if abs(c) < 1e-30: c = 1e-30
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < eps: break
    return h

def _betainc(a, b, x):
    """Regularized incomplete beta function I_x(a, b)."""
    if x <= 0.0: return 0.0
    if x >= 1.0: return 1.0
    lbeta = math.lgamma(a) + math.lgamma(b) - math.lgamma(a + b)
    front = math.exp(math.log(x) * a + math.log(1.0 - x) * b - lbeta)
    if x < (a + 1.0) / (a + b + 2.0):
        return front * _betacf(a, b, x) / a
    return 1.0 - front * _betacf(b, a, 1.0 - x) / b


def two_sample_t_test(sample1: list[float], sample2: list[float],
                      alpha: float = 0.05) -> dict:
    n1 = len(sample1)
    n2 = len(sample2)
    if n1 < 2 or n2 < 2:
        raise ValueError("Each sample must contain at least 2 values")
    a1 = np.array(sample1)
    a2 = np.array(sample2)
    m1 = np.mean(a1)
    m2 = np.mean(a2)
    v1 = np.var(a1, ddof=1)
    v2 = np.var(a2, ddof=1)
    se = math.sqrt(v1/n1 + v2/n2)
    if se == 0:
        raise ValueError("Standard error is zero")
    t = (m1 - m2) / se
    df = (v1/n1 + v2/n2)**2 / (
        (v1/n1)**2 / (n1-1) +
        (v2/n2)**2 / (n2-1)
    )
    x = df / (df + t**2)
    p = _betainc(df/2, 0.5, x)
    pooled = math.sqrt(((n1-1)*v1 + (n2-1)*v2) / (n1+n2-2))
    d = (m1-m2) / pooled if pooled != 0 else 0.0
    return {
        "t_statistic": t,
        "p_value": p,
        "degrees_of_freedom": df,
        "reject_null": p < alpha,
        "cohens_d": d
    }