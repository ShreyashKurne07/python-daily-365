numbers = [1, 3, 5, 2, 2]

'''
Find the index where the sum of elements
on the left equals the sum on the right.

Index: 2
Element: 5
Left sum: 4
Right sum: 4

'''

left_sum = 0
right_sum = sum(numbers)

for i in range(len(numbers)):
        right_sum -= numbers[i]

        if left_sum == right_sum:
                print("Index:",i)
                print("Element:",numbers[i])
                print("Left sum:",left_sum)
                print("Right sum:",right_sum)
                break

        left_sum += numbers[i]
