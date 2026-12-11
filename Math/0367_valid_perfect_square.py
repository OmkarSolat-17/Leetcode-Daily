# Problem: 367. Valid Perfect Square
# Link: https://leetcode.com/problems/valid-perfect-square/
# Difficulty: Easy
# Pattern: Binary Search
# Time: O(log num)
# Space: O(1)

class Solution(object):
    def isPerfectSquare(self, num):
        if num<2:
            return True
        left = 1
        right = num//2
        while left <= right:
            mid = left + (right-left)//2
            square = mid * mid
            if square == num:
                return True
            elif square > num:
                right = mid - 1
            else:
                left = mid + 1
        return False