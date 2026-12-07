# Problem: 682. Baseball Game
# Link: https://leetcode.com/problems/baseball-game/
# Difficulty: Easy
# Pattern: Stack / Simulation
# Time: O(n)
# Space: O(n)

class Solution(object):
    def calPoints(self, operations):
        stack = []
        for i in operations:
            if i == 'C':
                stack.pop()
            elif i == 'D':
                stack.append(stack[-1] * 2)
            elif i == "+":
                stack.append(stack[-1] + stack[-2])
            else:
                stack.append(int(i))
        return sum(stack)