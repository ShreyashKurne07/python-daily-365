'''
Problem 1: LeetCode 1394: Find Lucky Integer in an Array

Problem statement: You are given a list of numbers. A number is lucky if the number of times it appears equals its own value. 
Return the largest lucky number, or -1 if there is none.

Expected output:
[2, 2, 3, 4] -> 2 (2 appears 2 times, so it is lucky; 3 and 4 appear once each, so they are not)
[1, 2, 2, 3, 3, 3] -> 3
[2, 2, 2, 3, 3] -> -1
[7] -> -1
'''

def luckyInt(nums):
    list1 = [-1]
    for i in nums:
        count = nums.count(i)
        if count == i:
            list1.append(count)
   
    return max(list1)

print(luckyInt([2,2,3,4]))
print(luckyInt([1,2,2,3,3,3]))
print(luckyInt([2,2,2,3,3]))
print(luckyInt([7]))
