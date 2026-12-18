# Problem: 1876. Substrings of Size Three with Distinct Characters
# Link: https://leetcode.com/problems/substrings-of-size-three-with-distinct-characters/
# Difficulty: Easy
# Pattern: Sliding Window / Hash Set
# Time: O(n)
# Space: O(1) (window contains at most three characters)

class Solution(object):
    def countGoodSubstrings(self, s):
        count = 0
        seen = set()
        left = 0
        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left += 1
            seen.add(s[right])
            if right - left + 1 == 3:
                count += 1
                seen.remove(s[left])
                left += 1
        return count