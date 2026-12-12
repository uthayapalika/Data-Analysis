import math

# Dataset 1
numbers = [6, 3, 3, 2, 2]

n = len(numbers)
mean = sum(numbers) / n

sum_squared_differences = 0

for number in numbers:
    difference = number - mean
    sum_squared_differences += difference ** 2

population_variance = sum_squared_differences / n
population_std = math.sqrt(population_variance)

sample_variance = sum_squared_differences / (n - 1)
sample_std = math.sqrt(sample_variance)

print("Dataset 1")
print("Mean:", mean)
print("Population variance:", population_variance)
print("Population standard deviation:", population_std)
print("Sample variance:", sample_variance)
print("Sample standard deviation:", sample_std)


# Dataset 2
numbers2 = [2, 4, 7, 9, 10]

n2 = len(numbers2)
mean2 = sum(numbers2) / n2

sum_squared_differences2 = 0

for number in numbers2:
    difference = number - mean2
    sum_squared_differences2 += difference ** 2

sample_variance2 = sum_squared_differences2 / (n2 - 1)
sample_std2 = math.sqrt(sample_variance2)

print("\nDataset 2")
print("Mean:", mean2)
print("Sample variance:", sample_variance2)
print("Sample standard deviation:", sample_std2)


# Dataset 3: Height
Height = [174, 186, 165, 173, 180, 182, 175, 178, 163, 185]

n3 = len(Height)
mean_height = sum(Height) / n3

sum_squared_differences3 = 0

for height in Height:
    difference = height - mean_height
    sum_squared_differences3 += difference ** 2

population_variance_height = sum_squared_differences3 / n3
population_std_height = math.sqrt(population_variance_height)

sample_variance_height = sum_squared_differences3 / (n3 - 1)
sample_std_height = math.sqrt(sample_variance_height)

print("\nHeight Dataset")
print("Mean:", mean_height)
print("Population variance:", population_variance_height)
print("Population standard deviation:", population_std_height)
print("Sample variance:", sample_variance_height)
print("Sample standard deviation:", sample_std_height)