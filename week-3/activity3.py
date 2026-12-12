import statistics
# Dataset 1
numbers = [6, 3, 3, 2, 2]

mean = statistics.mean(numbers)
population_variance = statistics.pvariance(numbers)
sample_variance = statistics.variance(numbers)

print("Mean:", mean)
print("Population variance:", population_variance)
print("Sample variance:", sample_variance)


numbers2 = [6, 3, 3, 2, 2]
mean2 = statistics.mean(numbers2)
population_variance2 = statistics.pvariance(numbers2)
sample_variance2 = statistics.variance(numbers2)

print("\nFor the second dataset:")
print("Mean:", mean2)
print("Population variance:", population_variance2)
print("Sample variance:", sample_variance2)


Height = [174, 186, 165, 173, 180, 182, 175, 178, 163, 185]
mean_height = statistics.mean(Height)
population_variance_height = statistics.pvariance(Height)
sample_variance_height = statistics.variance(Height)

print("\nFor the height dataset:")
print("Mean:", mean_height)
print("Population variance:", population_variance_height)
print("Sample variance:", sample_variance_height)