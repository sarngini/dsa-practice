class Solution:
    def search(self, nums: list[int], target: int) -> int:
        """
        think about the different indices and how they cycle/reduce
        meaningful indices choice and make sure to exclude the middle when switching l/r
        """
        l,r = 0,len(nums) -1
        middle = (r-l)//2 + l

        while r >= l:
            if target > nums[middle]:
                l = middle +1
            elif target < nums[middle]:
                r = middle -1
            else: 
                return middle 
            middle = (r-l)//2 + l
        return -1


