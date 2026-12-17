# Problem: Search in Rotated Sorted Array
# Link: https://leetcode.com/problems/search-in-rotated-sorted-array/
#
# Approach:
#   Binary search, using the fact that after picking mid, at least one half is
#   always a normal sorted stretch. If nums[left] <= nums[mid], the left half
#   is sorted: if the target lies inside it (nums[left] <= target < nums[mid])
#   keep the left half, otherwise keep the right half. Otherwise the right half
#   is sorted: if the target lies inside it (nums[mid] < target <= nums[right])
#   keep the right half, otherwise keep the left half. mid has already been
#   checked, so every move skips it (mid - 1 or mid + 1). If the loop ends
#   without finding the target, return -1.
#
# Time: O(log n)
# Space: O(1)


class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left = 0
        right = len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            if nums[left] <= nums[mid]:
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            else:
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1
        return -1
