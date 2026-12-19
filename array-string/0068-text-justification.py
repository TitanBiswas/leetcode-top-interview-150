"""
68. Text Justification (Hard)
https://leetcode.com/problems/text-justification/

Approach: Greedily pack as many words as fit on each line. Spread the extra spaces evenly across gaps, giving the leftmost gaps one more; the last line and single-word lines are left-justified and padded.
Time: O(total characters)   Space: O(maxWidth) per line
"""
from typing import List


class Solution:
    def fullJustify(self, words: List[str], maxWidth: int) -> List[str]:
        res = []
        i, n = 0, len(words)
        while i < n:
            j, length = i, 0
            while j < n and length + len(words[j]) + (j - i) <= maxWidth:
                length += len(words[j])
                j += 1
            gaps = j - i - 1
            if j == n or gaps == 0:
                line = " ".join(words[i:j])
                line += " " * (maxWidth - len(line))
            else:
                spaces = maxWidth - length
                q, r = divmod(spaces, gaps)
                parts = []
                for k in range(i, j - 1):
                    parts.append(words[k] + " " * (q + (1 if k - i < r else 0)))
                parts.append(words[j - 1])
                line = "".join(parts)
            res.append(line)
            i = j
        return res
