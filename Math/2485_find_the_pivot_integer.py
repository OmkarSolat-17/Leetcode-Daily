# Problem: 2485. Find the Pivot Integer
# Link: https://leetcode.com/problems/find-the-pivot-integer/
# Difficulty: Easy
# Pattern: Math / Arithmetic Series and Square Root
# Time: O(1)
# Space: O(1)

class Solution(object):
    def pivotInteger(self, n):
        total = n * (n + 1) // 2
        x = int(total ** 0.5)
        if x * x == total:
            return x 
        return -1