# Problem: Find All Numbers Disappeared in an Array
# Link: https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array/
#
# Approach:
#   Put all the numbers of nums into a set for instant lookups. Then go through
#   every number from 1 to n (n = len(nums)) and collect the ones that are not
#   in the set. Those are the numbers that disappeared.
#   (An O(1) extra space version exists: mark each seen number by making the
#   value at its position negative, then collect positions that stayed positive.)
#
# Time: O(n)
# Space: O(n)


class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        seen = set(nums)
        result = []
        for num in range(1, len(nums) + 1):
            if num not in seen:
                result.append(num)
        return result
