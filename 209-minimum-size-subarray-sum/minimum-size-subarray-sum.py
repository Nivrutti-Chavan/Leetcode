import math
class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        low =0
        high=0
        sum=0

        result =  float('inf')

        while(high < len(nums)):
            sum = sum+nums[high]

            while(sum>=target):
                size = high - low + 1
                result = min(size,result)
                sum=sum-nums[low]
                low += 1
            high += 1
        if result == float('inf'):
            return 0
        else:
            return result
                
