# Problem: 11. Container With Most Water
# Link: https://leetcode.com/problems/container-with-most-water/
# Difficulty: Medium
# Pattern: Two Pointers
# Time: O(n)
# Space: O(1)

class Solution(object):
    def maxArea(self, height):
        left = 0
        right = len(height)-1
        max_area = 0
        while left < right:
            width = right - left
            if height[left] < height[right]:
                area = width * height[left]
                left+=1
            else:
                area = width * height[right]
                right-=1
            if area > max_area:
                max_area = area
        return max_area