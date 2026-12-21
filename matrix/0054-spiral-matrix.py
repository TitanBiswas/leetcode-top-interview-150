"""
54. Spiral Matrix (Medium)
https://leetcode.com/problems/spiral-matrix/

Approach: Keep four boundaries and walk top row, right column, bottom row, left column, shrinking each boundary after use. Check the boundaries again before the bottom and left passes so a single row or column isn't read twice.
Time: O(m * n)   Space: O(1) extra (output excluded)
"""
from typing import List


class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        res = []
        top, bottom = 0, len(matrix) - 1
        left, right = 0, len(matrix[0]) - 1
        while top <= bottom and left <= right:
            for c in range(left, right + 1):
                res.append(matrix[top][c])
            top += 1
            for r in range(top, bottom + 1):
                res.append(matrix[r][right])
            right -= 1
            if top <= bottom:
                for c in range(right, left - 1, -1):
                    res.append(matrix[bottom][c])
                bottom -= 1
            if left <= right:
                for r in range(bottom, top - 1, -1):
                    res.append(matrix[r][left])
                left += 1
        return res
