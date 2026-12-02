# Problem: 14. Longest Common Prefix
# Link: https://leetcode.com/problems/longest-common-prefix/
# Difficulty: Easy
# Pattern: Vertical Scanning
# Time: O(n * m), n = number of strings, m = length of first string
# Space: O(n + m) including strs[1:] and returned prefix slices
# Runtime: 2 ms (Beats 35.03%) | Memory: 12.48 MB (Beats 13.48%)

class Solution(object):
    def longestCommonPrefix(self, strs):
        str1 = strs[0]
        for i in range(len(str1)):
            for s in strs[1:]:
                if i == len(s) or str1[i] != s[i]:
                    return str1[:i]
        return str1