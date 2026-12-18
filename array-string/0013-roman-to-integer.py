"""
13. Roman to Integer (Easy)
https://leetcode.com/problems/roman-to-integer/

Approach: Add each symbol's value, but subtract it when a larger symbol follows (IV, IX, XL...).
Time: O(n)   Space: O(1)
"""
from typing import List


class Solution:
    def romanToInt(self, s: str) -> int:
        v = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
        total = 0
        for i, ch in enumerate(s):
            if i + 1 < len(s) and v[ch] < v[s[i + 1]]:
                total -= v[ch]
            else:
                total += v[ch]
        return total
