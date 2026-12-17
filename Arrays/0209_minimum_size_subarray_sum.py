# Problem: 209. Minimum Size Subarray Sum
# Link: https://leetcode.com/problems/minimum-size-subarray-sum/
# Difficulty: Medium
# Pattern: Sliding Window (Variable Size)
# Time: O(n)
# Space: O(1)

class Solution(object):
    def minSubArrayLen(self, target, nums):
        left = 0
        window_sum = 0
        min_length = float("inf")

        for right in range(len(nums)):
            window_sum += nums[right]
            while window_sum >= target:
                min_length = min(min_length, right - left + 1)
                window_sum -= nums[left]
                left += 1
                
        if min_length == float("inf"):
            return 0
        return min_length