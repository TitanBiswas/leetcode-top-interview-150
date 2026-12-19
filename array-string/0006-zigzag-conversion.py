"""
6. Zigzag Conversion (Medium)
https://leetcode.com/problems/zigzag-conversion/

Approach: Simulate the zigzag: append each character to its row, flipping direction at the top and bottom rows, then join the rows.
Time: O(n)   Space: O(n)
"""


class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1 or numRows >= len(s):
            return s
        rows = [[] for _ in range(numRows)]
        row, step = 0, 1
        for ch in s:
            rows[row].append(ch)
            if row == 0:
                step = 1
            elif row == numRows - 1:
                step = -1
            row += step
        return "".join("".join(r) for r in rows)
