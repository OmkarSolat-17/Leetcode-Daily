# Problem: 704. Binary Search
# Link: https://leetcode.com/problems/binary-search/
# Difficulty: Easy
# Pattern: Binary Search
# Time: O(log n)
# Space: O(1)
# Runtime: 0 ms (Beats 100.00%) | Memory: 12.98 MB (Beats 87.80%)

class Solution(object):
    def search(self, nums, target):
        low = 0
        high = len(nums)-1
        while low <= high:
            mid = low + (high-low)//2
            if nums[mid] == target:
                return mid
            elif target > nums[mid]:
                low = mid+1
            else:
                high = mid-1
        return -1