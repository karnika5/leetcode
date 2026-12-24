class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        l=0
        zero=0
        max_len=0
        for r in range(len(nums)):
            if nums[r]==0:
                zero+=1
            while zero>k:
                if nums[l]==0:
                    zero-=1
                l+=1
            length=r-l+1
            max_len=max(max_len,length)
        return max_len
        