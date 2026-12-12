import numpy as np

# Dataset 1
numbers = [6, 3, 3, 2, 2]

print("Dataset 1")
print("Mean:", np.mean(numbers))
print("Population variance:", np.var(numbers))
print("Population standard deviation:", np.std(numbers))


# Dataset 2
numbers2 = [2, 4, 7, 9, 10]

print("\nDataset 2")
print("Mean:", np.mean(numbers2))
print("Sample variance:", np.var(numbers2, ddof=1))
print("Sample standard deviation:", np.std(numbers2, ddof=1))


# Height dataset
Height = [174, 186, 165, 173, 180, 182, 175, 178, 163, 185]

print("\nHeight Dataset")
print("Mean:", np.mean(Height))
print("Population variance:", np.var(Height))
print("Population standard deviation:", np.std(Height))
print("Sample variance:", np.var(Height, ddof=1))
print("Sample standard deviation:", np.std(Height, ddof=1))