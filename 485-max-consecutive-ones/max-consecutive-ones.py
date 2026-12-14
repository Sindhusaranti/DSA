class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        result=0
        max_res=0
        for num in nums:
            if num==0:
                result=0
            else:
                result=result+1
            if max_res<=result:
                max_res=result
        return max_res
                
            
        