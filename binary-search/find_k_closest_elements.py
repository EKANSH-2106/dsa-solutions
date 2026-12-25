# Problem: Find K Closest Elements
# Link: https://leetcode.com/problems/find-k-closest-elements/
#
# Approach:
#   The array is sorted, so the k closest numbers always form one window of k
#   neighbors, arr[start : start + k]. Binary search over the window's start
#   position (0 to len(arr) - k). For a candidate start mid, compare the first
#   element of the window, arr[mid], with the first element just outside it,
#   arr[mid + k]. If arr[mid + k] is closer to x (x - arr[mid] is bigger than
#   arr[mid + k] - x), the window should slide right: left = mid + 1.
#   Otherwise arr[mid] is at least as close (ties favor the smaller number), so
#   mid might be the best start: keep it with right = mid. Loop while
#   left < right; return the k elements starting at left.
#
# Time: O(log(n - k) + k)
# Space: O(1) extra (not counting the returned list)


class Solution:
    def findClosestElements(self, arr: list[int], k: int, x: int) -> list[int]:
        left = 0
        right = len(arr) - k
        while left < right:
            mid = (left + right) // 2
            if x - arr[mid] > arr[mid + k] - x:
                left = mid + 1
            else:
                right = mid
        return arr[left:left + k]
