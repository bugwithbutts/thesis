from time import sleep
from multiprocessing import Process, Lock, Value, Pipe
import psutil
import math
import numpy as np
import time
import matplotlib.pyplot as plt

# lam != mu1

lam = 0.45
mu1 = 0.5
mu2 = 0.05
ro = lam / (mu1 + mu2)

def sqrt_solve(a, b, c):
    d = b ** 2 - 4 * a * c
    return [(-b + math.sqrt(d)) / 2 / a, (-b - math.sqrt(d)) / 2 / a]
def ans(m):
    w = lam / mu1
    w1, w2 = sqrt_solve(mu1, -(lam + mu1 + mu2), lam)

    _a = ((lam + mu2) / mu1 - w2) * w1 / (w1 - w2)
    _b = (-(lam + mu2) / mu1 + w1) * w2 / (w1 - w2)

    def r(n):
        return _a * w1 ** n + _b * w2 ** n

    def s(n, x):
        return sum(i * x ** i for i in range(1, n + 1))

    A = np.array([
        [
            (1 - w ** (m + 1)) / (1 - w),
            (1 - w ** (m + 1)) / (1 - w) + ro * r(m) / (1 - ro)
        ],
        [
            -w ** (m + 1) * lam,
            (lam + mu1 + mu2) * r(m) - lam * r(m - 1) - w ** (m + 1) * lam
        ]
    ])

    B = np.array([1, 0])
    a, b = np.linalg.solve(A, B)

    finite_part = 0
    for i in range(-1, m + 1):
        finite_part += i * r(i)

    p_m2 = b * r(m)

    tail = ro * b * r(m) * ((m + 2) * (1 - ro) + 1) / (1 - ro) ** 2

    return (a + b) * s(m + 1, w) + b * finite_part + tail

open('log_krishna', 'w').close()
for i in range(1, 10):
    with open('log_krishna', 'a') as log:
        log.write(str(ans(i)))
        log.write('\n')