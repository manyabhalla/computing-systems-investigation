import time

def perform_workload(n):
    total = 0

    start_time = time.perf_counter()

    for i in range(n):
        total += i * i

    end_time = time.perf_counter()

    execution_time = end_time - start_time

    return total, execution_time


workloads = [100000, 500000, 1000000]

print("WORKLOAD VS PERFORMANCE EXPERIMENT")
print("----------------------------------")

for size in workloads:
    result, elapsed = perform_workload(size)

    print("Workload size:", size)
    print("Calculated result:", result)
    print("Execution time:", round(elapsed, 6), "seconds")
    print()
