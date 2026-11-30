class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        count=0
        for i in range(len(nums)):
            current=0
            for j in range(i,len(nums)):
                current+=nums[j]
                if current == k:
                    count+=1
        return count



class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        count = 0
        prefix_sum = 0
        freq = {0: 1}

        for num in nums:
            prefix_sum += num
            count += freq.get(prefix_sum - k, 0)
            freq[prefix_sum] = freq.get(prefix_sum, 0) + 1

        return count
