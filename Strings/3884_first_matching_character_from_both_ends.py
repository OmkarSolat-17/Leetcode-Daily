# Problem: 3884. First Matching Character From Both Ends
# Link: https://leetcode.com/problems/first-matching-character-from-both-ends/
# Difficulty: Easy
# Pattern: Two Pointers
# Time: O(n)
# Space: O(1)

class Solution(object):
    def firstMatchingIndex(self, s):
        left = 0
        right = len(s)-1
        while left <= right:
            if s[left] == s[right]:
                return left
            left += 1
            right -= 1
        return -1
