# Problem: 1004. Max Consecutive Ones III
# Link: https://leetcode.com/problems/max-consecutive-ones-iii/
# Difficulty: Medium
# Pattern: Sliding Window (Variable Size)
# Time: O(n)
# Space: O(1)

class Solution(object):
    def longestOnes(self, nums, k):
        left = 0
        zeros = 0
        max_length = 0
        for right in range(len(nums)):
            if nums[right] == 0:
                zeros += 1
            while zeros > k:
                if nums[left] == 0:
                    zeros -= 1
                left += 1
            max_length = max(max_length, right - left + 1)
        return max_length