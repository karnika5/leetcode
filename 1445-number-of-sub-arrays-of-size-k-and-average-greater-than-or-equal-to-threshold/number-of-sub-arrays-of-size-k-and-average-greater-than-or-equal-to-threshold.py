class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        res=0
        wsum=(sum(arr[:k]))
        avg=wsum/k
        if avg>=threshold:
            res+=1
        
        for i in range(k,len(arr)):
            wsum=wsum-arr[i-k]+arr[i]
            avg=wsum/k
            if avg>=threshold:
                res+=1
        return res


        