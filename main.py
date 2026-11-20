from calc.arrays import fill
from calc.sorting import counting
import time

a = fill(50, low=-1000, high=1000, seed=1)
e = a.copy()
c = time.perf_counter()
counting(a)
b = time.perf_counter() - c
print(a[:10])
print(b)

c = time.perf_counter()
counting(e)
b = time.perf_counter() - c
print(e[:10])
print(b)


