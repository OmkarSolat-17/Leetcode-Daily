# Problem: 724. Find Pivot Index
# Link: https://leetcode.com/problems/find-pivot-index/
# Difficulty: Easy
# Pattern: Prefix Sum
# Time: O(n)
# Space: O(1)

class Solution(object):
    def pivotIndex(self, nums):
        total_sum = sum(nums)
        left_sum = 0
        for i in range(len(nums)):
            if left_sum == total_sum - left_sum - nums[i]:
                return i
            left_sum += nums[i]
        return -1