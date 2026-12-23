class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        wsum=sum(nums[:k])
        max_sum=wsum
        for i in range(k,len(nums)):
            wsum=wsum-nums[i-k]+nums[i]
            max_sum=max(max_sum,wsum)
        return max_sum/k

     
        
        