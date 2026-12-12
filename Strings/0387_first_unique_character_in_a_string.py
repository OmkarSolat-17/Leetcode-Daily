# Problem: 387. First Unique Character in a String
# Link: https://leetcode.com/problems/first-unique-character-in-a-string/
# Difficulty: Easy
# Pattern: Hashing / Frequency Map
# Time: O(n)
# Space: O(1) for the fixed lowercase English alphabet

class Solution(object):
    def firstUniqChar(self, s):
        counts = {}
        for ch in s:
            counts[ch] = counts.get(ch, 0) + 1

        for i, ch in enumerate(s):
            if counts[ch] == 1:
                return i

        return -1