# Problem: 2053. Kth Distinct String in an Array
# Link: https://leetcode.com/problems/kth-distinct-string-in-an-array/
# Difficulty: Easy
# Pattern: Hashing / Frequency Map
# Time: O(n * L) average, L = maximum string length
# Space: O(n) dictionary entries

class Solution(object):
    def kthDistinct(self, arr, k):
        counts = {}
        for s in arr:
            counts[s] = counts.get(s,0) + 1
        for s in arr:
            if counts[s] == 1:
                k -= 1
                if k == 0:
                    return s
        return ""