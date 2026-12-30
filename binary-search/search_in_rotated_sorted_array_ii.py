# Problem: Search in Rotated Sorted Array II
# Link: https://leetcode.com/problems/search-in-rotated-sorted-array-ii/
#
# Approach:
#   Same as Search in Rotated Sorted Array, but the array may contain
#   duplicates, and the answer is True or False. After picking mid, if
#   nums[left], nums[mid] and nums[right] are all equal, we cannot tell which
#   half is sorted, so shrink the range by one from both ends (neither end can
#   be the target, since they equal nums[mid]). Otherwise, find the sorted
#   half: if nums[left] <= nums[mid], the left half is sorted; if the target
#   lies inside it (nums[left] <= target < nums[mid]) keep it, else keep the
#   right half. If the right half is sorted, do the mirror check
#   (nums[mid] < target <= nums[right]). mid has already been checked, so every
#   move skips it (mid - 1 or mid + 1). If the loop ends, return False.
#
# Time: O(log n) typical, O(n) worst case (many duplicates)
# Space: O(1)


class Solution:
    def search(self, nums: list[int], target: int) -> bool:
        left = 0
        right = len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return True
            if nums[left] == nums[mid] == nums[right]:
                left += 1
                right -= 1
            elif nums[left] <= nums[mid]:
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            else:
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1
        return False
