class Solution:
    def pivotArray(self, nums: list[int], pivot: int) -> list[int]:
        low=[]
        equal=[]
        high=[]
        for i in range(0,len(nums)):
            if nums[i] < pivot:
                low.append(nums[i])
            elif nums[i]==pivot:
                equal.append(nums[i])
            else:
                high.append(nums[i])
        return low+equal+high