'''
LeetCode 917: Reverse Only Letters

Problem statement: You are given a string. Reverse only the English letters. Every non-letter character
(digits, dashes, symbols) stays at exactly the same position. Return the new string.

Expected output:
“ab-cd” -> “dc-ba” (the letters a b c d are reversed to d c b a, and the dash stays at position 2)
“a-bC-dEf-ghIj” -> “j-Ih-gfE-dCba”
“Test1ng-Leet=code-Q!” -> “Qedo1ct-eeLg=ntse-T!”
“7_28]” -> “7_28]”
'''

def reverseLetters(s):
    chars = list(s)
    left = 0
    right = len(chars) - 1

    while left < right:
        if not chars[left].isalpha():
            left += 1
        elif not chars[right].isalpha():
            right -= 1
        else:
            chars[left], chars[right] = chars[right], chars[left]
            left += 1
            right -= 1
    return "".join(chars)

print(reverseLetters("ab-cd"))
print(reverseLetters("a-bC-dEf-ghIj"))
print(reverseLetters("Test1ng-Leet=code-Q!"))
print(reverseLetters("7_28]"))
