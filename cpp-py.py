
import ctypes
from time import time

fib_lib = ctypes.CDLL("./fibonacci.dll")

fib_lib.fib_interface.argtypes = [ctypes.c_int]
fib_lib.fib_interface.restype = ctypes.c_int

n = 35
start = time()
result = fib_lib.fib_interface(n)
end = time()

print(f"C++ Fibonacci({n}) = {result}")
print(f"Execution time: {end - start:.6f} seconds")
