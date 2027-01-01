# Problem: 374. Guess Number Higher or Lower
# Link: https://leetcode.com/problems/guess-number-higher-or-lower/
# Difficulty: Easy
# Pattern: Binary Search
# Time: O(log n) guess API calls
# Space: O(1)

class Solution(object):
    def guessNumber(self, n):
        left = 1
        right = n
        while left <= right:
            mid = left + (right-left)//2
            res = guess(mid)
            if res == 0:
                return mid
            elif res == 1:
                left = mid + 1
            else:
                right = mid - 1