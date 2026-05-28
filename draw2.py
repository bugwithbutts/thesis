import matplotlib.pyplot as plt

x = range(1, 8)
y = []
with open("log_linkum", "r") as log:
    y = list(map(float, log.readlines()))

y1 = []
with open("log_threads2", "r") as log1:
    y1 = list(map(float, log1.readlines()))

y = y[:len(x)]
y1 = y1[:len(x)]

plt.plot(x, y, label = 'Лин Кумар')
plt.plot(x, y1, label = 'Эксперимент')
plt.xlabel("Порог")
plt.ylabel("Среднее число заявок в системе")
plt.legend()
plt.show()