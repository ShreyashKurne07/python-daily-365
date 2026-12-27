'''
LeetCode 977: Squares of a Sorted Array

Problem statement: You are given a list sorted in increasing order, and it can contain negative numbers.
Return a new list with the square of each number, also sorted in increasing order. Don’t use sort().

Expected output:
[-4, -1, 0, 3, 10] -> [0, 1, 9, 16, 100] (the squares are 16, 1, 0, 9, 100, which sorted give 0, 1, 9, 16, 100)
[-7, -3, 2, 3, 11] -> [4, 9, 9, 49, 121]
[1, 2, 3] -> [1, 4, 9]
[-3, -2, -1] -> [1, 4, 9]'''

def sortedSquares(nums):
    arraylist = []
    left = 0
    right = len(nums) - 1

    while left <= right:
        left_sq = nums[left] * nums[left]
        right_sq = nums[right] * nums[right]

        if left_sq > right_sq:
            arraylist.append(left_sq)
            left += 1
        else:
            arraylist.append(right_sq)
            right -= 1
    arraylist.reverse()

    return arraylist
print(sortedSquares([-4, -1, 0, 3, 10]))
print(sortedSquares([-7,-3,2,3,11]))
print(sortedSquares([1,2,3]))
print(sortedSquares([-3,-2,-1]))
