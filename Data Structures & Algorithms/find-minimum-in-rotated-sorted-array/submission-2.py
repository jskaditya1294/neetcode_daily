class Solution:
    def findMin(self, arr: List[int]) -> int:


        low = 0

        ans = float('inf')

        high = len(arr) - 1

        while(low <= high):

            mid = low + (high - low)//2

            if(arr[low] <= arr[mid]):
                ans = min(ans, arr[low])
                low = mid + 1
            
            else:
                ans = min(ans, arr[mid])
                high = mid - 1
        return ans