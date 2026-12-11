class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        left=0
        right=len(numbers)-1
        for i in range(left,right):
            if numbers[left]+numbers[right]==target:
                return left+1,right+1
            elif numbers[left]+numbers[right]>target:
                right=right-1
            elif numbers[left]+numbers[right]<target:
                left=left+1

                
                    


