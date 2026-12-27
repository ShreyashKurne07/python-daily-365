'''
LeetCode 349: Intersection of Two Arrays

Problem statement: You are given two lists nums1 and nums2. Return a list of the numbers that appear in both. Each number appears only once in the result, and the order doesn't matter.

Expected output:
[1, 2, 2, 1], [2, 2] -> [2] (2 is in both lists, and it is listed once even though it repeats)
[4, 9, 5], [9, 4, 9, 8, 4] -> [9, 4] (any order is fine)
[1, 2], [3, 4] -> []
[1], [1] -> [1]'''

def intersection2Arrays(nums1, nums2):
    arr3 = []
    for i in nums1:
        for j in nums2:
            if i == j and i not in arr3:
                arr3.append(i)
    return arr3

print(intersection2Arrays([1, 2, 2, 1], [2, 2]))
print(intersection2Arrays([4,9,5], [9,4,9,8,4]))
print(intersection2Arrays([1, 2], [3,4]))
print(intersection2Arrays([1], [1]))