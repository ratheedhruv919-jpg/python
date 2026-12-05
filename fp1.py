import numpy as np

n = int(input().strip())

if not (2 <= n <= 100):
    print("Error: n must be between 2 and 100.")
else:
    elements = list(map(int, input().strip().split()))
    arr = np.array(elements[:n])

    max_val = np.max(arr)
    min_val = np.min(arr)
    mean_val = np.mean(arr)

    odd_index_elements = arr[1::2]
   
    added_five_arr = arr + 5

    print(f"Maximum: {max_val}")
    print(f"Minimum: {min_val}")
    print(f"Mean: {mean_val:.2f}")
    print(f"Elements at indices 1, 3, 5, ...: {odd_index_elements}")
    print(f"Array after adding 5: {added_five_arr}")