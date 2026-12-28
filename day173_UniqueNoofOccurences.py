'''
**LeetCode 1207: Unique Number of Occurrences**

**Problem statement:** You are given a list of numbers. Count how many times each number appears. Return True if every number has a **different** count from all the others, otherwise return False. This is the frequency-hashmap pattern.

**Expected output:**\
[1, 2, 2, 1, 1, 3] -> True (1 appears 3 times, 2 appears 2 times, 3 appears 1 time, and 3, 2, 1 are all different)\
[1, 2] -> False\
[-3, 0, 1, -3, 1, 1, 1, -3, 10, 0] -> True\
[5] -> True
'''

def uniqueOccurrences(arr):
    freq = {}

    for i in arr:
        freq[i] = freq.get(i, 0) + 1

    count = list(freq.values())

    return len(count) == len(set(count))


print(uniqueOccurrences([1, 2, 2, 1, 1, 3]))
print(uniqueOccurrences([1, 2]))
print(uniqueOccurrences([-3, 0, 1, -3, 1, 1, 1, -3, 10, 0]))
print(uniqueOccurrences([5]))
