# Problem: 1961. Check If String Is a Prefix of Array
# Link: https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/
# Difficulty: Easy
# Pattern: Sequential String Matching
# Time: O(len(s))
# Space: O(1)

class Solution(object):
    def isPrefixString(self, s, words):
        i = 0
        for word in words:
            for ch in word:
                if i == len(s) or s[i] != ch:
                    return False
                i += 1
            if i == len(s):
                return True
        return False