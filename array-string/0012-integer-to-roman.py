"""
12. Integer to Roman (Medium)
https://leetcode.com/problems/integer-to-roman/

Approach: Greedy over value/symbol pairs, including subtractive forms (900, 400, 90...).
Time: O(1)   Space: O(1)
"""
from typing import List


class Solution:
    def intToRoman(self, num: int) -> str:
        pairs = [(1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'),
                 (100, 'C'), (90, 'XC'), (50, 'L'), (40, 'XL'),
                 (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')]
        res = []
        for val, sym in pairs:
            while num >= val:
                res.append(sym)
                num -= val
        return ''.join(res)
