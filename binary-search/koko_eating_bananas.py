# Problem: Koko Eating Bananas
# Link: https://leetcode.com/problems/koko-eating-bananas/
#
# Approach:
#   Binary search over the possible eating speeds 1..max(piles), not over an
#   array. The check "can Koko finish within h hours at speed mid?" flips
#   exactly once (slow speeds fail, fast speeds work), so we want the first
#   speed that works. The hours for one pile at speed mid are
#   ceil(pile / mid), computed with whole-number math as
#   (pile + mid - 1) // mid. If the total hours is at most h, mid works and
#   could be the smallest, so keep it (right = mid). Otherwise it is too slow
#   (left = mid + 1). Loop while left < right; when the markers meet, left is
#   the smallest working speed.
#
# Time: O(n log m)  (n = number of piles, m = max(piles))
# Space: O(1)


class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        left = 1
        right = max(piles)
        while left < right:
            mid = (left + right) // 2
            hours = 0
            for pile in piles:
                hours += (pile + mid - 1) // mid
            if hours <= h:
                right = mid
            else:
                left = mid + 1
        return left
