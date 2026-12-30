'''
LeetCode 451: Sort Characters By Frequency

Problem statement: You are given a string s. Sort its characters in decreasing order based on how frequently they appear. 
If a character appears more times, it should come first in the output. Return the sorted string. If multiple answers are possible, return any of them.

Expected output:
"tree" -> "eert" (e appears twice, so it comes first, followed by t and r)
"cccaaa" -> "cccaaa" (c and a both appear three times, so either order is valid)
"Aabb" -> "bbAa" (b appears twice, while A and a appear once)'''

def sortbyFreq(nums):
    list1 = ""

    list2 = []

    for i in nums:
        if i not in list2:
            count = nums.count(i)
            list2.append(i)

            for j in range(len(nums)):
                if count > nums.count(nums[j]):
                    continue

            list1 += i * count

    return list1


print(sortbyFreq("tree"))
print(sortbyFreq("cccaaa"))
print(sortbyFreq("Aabb"))
