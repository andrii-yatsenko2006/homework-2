# Updated
import numpy as np

# 1. Generate a 1D array of 200 random integers ranging from -100 to 100
data = np.random.randint(-100, 101, size=200)

# 2. Filter all positive numbers using a boolean mask
positive_numbers = data[data > 0]

# 3. Replace all negative values with zeros in the original array
data[data < 0] = 0

# 4. Calculate the arithmetic mean of the modified array
mean_value = np.mean(data)

# Output results for verification
print(f"Filtered positive numbers count: {len(positive_numbers)}")
print(f"Modified array mean: {mean_value:.2f}")
print(f"First 15 elements of modified array: {data[:15]}")