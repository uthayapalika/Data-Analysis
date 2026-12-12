numbers = [2, 4, 6, 8, 10]
n = len(numbers)

# Mean: add the numbers and divide by how many there are.
mean = sum(numbers) / n

# Square each number's difference from the mean and add the results.
sum_squared_differences = 0

for number in numbers:
    difference = number - mean
    sum_squared_differences += difference ** 2

# Calculate population variance and sample variance.
population_variance = sum_squared_differences / n
sample_variance = sum_squared_differences / (n - 1)

# Display the results.
print("Mean:", mean)
print("Population variance:", population_variance)
print("Sample variance:", sample_variance)