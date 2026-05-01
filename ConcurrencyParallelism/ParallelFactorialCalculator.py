import multiprocessing
import math

def compute_factorial(n):
    return math.factorial(n)

if __name__ == "__main__":
    numbers = [5, 7, 10]
    with multiprocessing.Pool() as pool:
        results = pool.map(compute_factorial, numbers)
    print(results)
