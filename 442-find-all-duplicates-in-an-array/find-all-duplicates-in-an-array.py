class Solution:
    def findDuplicates(self, nums: list[int]) -> list[int]:
        seen=set()
        unique=[]
        for num in nums:
            if num not in seen:
                seen.add(num)
            else:
                unique.append(num)
        return unique
        