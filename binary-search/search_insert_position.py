# Problem: Search Insert Position
# Link: https://leetcode.com/problems/search-insert-position/
#
# Approach:
#   Standard binary search on the sorted array. If nums[mid] equals the target,
#   return mid. If it is smaller, the target can only be to the right
#   (left = mid + 1); otherwise only to the left (right = mid - 1). If the loop
#   ends without finding the target, the markers have crossed, and everything
#   before left is smaller than the target, so left is the position where the
#   target would be inserted.
#
# Time: O(log n)
# Space: O(1)


class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        left = 0
        right = len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return left
