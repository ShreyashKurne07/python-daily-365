sentence = "The cat and the hat"

'''
Count each word and find most repeated word.

Output:
{'the': 2, 'cat': 1, 'and': 1, 'hat': 1}
Most repeated: the (2)
'''

words = sentence.lower().split()
frequency = {}

for word in words:
        if word in frequency:
                frequency[word] += 1
        else:
                frequency[word] = 1

most_repeated = ""
highest = 0

for word,count in frequency.items():
        if count > highest:
                highest = count
                most_repeated = word

print(frequency)
print("Most repeated:",most_repeated,"("+str(highest)+")")
