class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        sorted_array=sorted(set(nums),reverse=True)
        if len(sorted_array)<3:
            return sorted_array[0]
        return sorted_array[2]