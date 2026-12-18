"""
134. Gas Station (Medium)
https://leetcode.com/problems/gas-station/

Approach: If total gas < total cost, impossible. Otherwise, whenever the tank goes negative, restart from the next station.
Time: O(n)   Space: O(1)
"""
from typing import List


class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(gas) < sum(cost):
            return -1
        tank = start = 0
        for i in range(len(gas)):
            tank += gas[i] - cost[i]
            if tank < 0:
                start = i + 1
                tank = 0
        return start
