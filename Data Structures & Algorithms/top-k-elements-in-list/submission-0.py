class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:


        dict1 = {}

        for i in range(len(nums)):

            if nums[i] in dict1:
                dict1[nums[i]] = dict1[nums[i]] + 1
                
            else:
                dict1[nums[i]] = 1
        

        res = []

        res = sorted(dict1, key=dict1.get, reverse=True)

        return res[:k]
            
        
