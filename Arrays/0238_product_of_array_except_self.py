# Problem: 238. Product of Array Except Self
# Link: https://leetcode.com/problems/product-of-array-except-self/
# Difficulty: Medium
# Pattern: Prefix and Suffix Products
# Time: O(n)
# Space: O(1) auxiliary, O(n) including output

class Solution(object):
    def productExceptSelf(self, nums):
        n = len(nums)
        res = [1] * n
        prefix = 1
        suffix = 1
        for i in range(n):
            res[i] = prefix
            prefix *= nums[i]
        for i in range(n - 1, -1, -1):
            res[i] *= suffix
            suffix *= nums[i]
        return res