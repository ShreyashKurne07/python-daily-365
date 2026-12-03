numbers = [10, 20, 10, 30, 20, 40, 50]

'''
Print:
Original list
List without duplicates
Total duplicates removed

Original: [10, 20, 10, 30, 20, 40, 50]
Unique: [10, 20, 30, 40, 50]
Removed: 2

'''

unique = []

for num in numbers:
        if num not in unique:
                unique.append(num)

print("Original:",numbers)
print("Unique:",unique)
print("Removed:",len(numbers)-len(unique))
