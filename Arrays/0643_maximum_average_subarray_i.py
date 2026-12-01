# Problem: 643. Maximum Average Subarray I
# Link: https://leetcode.com/problems/maximum-average-subarray-i/
# Difficulty: Easy
# Pattern: Sliding Window (Fixed Size)
# Time: O(n)
# Space: O(k) due to nums[:k] slice
# Runtime: 37 ms (Beats 97.40%) | Memory: 19.21 MB (Beats 10.15%)

class Solution(object):
    def findMaxAverage(self, nums, k):
        avg = sum(nums[:k])
        max_avg = avg
        for i in range(k, len(nums)):
            avg += nums[i] - nums[i-k]
            if avg > max_avg:
                max_avg = avg
        return float(max_avg)/k