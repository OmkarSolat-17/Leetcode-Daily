# Problem: 69. Sqrt(x)
# Link: https://leetcode.com/problems/sqrtx/
# Difficulty: Easy
# Pattern: Binary Search
# Time: O(log x) under Python 2 integer division
# Space: O(1)

class Solution(object):
    def mySqrt(self, x):
        if x < 2:
            return x
        low = 1
        high = x//2
        while low <= high:
            mid = low + (high - low)/2
            if mid * mid == x:
                return mid
            elif mid * mid < x:
                low = mid + 1
            else:
                high = mid - 1
        return high