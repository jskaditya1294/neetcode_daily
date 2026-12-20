class Solution:
    def maxSubArray(self, nums: List[int]) -> int:


        summ = 0

        max1 = -float('inf')

        for num in nums:

            summ += num

            max1 = max(max1, summ)


            if summ < 0:
                summ = 0
        
        return max1