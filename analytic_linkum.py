from time import sleep
from multiprocessing import Process, Lock, Value, Pipe
import psutil
import numpy as np
import time
import matplotlib.pyplot as plt

# lam != mu1

lam = 0.45
mu1 = 0.5
mu2 = 0.05
ro = lam / (mu1 + mu2)

def eta(i):
    return (1 + (-1) ** (1 - i) * (1 - 4 * mu1 * lam) ** 0.5) / (2 * mu1)

def c(i):
    if i == 0:
        return (1 - eta(0)) / (eta(1) - eta(0))
    else:
        return (eta(1) - 1) / (eta(1) - eta(0))

def J(m):
    b = lam / mu1
    ch, zn = 0, 0
    for i in range(2):
        ch += c(i) * eta(i) ** m * (m * (ro / (1 - ro) - eta(i) / (1 - b)) + eta(i) / (1 - b) ** 2 * b ** -m + (1 / (1 - ro) ** 2 - eta(i) / (1 - b) ** 2 - 1 / (1 - eta(i))))
    for i in range(2):
        zn += c(i) * eta(i) ** m * (eta(i) / b / (1 - b) * b ** -m + (ro / (1 - ro) - eta(i) / (1 - b)))
    return ch / zn

open('log_linkum', 'w').close()
for i in range(1, 30):
    with open('log_linkum', 'a') as log:
        log.write(str(J(i)))
        log.write('\n')