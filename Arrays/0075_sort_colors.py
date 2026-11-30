# Problem: 75. Sort Colors
# Link: https://leetcode.com/problems/sort-colors/
# Difficulty: Medium
# Pattern: Two Pointers (Dutch National Flag / Three-Way Partition)
# Time: O(n)
# Space: O(1)
# Runtime: 0 ms (Beats 100.00%) | Memory: 11.95 MB (Beats 95.96%)

class Solution(object):
    def sortColors(self, nums):
        low = 0
        mid = 0
        high = len(nums) - 1
        while mid <= high:
            if nums[mid] == 0:
                nums[low], nums[mid] = nums[mid], nums[low]
                low += 1
                mid += 1
            elif nums[mid] == 1:
                mid += 1
            else:
                nums[mid], nums[high] = nums[high], nums[mid]
                high -= 1