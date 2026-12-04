number = 5832

'''
Print:
Sum of all digits
Count of digits

Sum: 18
Count: 4

'''

total = 0
count = 0

for digit in str(number):
        total += int(digit)
        count += 1

print("Sum:",total)
print("Count:",count)
