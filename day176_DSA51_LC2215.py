'''
Problem 1: LeetCode 2215: Find the Difference of Two Arrays

Problem statement: You are given two lists nums1 and nums2. Return a list of two lists: the first holds the distinct numbers in 
nums1 that are not in nums2, and the second holds the distinct numbers in nums2 that are not in nums1. Order doesn't matter. 
Aim for O(n + m).

Expected output:
[1, 2, 3], [2, 4, 6] -> [[1, 3], [4, 6]] (1 and 3 are only in the first list; 4 and 6 are only in the second)
[1, 2, 3, 3], [1, 1, 2, 2] -> [[3], []]
[1], [1] -> [[], []]
[5, 5], [7] -> [[5], [7]]
'''

def diffTwoArr(nums1,nums2):
    set1 = set(nums1)
    set2 = set(nums2)
    list1 = []
    list2 = []

    for i in set1:
        if i not in set2:
            list1.append(i)
    for j in set2:
        if j not in nums1:
            list2.append(j)
    
    return [list1,list2]

print(diffTwoArr([1,2,3],[2,4,6]))
print(diffTwoArr([1,2,3,3],[1,1,2,2]))
print(diffTwoArr([1],[1]))
print(diffTwoArr([5,5],[7]))
