word = "aabbcdddee"

'''
Print:
Consecutive repeated characters

Output: ['a', 'b', 'd', 'e']

'''

repeated = []

for i in range(1,len(word)):
        if word[i] == word[i-1]:
                if word[i] not in repeated:
                        repeated.append(word[i])

print("Output:",repeated)
