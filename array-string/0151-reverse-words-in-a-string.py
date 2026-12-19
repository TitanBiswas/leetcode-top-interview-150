"""
151. Reverse Words in a String (Medium)
https://leetcode.com/problems/reverse-words-in-a-string/

Approach: split() drops leading, trailing and repeated spaces; reverse the word list and join with single spaces.
Time: O(n)   Space: O(n)
"""


class Solution:
    def reverseWords(self, s: str) -> str:
        return " ".join(reversed(s.split()))
