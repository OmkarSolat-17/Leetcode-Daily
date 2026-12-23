# Problem: 560. Subarray Sum Equals K
# Link: https://leetcode.com/problems/subarray-sum-equals-k/
# Difficulty: Medium
# Pattern: Prefix Sum / Hash Map
# Time: O(n) average
# Space: O(n)

class Solution(object):
    def subarraySum(self, nums, k):
        prefix_sum = 0
        count = 0
        freq = {0:1}
        for num in nums:
            prefix_sum += num
            needed = prefix_sum - k
            count += freq.get(needed,0)
            freq[prefix_sum] = freq.get(prefix_sum,0) + 1
        return count