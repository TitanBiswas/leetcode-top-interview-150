"""
58. Length of Last Word (Easy)
https://leetcode.com/problems/length-of-last-word/

Approach: Scan from the end: skip trailing spaces, then count characters until the next space.
Time: O(n)   Space: O(1)
"""


class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        i = len(s) - 1
        while i >= 0 and s[i] == ' ':
            i -= 1
        length = 0
        while i >= 0 and s[i] != ' ':
            length += 1
            i -= 1
        return length
