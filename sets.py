"""
SETS
1. Stores only unique elements and removes duplicate ones
2. Sets are annoted by {} or set()
3. Sets are unordered that means there is no indexing in Sets
4. Sets are Heterogeous
5. Sets are semi-mutable
"""

# s = {} #DICT
# S = set()  #EMPTY SET
# s ={1,1,2,2,3,4,5,70.2, "Sample"}
# print(s)

# List to Sets
# l = [1,1,2,2,3,4,5]
# print(set(l))

#  SETS METHOD

#1,  .add() -> adds an element to set.
# s = {1,2,3,4}
# s.add(5)

#2,  .remove()  -> remove an element if the element didn't exists we will get an KEY-ERROR

# s.remove(100)
# print(s)

#3,  s.discard() -> will not show any error if the element is not present in the set.
# s.discard(100)
# print(s)

"""
SET OPERATIONS.

1.  .union() -: merge both the sets

| -> UNION
& -> INTERSECTION
- -> DIFFERENCE
^ -> SYMMETRIC DIFFERENCE
"""
# s1 = {1,2,3,4}
# s2 = {4,5,6,7,8}
# print(f"UNION -> {s1.union(s2)}")

# s1 = {1,2,3,4}
# s2 = {4,5,6,7,8}
# print(f"UNION -> {s1 |s2}")


#2. INTERSECTION
# Common elements.
# s1 = {1,2,3,4}
# s2 = {4,5,6,7,8}
# print(f"INTERSECTION -> {s1.intersection(s2)}")

# s1 = {1,2,3,4}
# s2 = {4,5,6,7,8}
# print(f"INTERSECTION -> {s1 & s2}")


#3.  .difference  -> elements present in one set not in another

# s1 = {1,2,3,4}
# s2 = {4,5,6,7,8}
# print(f"DIFFERENCE -> {s1.difference(s2)}")
# print(f"DIFFERENCE -> {s2.difference(s1)}")

# s1 = {1,2,3,4}
# s2 = {4,5,6,7,8}
# print(f"DIFFERENCE -> {s1 - s2}")
# print(f"DIFFERENCE -> {s2 -s1}")



#4.  .symmetric_difference()

# s1 = {1,2,3,4}
# s2 = {4,5,6,7,8}
# print(f"SYMMETRIC -> {s1.symmetric_difference(s2)}")

# s1 = {1,2,3,4}
# s2 = {4,5,6,7,8}
# print(f"SYMMETRIC -> {s1 ^ s2}")

"""
s = {}
s = set()"""


# FROZENSET makes any set of with fixed elements we cannot add element and we cannot remove one.
# s = frozenset([1,2,3,4,5])
# s.add(6)
# print(s)

nums = [1,5, 11,13,23,27,29, 31,56,77,79,88,98]
target = 23
left = 0
right = len(nums) -1
while left <= right:
    mid = (left + right) // 2
    if nums (mid) == target:
        print("found")
        break
    elif nums [mid] < target:
        left = mid + 1
    else:
        right = mid - 1
        