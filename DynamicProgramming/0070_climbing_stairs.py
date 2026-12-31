# Problem: 70. Climbing Stairs
# Link: https://leetcode.com/problems/climbing-stairs/
# Difficulty: Easy
# Pattern: Dynamic Programming / Fibonacci (Rolling Variables)
# Time: O(n)
# Space: O(1)

class Solution(object):
    def climbStairs(self, n):
        curr = 1
        prev = 0
        for _ in range(n):
            curr, prev = curr + prev, curr
        return curr