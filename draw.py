import matplotlib.pyplot as plt

x = range(1, 10)
y = []
with open("log_krishna", "r") as log:
    y = list(map(float, log.readlines()))

y1 = []
with open("log_linkum", "r") as log1:
    y1 = list(map(float, log1.readlines()))

y2 = []
with open("log_sym2", "r") as log2:
    y2 = list(map(float, log2.readlines()))

y = y[:len(x)]
y1 = y1[:len(x)]
y2 = y2[:len(x)]

plt.plot(x, y, label = 'Кришнамурти')
plt.plot(x, y1, label = 'Лин Кумар')
plt.plot(x, y2, label = 'Симуляция')
plt.xlabel("Порог")
plt.ylabel("Среднее число заявок в системе")
plt.legend()
plt.show()