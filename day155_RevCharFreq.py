word = "hello"

'''
Count frequency of each character

Output:
{'h': 1, 'e': 1, 'l': 2, 'o': 1}
'''

frequency = {}

for ch in word:
        if ch in frequency:
                frequency[ch] += 1
        else:
                frequency[ch] = 1

print(frequency)
