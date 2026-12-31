'''
31 Dec (Day 175): fix LC 451, plus this one. That puts you at 50 on time.

LeetCode 219: Contains Duplicate II

Problem statement: You are given a list nums and a number k. Return True if there are two different positions i and j with the same value, where the distance between them, |i − j|, is at most k. Otherwise return False.

Expected output:
[1, 2, 3, 1], k = 3 -> True (the two 1s are at positions 0 and 3, which is a distance of 3, and that is not more than k)
[1, 0, 1, 1], k = 1 -> True
[1, 2, 3, 1, 2, 3], k = 2 -> False
[1], k = 1 -> False
'''

def containsDuplicateII(nums,k):
    for i in range(len(nums)):
        for j in range(i+1,len(nums)):

            if nums[i]==nums[j] and abs (i-j) <= k:
                return True
    return False

print(containsDuplicateII([1, 2, 3, 1], 3))
print(containsDuplicateII([1, 0, 1, 1], 1))
print(containsDuplicateII([1, 2, 3, 1, 2, 3], 2))
print(containsDuplicateII([1], 1))

