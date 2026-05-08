import numpy as np
import matplotlib.pyplot as plt

# параметри
T = 100 # час моделювання
arrival_rate = 0.8 # інтенсивність заявок
service_rate = 1.0 # інтенсивність обслуговування

# генерація потоку заявок
arrival_times = []
t = 0

while t < T:
    t += np.random.exponential(1 / arrival_rate)
    if t <= T:
        arrival_times.append(t)

# стани системи
server1_free = 0
server2_free = 0

queue = []

# потоки
queue1_times = []
queue2_times = []

service1_times = []
service2_times = []

served_times = []
rejected_times = []

# моделювання
for arrival in arrival_times:

    # очищення черги від тих, хто вже почав обслуговування
    queue = [x for x in queue if x > arrival]

    # якщо перший канал вільний
    if arrival >= server1_free:

        service_time = np.random.exponential(1 / service_rate)
        server1_free = arrival + service_time

        service1_times.append(arrival)
        served_times.append(arrival)

    # якщо другий канал вільний
    elif arrival >= server2_free:

        service_time = np.random.exponential(1 / service_rate)
        server2_free = arrival + service_time

        service2_times.append(arrival)
        served_times.append(arrival)

    # якщо є місце в черзі
    elif len(queue) < 2:

        # час початку обслуговування
        next_free = min(server1_free, server2_free)

        service_time = np.random.exponential(1 / service_rate)

        queue.append(next_free)

        if len(queue) == 1:
            queue1_times.append(arrival)
        else:
            queue2_times.append(arrival)

        served_times.append(next_free)

        if server1_free <= server2_free:
            server1_free = next_free + service_time
            service1_times.append(next_free)
        else:
            server2_free = next_free + service_time
            service2_times.append(next_free)

    # відмова
    else:
        rejected_times.append(arrival)

# Графіки

plt.figure(figsize=(12, 8))

# потік заявок
plt.eventplot(arrival_times, lineoffsets=7, label="Заявки")

# черга
plt.eventplot(queue1_times, lineoffsets=6, label="Черга 1")
plt.eventplot(queue2_times, lineoffsets=5, label="Черга 2")

# обслуговування
plt.eventplot(service1_times, lineoffsets=4, label="Канал 1")
plt.eventplot(service2_times, lineoffsets=3, label="Канал 2")

# результати
plt.eventplot(served_times, lineoffsets=2, label="Обслужені")
plt.eventplot(rejected_times, lineoffsets=1, label="Відмовлені")

plt.yticks(
    [1,2,3,4,5,6,7],
    [
        "Відмовлені",
        "Обслужені",
        "Канал 2",
        "Канал 1",
        "Черга 2",
        "Черга 1",
        "Заявки"
    ]
)

plt.xlabel("Час")
plt.title("Потоки системи масового обслуговування")
plt.grid()
plt.legend()

plt.show()

# статистика
print("Кількість заявок:", len(arrival_times))
print("Обслужено:", len(served_times))
print("Відмовлено:", len(rejected_times))