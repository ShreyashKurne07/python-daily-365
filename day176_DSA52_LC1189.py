'''
Problem 2: LeetCode 1189: Maximum Number of Balloons

Problem statement: You are given a string text. Each character can be used at most once. Return the maximum number of times 
you can form the word "balloon" using the characters of text.

Expected output:
"nlaebolko" -> 1 (it has one each of b, a and n, and two each of l and o, which is exactly one "balloon")
"loonbalxballpoon" -> 2
"leetcode" -> 0
"balloonballoon" -> 2

Hint for this one: "balloon" needs some letters twice. Think about what that means for your counts.'''
'''my logic is count dictionary words how many time in given string then we need 2 l and o so dividing it byt 2 so we get one balloon word so calculating all count and answer is min of that coz we need 2l and o so diving them by 2 gives perfect.coz if other letters like ban many times but l and o not twice of that then we can't  make balloon word right'''
def maxNoOfBalloons(word):
    counts = {'b':0, 'a':0,'l':0, 'o':0, 'n':0}
    for i in word:
        if i in counts:
            counts[i]+=1;
    return min(counts['b'],
               counts['a'],
               counts['l'] // 2,
               counts['o'] // 2,
               counts['n'])
print(maxNoOfBalloons("nlaebolko"))
print(maxNoOfBalloons("loonbalxballpoon"))
print(maxNoOfBalloons("leetcode"))
print(maxNoOfBalloons("balloonballoon"))

