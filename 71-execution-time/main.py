import time

start_time = time.perf_counter()

total = sum(number * number for number in range(1_000_000))

end_time = time.perf_counter()

elapsed_time = end_time - start_time

print(f"Sum of squares: {total}")
print(f"Elapsed time: {elapsed_time:.6f} seconds")
