class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        freq={}
        res=0
        for x in nums:
            freq[x]=freq.get(x,0)+1
        for value in freq.values():
            if value>1:
                res=res+value*(value-1)//2
        return res


        