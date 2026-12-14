# Scores
scores = (70, 85, 90, 85, 60)

# How many items
print(len(scores))

# The biggest score
print(max(scores))

# The smallest score
print(min(scores))

# The total
print(sum(scores))

# How many times 85 appears
count_85 = scores.count(85)
print(count_85)

# Position of 90
index_90 = scores.index(90)
print(index_90)

# Is 70 in scores
print(70 in scores)
print(899 in scores)