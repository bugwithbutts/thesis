from time import sleep
from multiprocessing import Process, Lock, Value, Pipe
import psutil
import numpy as np
import time
lam = 0.45
mu1 = 0.5
mu2 = 0.05
thresholds = [_ for _ in range(1, 9)]
scale = 1000

def processing(queue, busy0, busy1, fast_send, slow_send, threshold, proc_recv):
    process = psutil.Process()
    process.cpu_affinity([0, 1])
    while True:
        proc_recv.recv()
        with queue.get_lock():
            with busy0.get_lock():
                if queue.value and busy0.value == 0:
                    busy0.value = 1
                    queue.value -= 1
                    fast_send.send(1)
        with queue.get_lock():
            with busy1.get_lock():
                if busy1.value == 0 and queue.value >= threshold.value:
                    busy1.value = 1
                    queue.value -= 1
                    slow_send.send(1)

def generator(queue, busy0, busy1, proc_send):
    process = psutil.Process()
    process.cpu_affinity([0, 1])
    sum = 0
    cnt = 0
    while cnt < 1000000:
        lst = time.time()
        with queue.get_lock():
            with busy0.get_lock():
                with busy1.get_lock():
                    sum += queue.value + busy1.value + busy0.value
                    cnt += 1
            queue.value += 1
        proc_send.send(1)
        sleep(max(0, np.random.exponential(1 / lam) / scale - time.time() + lst))
    with open('log_threads2', 'a') as log:
        log.write(str(sum / cnt))
        log.write('\n')

def serverFast(mu, queue, busy0, fast_recv, threshold):
    process = psutil.Process()
    process.cpu_affinity([2, 3])
    while True:
        ok = 0
        with queue.get_lock():
            if queue.value:
                ok = 1
                queue.value -= 1
        if not ok:
            with busy0.get_lock():
                busy0.value = 0
            _ = fast_recv.recv()
        sleep(np.random.exponential(1 / mu) / scale)

def serverSlow(mu, queue, busy1, slow_recv, threshold):
    process = psutil.Process()
    process.cpu_affinity([4, 5])
    while True:
        ok = 0
        with queue.get_lock():
            if queue.value >= threshold.value:
                ok = 1
                queue.value -= 1
        if not ok:
            with busy1.get_lock():
                busy1.value = 0
            _ = slow_recv.recv()
        sleep(np.random.exponential(1 / mu) / scale)

if __name__ == '__main__':
    queue = Value('i', 0)
    busy0 = Value('i', 0)
    busy1 = Value('i', 0)
    threshold = Value('i', 0)
    fast_recv, fast_send = Pipe(duplex=False)
    slow_recv, slow_send = Pipe(duplex=False)
    proc_recv, proc_send = Pipe(duplex=False)
    fast = Process(target=serverFast,args=(mu1, queue, busy0, fast_recv, threshold))
    slow = Process(target=serverSlow,args=(mu2, queue, busy1, slow_recv, threshold))
    proc = Process(target=processing, args=(queue, busy0, busy1, fast_send, slow_send, threshold, proc_recv))
    fast.start()
    slow.start()
    proc.start()
    x = []
    y = []
    open('log_threads2', 'w').close()
    for i in thresholds:
        x.append(i)
        with threshold.get_lock():
            threshold.value = i
        arrivals = Process(target=generator,args=(queue, busy0, busy1, proc_send))
        arrivals.start()
        arrivals.join()
    fast.terminate()
    slow.terminate()
    proc.terminate()
    fast.join()
    slow.join()
    proc.join()
