numbers = {1, 2, 3}

numbers.add(4)
#numbers.remove(10)
# numbers.discard(10)

print(numbers)

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a | b)  #union
print(a & b)  #intersection
# {1, 2, 3, 4, 5, 6}

print(a - b)
# {1, 2}

print(a ^ b)
# {1, 2, 5, 6}

set1 = {1, 2, 3, 3, 4, 5, 5}

#set1.append(6)  # This line will raise an AttributeError because sets do not have an append method. Use add() instead.
set1.add(6)  # Correct way to add an element to a set

set1.remove(2)  # This will remove the element 3 from the set

3.in set1  # This will return True if 3 is in the set, otherwise False

print(3 in set1)

set2 = {4, 5, 6, 7, 8}

print(set1.union(set2))  # This will return a new set with all unique elements from both sets
print(set1.intersection(set2))  # This will return a new set with elements common to both sets
print(set1|set2) # This will return a new set with all unique elements from both sets (same as union)
print(set1&set2)


new_numbers = [1, 2, 2, 3, 3, 4, 5]

unique_numbers = set(new_numbers)

print(unique_numbers)
