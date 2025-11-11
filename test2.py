# numbers = {1, 2}
# numbers.update({3, 4}, [5, 6])
# print(numbers)



# set1 = {1, 2, 3, 4, 6}
# set2 = {4, 5, 6, 7}
# set3 = {5, 6, 7, 8}


# set1.intersection_update(set2, set3)

# print(set1)  


# A = {1, 2, 3, 4, 5}
# B = {4, 5, 6, 7}

# A.difference_update(B)
# print(A)


# sets = {1, 2, 6, 7}
# lists = [3, 5, 6, 7]
# tuples = (1, 7, 8, 9)


# sets.symmetric_difference_update(lists)
# print(sets)




orig_sets = {0, 1, 3, 5, 6, 7}
cp_sets = orig_sets.copy()
cp_sets.add(100)
cp_sets.remove(1)
print(cp_sets)

print(orig_sets)