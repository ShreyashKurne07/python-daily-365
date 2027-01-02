'''
Problem 2: LeetCode 560: Subarray Sum Equals K (Medium, and your first prefix-sum problem)

Problem statement: You are given a list nums (it can contain negative numbers) and a number k. 
Return how many continuous subarrays have a sum equal to k.

Expected output:
[1, 1, 1], k = 2 -> 2 (the subarrays [1,1] at positions 0-1 and at positions 1-2 both sum to 2)
[1, 2, 3], k = 3 -> 2
[1, -1, 0], k = 0 -> 3
[3], k = 3 -> 1
'''

def SubarrSumEqualsK(nums,k):
    totalSumEqualsK = 0
    
    for i in range(len(nums)):
        for last in range(i,len(nums)):
            subarray = nums[i:last +1]
            if sum(subarray) == k:
                totalSumEqualsK += 1
        
    return totalSumEqualsK

print(SubarrSumEqualsK([1,1,1],2))
print(SubarrSumEqualsK([1,2,3],3))
print(SubarrSumEqualsK([1,-1,0],0))
print(SubarrSumEqualsK([3],3))

