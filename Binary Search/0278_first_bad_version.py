# Problem: 278. First Bad Version
# Link: https://leetcode.com/problems/first-bad-version/
# Difficulty: Easy
# Pattern: Binary Search (First True)
# Time: O(log n) API calls
# Space: O(1)

class Solution(object):
    def firstBadVersion(self, n):
        left = 1
        right = n
        while left < right:
            mid = left + (right-left)//2
            if isBadVersion(mid):
                right = mid
            else:
                left = mid + 1
        return left