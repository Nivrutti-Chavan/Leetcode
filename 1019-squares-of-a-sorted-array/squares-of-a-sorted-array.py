class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        neg=[]
        pos=[]
        total = []

        for i in  range(0,len(nums)):
            if nums[i] < 0:
                neg.append(nums[i]) 
            else:
                pos.append(nums[i])

        for i in range(0,len(neg)):
            neg[i] = neg[i]**2
        neg.reverse()
        for i in range(0,len(pos)):
            pos[i] = pos[i]**2

        total = neg + pos

        total.sort()

        return total

        
        
         