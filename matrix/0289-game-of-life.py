"""
289. Game of Life (Medium)
https://leetcode.com/problems/game-of-life/

Approach: Store the next state in bit 1 while bit 0 still holds the current state, so neighbours are counted from the old board. Then shift every cell right by one.
Time: O(m * n)   Space: O(1)
"""
from typing import List


class Solution:
    def gameOfLife(self, board: List[List[int]]) -> None:
        m, n = len(board), len(board[0])
        for i in range(m):
            for j in range(n):
                live = 0
                for di in (-1, 0, 1):
                    for dj in (-1, 0, 1):
                        if di == 0 and dj == 0:
                            continue
                        x, y = i + di, j + dj
                        if 0 <= x < m and 0 <= y < n and board[x][y] & 1:
                            live += 1
                if board[i][j] & 1:
                    if live in (2, 3):
                        board[i][j] |= 2
                elif live == 3:
                    board[i][j] |= 2
        for i in range(m):
            for j in range(n):
                board[i][j] >>= 1
