# Problem: 904. Fruit Into Baskets
# Link: https://leetcode.com/problems/fruit-into-baskets/
# Difficulty: Medium
# Pattern: Sliding Window / Frequency Map (At Most Two Distinct)
# Time: O(n)
# Space: O(1) (at most three distinct fruit types temporarily)

class Solution(object):
    def totalFruit(self, fruits):
        seen = {}
        max_length = 0
        left = 0
        for right in range(len(fruits)):
            seen[fruits[right]] = seen.get(fruits[right],0) + 1
            while len(seen) > 2:
                seen[fruits[left]] -= 1
                if seen[fruits[left]] == 0:
                    del seen[fruits[left]]
                left += 1
            max_length = max(max_length, right - left + 1)
        return max_length