# Problem: 35. Search Insert Position
# Link: https://leetcode.com/problems/search-insert-position/
# Difficulty: Easy
# Pattern: Binary Search
# Time: O(log n)
# Space: O(1)
# Runtime: 0 ms (Beats 100.00%) | Memory: 12.64 MB (Beats 67.70%)

class Solution(object):
    def searchInsert(self, nums, target):
        low = 0
        high = len(nums)-1
        while low <= high:
            mid = low + (high-low)//2
            if nums[mid] == target:
                return mid
            elif nums[mid] > target:
                high = mid-1
            else:
                low = mid+1
        return low