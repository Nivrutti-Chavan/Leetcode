class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        new_arr=[]

        for i in range(0,len(nums)):
            if nums[i] !=val:
                new_arr.append(nums[i])
        nums[:len(new_arr)] = new_arr
        return len(new_arr)