# Problem: 49. Group Anagrams
# Link: https://leetcode.com/problems/group-anagrams/
# Difficulty: Medium
# Pattern: Hashing / Sorted String Keys
# Time: O(n * k log k), n = number of strings, k = maximum string length
# Space: O(n * k + k) including stored keys, groups, and sorting temporary space

class Solution(object):
    def groupAnagrams(self, strs):
        d = {}
        for s in strs:
            sorted_s = "".join(sorted(s))
            if sorted_s not in d:
                d[sorted_s] = [s]
            else:
                d[sorted_s].append(s)
        return list(d.values())
