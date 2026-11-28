sentence = "Python programming is easy to learn"

'''
Print:
Longest word
Length of longest word
Shortest word

Longest: programming
Length: 11
Shortest: is

'''

words = sentence.split()

longest = words[0]
shortest = words[0]

for word in words:
        if len(word) > len(longest):
                longest = word

        if len(word) < len(shortest):
                shortest = word

print("Longest:",longest)
print("Length:",len(longest))
print("Shortest:",shortest)
