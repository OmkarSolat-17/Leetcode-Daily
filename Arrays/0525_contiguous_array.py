# Problem: 525. Contiguous Array
# Link: https://leetcode.com/problems/contiguous-array/
# Difficulty: Medium
# Pattern: Prefix Sum / Hash Map (First Occurrence)
# Time: O(n) average
# Space: O(n)

class Solution(object):
    def findMaxLength(self, nums):
        prefix_sum = 0
        max_length = 0
        seen = {0:-1}
        for i in range(len(nums)):
            num = -1 if nums[i] == 0 else 1
            prefix_sum += num
            if prefix_sum in seen:
                max_length = max(max_length, i - seen[prefix_sum])
            else:
                seen[prefix_sum] = i
        return max_length