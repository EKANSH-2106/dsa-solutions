# Problem: Find Smallest Letter Greater Than Target
# Link: https://leetcode.com/problems/find-smallest-letter-greater-than-target/
#
# Approach:
#   Same idea as Search Insert Position, but the letter must be strictly
#   greater than the target, so a letter equal to the target also counts as
#   "too small". If letters[mid] <= target, skip it (left = mid + 1);
#   otherwise skip it too (right = mid - 1) but keep searching the left side
#   for a smaller greater letter. When the loop ends, left is the position of
#   the first letter greater than the target. If left is past the end (no
#   greater letter exists), left % len(letters) wraps it back to position 0.
#
# Time: O(log n)
# Space: O(1)


class Solution:
    def nextGreatestLetter(self, letters: list[str], target: str) -> str:
        left = 0
        right = len(letters) - 1
        while left <= right:
            mid = (left + right) // 2
            if letters[mid] <= target:
                left = mid + 1
            else:
                right = mid - 1
        return letters[left % len(letters)]
