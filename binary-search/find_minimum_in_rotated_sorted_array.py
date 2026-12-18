# Problem: Find Minimum in Rotated Sorted Array
# Link: https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/
#
# Approach:
#   Binary search comparing nums[mid] with nums[right]. If nums[mid] is bigger
#   than nums[right], the middle is on the large left part, so the rotation
#   break (the minimum) is after mid: left = mid + 1. Otherwise everything from
#   mid to right is in order, so mid itself could be the minimum: keep it in
#   the range with right = mid. Loop while left < right; when the markers
#   meet, they stand on the minimum, so return nums[left].
#
# Time: O(log n)
# Space: O(1)


class Solution:
    def findMin(self, nums: list[int]) -> int:
        left = 0
        right = len(nums) - 1
        while left < right:
            mid = (left + right) // 2
            if nums[mid] > nums[right]:
                left = mid + 1
            else:
                right = mid
        return nums[left]
