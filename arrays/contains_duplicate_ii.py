# Problem: Contains Duplicate II
# Link: https://leetcode.com/problems/contains-duplicate-ii/
#
# Approach:
#   Keep a dictionary mapping each number to the latest position where it was
#   seen. For each number x at position i, if x is already in the dictionary
#   and the distance i - last[x] is at most k, a close duplicate exists, so
#   return True. Otherwise update last[x] to the current position i (a closer
#   copy is always better for later checks). If the loop finishes, return False.
#
# Time: O(n)
# Space: O(n)


class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        last = {}
        for i, x in enumerate(nums):
            if x in last and i - last[x] <= k:
                return True
            last[x] = i
        return False
