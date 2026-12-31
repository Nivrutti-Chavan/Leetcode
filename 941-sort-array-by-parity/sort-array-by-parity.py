class Solution:
    def sortArrayByParity(self, nums: list[int]) -> list[int]:
        low=0
        for i in range(0,len(nums)):
            if nums[i]%2==0:
                nums[low],nums[i]= nums[i],nums[low]
                low += 1
        return nums