# Problem: 128. Longest Consecutive Sequence
# Link: https://leetcode.com/problems/longest-consecutive-sequence/
# Difficulty: Medium
# Pattern: Hashing / Sequence Start Detection
# Time: O(n) average
# Space: O(n)

class Solution(object):
    def longestConsecutive(self, nums):
        num_set = set(nums)
        longest = 0
        
        for num in num_set:
            if num - 1 not in num_set:
                curr_num = num
                streak = 1
                
                while curr_num + 1 in num_set:
                    curr_num += 1
                    streak += 1
                    
                if streak > longest:
                    longest = streak
                    
        return longest