class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:


        dict1 = {}

        for i in range(len(nums)):

            if nums[i] in dict1:
                dict1[nums[i]] = dict1[nums[i]] + 1
                
            else:
                dict1[nums[i]] = 1
        

        res = []

        for key, value in sorted(dict1.items(), key=lambda x: x[1], reverse=True):
            res.append(key)

        return res[:k]
            
        
