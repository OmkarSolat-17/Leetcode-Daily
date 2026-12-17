# Problem: 1343. Number of Sub-arrays of Size K and Average Greater than or Equal to Threshold
# Link: https://leetcode.com/problems/number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold/
# Difficulty: Medium
# Pattern: Sliding Window (Fixed Size)
# Time: O(n)
# Space: O(k) due to arr[:k]

class Solution(object):
    def numOfSubarrays(self, arr, k, threshold):
        count = 0
        min_sum = k * threshold
        window_sum = sum(arr[:k])
        if window_sum >= min_sum:
            count += 1
        for i in range(k, len(arr)):
            window_sum += arr[i] - arr[i-k]
            if window_sum >= min_sum:
                count += 1
        return count