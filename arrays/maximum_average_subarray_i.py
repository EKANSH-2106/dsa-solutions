# Problem: Maximum Average Subarray I
# Link: https://leetcode.com/problems/maximum-average-subarray-i/
#
# Approach:
#   Fixed-size sliding window. Every window has exactly k numbers, so the
#   window with the biggest sum also has the biggest average. Compute the sum
#   of the first k numbers, then slide one step at a time: add the number
#   entering on the right (nums[i]) and subtract the number leaving on the
#   left (nums[i - k]). Track the best sum, and divide it by k once at the end.
#   (Brute force: re-add k numbers for every window, O(n * k).)
#
# Time: O(n)
# Space: O(1)


class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        window = sum(nums[:k])
        best = window
        for i in range(k, len(nums)):
            window += nums[i] - nums[i - k]
            best = max(best, window)
        return best / k
