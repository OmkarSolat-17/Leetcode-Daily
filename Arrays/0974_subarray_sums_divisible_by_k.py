# Problem: 974. Subarray Sums Divisible by K
# Link: https://leetcode.com/problems/subarray-sums-divisible-by-k/
# Difficulty: Medium
# Pattern: Prefix Sum / Remainder Frequency Map
# Time: O(n) average
# Space: O(min(n + 1, k))

class Solution(object):
    def subarraysDivByK(self, nums, k):
        prefix_sum = 0
        count = 0
        freq = {0:1}
        for num in nums:
            prefix_sum += num
            remainder = prefix_sum % k
            count += freq.get(remainder,0)
            freq[remainder] = freq.get(remainder,0) + 1
        return count