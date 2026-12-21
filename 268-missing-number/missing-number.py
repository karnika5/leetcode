class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n=len(nums)
        expected_sum=n*(n+1)//2
        actual_sum=sum(nums)
        missingNumber=expected_sum - actual_sum
        return missingNumber

        