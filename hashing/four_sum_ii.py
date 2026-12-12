# Problem: 4Sum II
# Link: https://leetcode.com/problems/4sum-ii/
#
# Approach:
#   Split the four arrays into two pairs. First, go through every pair (a, b)
#   from nums1 and nums2 and record in a dictionary how many times each sum
#   a + b occurs. Then go through every pair (c, d) from nums3 and nums4: the
#   four numbers add to 0 exactly when a + b == -(c + d), so look up
#   -(c + d) in the dictionary and add its count to the answer.
#   (Brute force with four nested loops is O(n^4) and far too slow.)
#
# Time: O(n^2)
# Space: O(n^2)


class Solution:
    def fourSumCount(self, nums1: list[int], nums2: list[int], nums3: list[int], nums4: list[int]) -> int:
        sums = {}
        for a in nums1:
            for b in nums2:
                sums[a + b] = sums.get(a + b, 0) + 1
        count = 0
        for c in nums3:
            for d in nums4:
                count += sums.get(-(c + d), 0)
        return count
