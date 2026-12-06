# Problem: 392. Is Subsequence
# Link: https://leetcode.com/problems/is-subsequence/
# Difficulty: Easy
# Pattern: Two Pointers
# Time: O(len(t))
# Space: O(1)

class Solution(object):
    def isSubsequence(self, s, t):
        left = 0
        right = 0
        while left < len(s) and right < len(t):
            if s[left] == t[right]:
                left += 1    
            right += 1
        return left == len(s)