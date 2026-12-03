# Problem: 136. Single Number
# Link: https://leetcode.com/problems/single-number/
# Difficulty: Easy
# Pattern: Bit Manipulation / XOR
# Time: O(n)
# Space: O(1)
# Runtime: 1 ms (Beats 86.71%) | Memory: 13.68 MB (Beats 78.38%)

class Solution(object):
    def singleNumber(self, nums):
        ans = 0
        for num in nums:
            ans ^= num
        return ans