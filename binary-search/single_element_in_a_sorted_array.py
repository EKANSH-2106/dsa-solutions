# Problem: Single Element in a Sorted Array
# Link: https://leetcode.com/problems/single-element-in-a-sorted-array/
#
# Approach:
#   Binary search using the position of pairs. Before the single element,
#   every pair starts at an even position; after it, every pair starts at an
#   odd position (everything shifts by one). If mid is odd, step back to
#   mid - 1 so mid points at the possible start of a pair. If nums[mid] equals
#   nums[mid + 1], the pair is lined up, so the single element is to the right
#   of this pair: left = mid + 2. Otherwise something has shifted, so the
#   single element is at mid or to the left: keep mid in the range with
#   right = mid. Loop while left < right; when the markers meet, they stand on
#   the single element.
#
# Time: O(log n)
# Space: O(1)


class Solution:
    def singleNonDuplicate(self, nums: list[int]) -> int:
        left = 0
        right = len(nums) - 1
        while left < right:
            mid = (left + right) // 2
            if mid % 2 == 1:
                mid -= 1
            if nums[mid] == nums[mid + 1]:
                left = mid + 2
            else:
                right = mid
        return nums[left]
