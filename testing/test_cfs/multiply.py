#!/usr/bin/env python3
import numpy as np
import time
import os

size = 4000 

print(os.getpid(), flush=True)

A = np.random.rand(size, size)
B = np.random.rand(size, size)

start = time.time()
C = np.dot(A, B)
end = time.time()

print(f"Matrix multiplication of {size}x{size} took {end - start:.6f} seconds")