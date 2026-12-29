'''
LeetCode 49: Group Anagrams

Problem statement: You are given a list of words. Group together the words that are anagrams of each other (the same letters in a different order). Return a list of the groups. The order of the groups, and the order inside each group, doesn't matter.

Expected output:
["eat", "tea", "tan", "ate", "nat", "bat"] -> [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]] (eat, tea and ate use the same letters, so they form one group)
[""] -> [[""]]
["a"] -> [["a"]]
["abc", "bca", "xyz"] -> [["abc", "bca"], ["xyz"]]'''

def groupAnagrams(strs):
    groups = {}
    for word in strs:
        key = "".join(sorted(word))
        if key in groups:
            groups[key].append(word)
        else:
            groups[key] = [word]

    return list(groups.values())

print(groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
print(groupAnagrams([""]))
print(groupAnagrams(["a"]))
print(groupAnagrams(["abc", "bca", "xyz"]))
