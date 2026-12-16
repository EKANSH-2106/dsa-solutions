# Problem: Find First and Last Position of Element in Sorted Array
# Link: https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/
#
# Approach:
#   Run binary search twice. A normal binary search stops at any copy of the
#   target, so each run keeps going after a match to find a boundary:
#   find_first saves mid on a match and keeps searching the left half
#   (right = mid - 1) to find an earlier copy; find_last saves mid on a match
#   and keeps searching the right half (left = mid + 1) to find a later copy.
#   Both return -1 if the target is never found, giving [-1, -1].
#
# Time: O(log n)
# Space: O(1)


class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        def find_first():
            left = 0
            right = len(nums) - 1
            ans = -1
            while left <= right:
                mid = (left + right) // 2
                if nums[mid] == target:
                    ans = mid
                    right = mid - 1
                elif nums[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1
            return ans

        def find_last():
            left = 0
            right = len(nums) - 1
            ans = -1
            while left <= right:
                mid = (left + right) // 2
                if nums[mid] == target:
                    ans = mid
                    left = mid + 1
                elif nums[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1
            return ans

        return [find_first(), find_last()]
