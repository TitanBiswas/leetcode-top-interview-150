"""
48. Rotate Image (Medium)
https://leetcode.com/problems/rotate-image/

Approach: A 90-degree clockwise rotation equals a transpose followed by reversing each row, both done in place.
Time: O(n^2)   Space: O(1)
"""
from typing import List


class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)
        for i in range(n):
            for j in range(i + 1, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
        for row in matrix:
            row.reverse()
