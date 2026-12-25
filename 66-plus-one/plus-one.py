import sys
sys.set_int_max_str_digits(0)
class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        sum=0
        for i in range(0,len(digits)):
            sum=sum*10+digits[i]
        total=sum+1
        total=[int(s) for s in str(total)]
        return(total)
