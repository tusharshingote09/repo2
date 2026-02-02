# Creating sets
set3 = {1, 2, 3, 4, 5}
set4 = {3, 4, 5, 6, 7}

# Union
union_set = set3.union(set4)
print("Union of Set 3 and Set 4:", union_set)

# Intersection
intersection_set = set3.intersection(set4)
print("Intersection of Set 3 and Set 4:", intersection_set)

# Difference
difference_set = set3.difference(set4)
print("Difference (Set 3 - Set 4):", difference_set)

# Symmetric Difference
symmetric_difference_set = set3.symmetric_difference(set4)
print("Symmetric Difference of Set 3 and Set 4:", symmetric_difference_set)
