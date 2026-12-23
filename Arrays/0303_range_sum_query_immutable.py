# Problem: 303. Range Sum Query - Immutable
# Link: https://leetcode.com/problems/range-sum-query-immutable/
# Difficulty: Easy
# Pattern: Prefix Sum
# Time: O(n) initialization, O(1) per sumRange query
# Space: O(n)

class NumArray(object):
    def __init__(self, nums):
        self.prefix = [0] * (len(nums) + 1)
        for i in range(len(nums)):
            self.prefix[i+1] = self.prefix[i] + nums[i]

    def sumRange(self, left, right):
        return self.prefix[right+1] - self.prefix[left]