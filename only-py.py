
from time import time

def py_fibonacci(n):
    if n <= 1:
        return n
    return py_fibonacci(n - 1) + py_fibonacci(n - 2)

n = 35

start = time()
result = py_fibonacci(n)
end = time()

print(f"Python Fibonacci({n}) = {result}")
print(f"Execution time: {end - start:.6f} seconds")
