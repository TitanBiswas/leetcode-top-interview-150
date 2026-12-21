"""
36. Valid Sudoku (Medium)
https://leetcode.com/problems/valid-sudoku/

Approach: One set per row, column and 3x3 box; box index is (r // 3) * 3 + c // 3. Any digit already present in its row, column or box means the board is invalid.
Time: O(81) = O(1)   Space: O(81) = O(1)
"""
from typing import List


class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]
        for r in range(9):
            for c in range(9):
                v = board[r][c]
                if v == '.':
                    continue
                b = (r // 3) * 3 + c // 3
                if v in rows[r] or v in cols[c] or v in boxes[b]:
                    return False
                rows[r].add(v)
                cols[c].add(v)
                boxes[b].add(v)
        return True
