# Problem: 167. Two Sum II - Input Array Is Sorted
# Link: https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/
# Difficulty: Medium
# Pattern: Two Pointers
# Time: O(n)
# Space: O(1)
# Runtime: 10 ms (Beats 62.09%) | Memory: 14.06 MB (Beats 96.26%)

class Solution(object):
    def twoSum(self, numbers, target):
        left = 0
        right = len(numbers)-1
        while left < right:
            sum = numbers[left] + numbers[right]
            if sum == target:
                return [left+1, right+1]
            elif sum < target:
                left+=1
            else:
                right-=1