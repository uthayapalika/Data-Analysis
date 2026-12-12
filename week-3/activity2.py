import statistics

numbers = [2, 4, 6, 8, 10]

mean = statistics.mean(numbers)
population_variance = statistics.pvariance(numbers)
sample_variance = statistics.variance(numbers)

print("Mean:", mean)
print("Population variance:", population_variance)
print("Sample variance:", sample_variance)