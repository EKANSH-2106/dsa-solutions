# Problem: Find Peak Element
# Link: https://leetcode.com/problems/find-peak-element/
#
# Approach:
#   Binary search by following the slope. Compare nums[mid] with its right
#   neighbor nums[mid + 1]. If nums[mid] < nums[mid + 1], the ground is rising
#   to the right, so a peak must exist on the right (the array ends at
#   negative infinity) and mid itself cannot be one: left = mid + 1.
#   Otherwise the ground is falling, so mid itself might be a peak or one
#   exists on the left: keep mid in the range with right = mid. Loop while
#   left < right; when the markers meet, they stand on a peak, so return left.
#   A peak always exists, so there is no "not found" case.
#
# Time: O(log n)
# Space: O(1)


class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        left = 0
        right = len(nums) - 1
        while left < right:
            mid = (left + right) // 2
            if nums[mid] < nums[mid + 1]:
                left = mid + 1
            else:
                right = mid
        return left
