numbers = [10, 5, 20, 8]

'''
Revision of Find second largest distinct number without sort() or max().

Output: 10
'''

largest = None
second_largest = None

for num in numbers:
        if largest == None or num > largest:
                second_largest = largest
                largest = num

        elif num != largest and (second_largest == None or num > second_largest):
                second_largest = num

print(second_largest)
