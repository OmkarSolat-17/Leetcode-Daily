# Problem: 268. Missing Number
# Link: https://leetcode.com/problems/missing-number/
# Difficulty: Easy
# Pattern: Math / Arithmetic Series
# Time: O(n)
# Space: O(1)

class Solution(object):
    def missingNumber(self, nums):
        n = len(nums)
        total_sum = n*(n+1)//2
        return total_sum - sum(nums)