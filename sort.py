import random
import time

n = 50000
mas = [random.randint(1, 1000) for i in range(n)]

start = time.time()

for i in range(n):
    min_i = i
    for j in range(i + 1, n):
        if mas[j] < mas[min_i]:
            min_i = j
    mas[i], mas[min_i] = mas[min_i], mas[i]

end = time.time()

print(end - start)