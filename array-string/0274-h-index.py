"""
274. H-Index (Medium)
https://leetcode.com/problems/h-index/

Approach: Sort descending; h is the largest i+1 such that citations[i] >= i+1.
Time: O(n log n)   Space: O(1)
"""
from typing import List


class Solution:
    def hIndex(self, citations: List[int]) -> int:
        citations.sort(reverse=True)
        h = 0
        for i, c in enumerate(citations):
            if c >= i + 1:
                h = i + 1
            else:
                break
        return h
