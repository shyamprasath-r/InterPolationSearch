import random
import time
import matplotlib.pyplot as plt

# ----------------------------------------------------------
# INTERPOLATION SEARCH FUNCTION
# ----------------------------------------------------------
def interpolation_search(arr, key):
    low = 0
    high = len(arr) - 1
    probes = 0

    start_time = time.perf_counter()

    while low <= high and key >= arr[low] and key <= arr[high]:

        probes += 1

        # Avoid division by zero
        if arr[high] == arr[low]:
            if arr[low] == key:
                end_time = time.perf_counter()
                return low, probes, (end_time - start_time)
            break

        pos = low + int(
            ((high - low) * (key - arr[low])) /
            (arr[high] - arr[low])
        )

        if pos < 0 or pos >= len(arr):
            break

        if arr[pos] == key:
            end_time = time.perf_counter()
            return pos, probes, (end_time - start_time)

        elif arr[pos] < key:
            low = pos + 1

        else:
            high = pos - 1

    end_time = time.perf_counter()
    return -1, probes, (end_time - start_time)

# ----------------------------------------------------------
# DATASET CREATION
# ----------------------------------------------------------
def create_uniform_dataset(n):
    start = random.randint(1, 20)
    step = random.randint(1, 5)

    return [start + i * step for i in range(n)]


def create_nonuniform_dataset(n):
    arr = []
    current = random.randint(1, 10)

    for _ in range(n):
        current += random.randint(1, 20)
        arr.append(current)

    return arr

# ----------------------------------------------------------
# MANUAL DATA INPUT
# ----------------------------------------------------------
def manual_dataset():
    n = int(input("Enter number of elements: "))

    print("Enter elements in sorted order:")
    arr = list(map(int, input().split()))

    while len(arr) != n:
        print(f"Please enter exactly {n} elements.")
        arr = list(map(int, input().split()))

    arr.sort()
    return arr

# ----------------------------------------------------------
# DISPLAY SEARCH RESULT
# ----------------------------------------------------------
def display_result(dataset_name, arr, key):
    index, probes, exec_time = interpolation_search(arr, key)

    print("\n" + "=" * 50)
    print(f"{dataset_name} DATASET RESULT")
    print("=" * 50)

    if index != -1:
        print(f"Key {key} FOUND")
        print(f"Index Position : {index}")
    else:
        print(f"Key {key} NOT FOUND")

    print(f"Number of Probes : {probes}")
    print(f"Execution Time   : {exec_time:.10f} seconds")

    return probes, exec_time

# ----------------------------------------------------------
# MAIN PROGRAM
# ----------------------------------------------------------
print("\nINTERPOLATION SEARCH ANALYSIS")
print("=" * 40)

print("\nChoose Dataset Input Method")
print("1. Manual Entry")
print("2. Random Generation")

input_choice = int(input("Enter choice: "))

if input_choice == 1:

    print("\n--- Uniform Dataset ---")
    uniform_data = manual_dataset()

    print("\n--- Non-Uniform Dataset ---")
    nonuniform_data = manual_dataset()

else:
    n = int(input("\nEnter dataset size: "))

    uniform_data = create_uniform_dataset(n)
    nonuniform_data = create_nonuniform_dataset(n)

    print("\nGenerated Uniform Dataset:")
    print(uniform_data)

    print("\nGenerated Non-Uniform Dataset:")
    print(nonuniform_data)

# ----------------------------------------------------------
# SEARCH KEY
# ----------------------------------------------------------
key = int(input("\nEnter Search Key: "))

# ----------------------------------------------------------
# SEARCH ON UNIFORM DATASET
# ----------------------------------------------------------
uniform_probes, uniform_time = display_result(
    "UNIFORM",
    uniform_data,
    key
)

# ----------------------------------------------------------
# SEARCH ON NON-UNIFORM DATASET
# ----------------------------------------------------------
nonuniform_probes, nonuniform_time = display_result(
    "NON-UNIFORM",
    nonuniform_data,
    key
)

# ----------------------------------------------------------
# PERFORMANCE COMPARISON
# ----------------------------------------------------------
print("\n" + "=" * 60)
print("PERFORMANCE COMPARISON")
print("=" * 60)

print(f"Uniform Dataset     -> Probes: {uniform_probes}, "
      f"Time: {uniform_time:.10f} sec")

print(f"Non-Uniform Dataset -> Probes: {nonuniform_probes}, "
      f"Time: {nonuniform_time:.10f} sec")

if uniform_probes < nonuniform_probes:
    print("\nInterpolation Search performed better on Uniform Dataset.")
elif uniform_probes > nonuniform_probes:
    print("\nInterpolation Search performed better on Non-Uniform Dataset.")
else:
    print("\nBoth datasets required the same number of probes.")

# ----------------------------------------------------------
# GRAPHICAL COMPARISON
# ----------------------------------------------------------
datasets = ["Uniform", "Non-Uniform"]

probe_values = [uniform_probes, nonuniform_probes]
time_values = [uniform_time * 1000000,
               nonuniform_time * 1000000]  # microseconds

# Probes Graph
plt.figure(figsize=(8, 5))
plt.bar(datasets, probe_values)
plt.title("Interpolation Search Comparison - Probes")
plt.ylabel("Number of Probes")
plt.xlabel("Dataset Type")
plt.grid(axis='y')
plt.show()

# Execution Time Graph
plt.figure(figsize=(8, 5))
plt.bar(datasets, time_values)
plt.title("Interpolation Search Comparison - Execution Time")
plt.ylabel("Time (Microseconds)")
plt.xlabel("Dataset Type")
plt.grid(axis='y')
plt.show()
