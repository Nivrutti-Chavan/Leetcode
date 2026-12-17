
#[-4, -1, -1, 0, 1, 2]
class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        i=0
        arr=[]
        
        for i in range(0,len(nums)-1):
            left=i+1
            right=len(nums)-1
            if i > 0 and nums[i] == nums[i-1]:
                continue
            while left < right:
                if nums[left]+nums[right]== -nums[i]:
                    arr.append([nums[i], nums[left], nums[right]]) 
                    left=left+1
                    right=right-1

                    while left < right and nums[left] == nums[left-1]:
                        left=left+1

                    while left < right and nums[right] == nums[right+1]:
                        right=right-1

                elif nums[left]+nums[right] < -nums[i]:
                    left=left+1
                elif nums[left]+nums[right] > -nums[i]:
                    right=right-1
            
        return arr

                