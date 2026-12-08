numbers = [2, 4, 6, 1, 3, 5, 7, 2]

'''
Find the longest continuously increasing streak.

Output: 4

Explanation: [1, 3, 5, 7]

'''

count = 1
longest = 1

for i in range(1,len(numbers)):
        if numbers[i] > numbers[i-1]:
                count += 1
        else:
                count = 1

        if count > longest:
                longest = count

print("Output:",longest)
