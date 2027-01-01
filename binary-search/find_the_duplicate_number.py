# Problem: Find the Duplicate Number
# Link: https://leetcode.com/problems/find-the-duplicate-number/
#
# Approach:
#   Binary search over the values 1..n, not over positions (the array is
#   unsorted and must not be modified). For a middle value mid, count how many
#   elements of nums are <= mid. With no duplicate there would be exactly mid
#   such elements, so if the count is more than mid, too many numbers are
#   squeezed into 1..mid (pigeonhole principle) and the duplicate is in that
#   range: keep mid with right = mid. Otherwise the duplicate is above mid:
#   left = mid + 1. Loop while left < right; when the markers meet, left is the
#   duplicate.
#
# Time: O(n log n)
# Space: O(1)


class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        left = 1
        right = len(nums) - 1
        while left < right:
            mid = (left + right) // 2
            count = 0
            for x in nums:
                if x <= mid:
                    count += 1
            if count > mid:
                right = mid
            else:
                left = mid + 1
        return left
