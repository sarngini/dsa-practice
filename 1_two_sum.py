class Solution:
    def twoSumfirst(self, nums: list[int], target: int) -> list[int]:
        ## initial solution: works, but is time-intensive (O(n^2))
        index1 = 0
        index2 = 1
        for i in range(len(nums)):
            for j in range(i+1, len(nums)):
                if(nums[i] + nums[j] == target):
                    index1 = i
                    index2 = j
        return [index1, index2]

    def twoSum(self, nums: list[int], target: int) -> list[int]:
        ## much more streamlined
        ## key idea: what do i want to be the key and what do i want to be the value!!
        seen = {}
        for i,num in enumerate(nums):
            if (target-num) in seen:
                return [seen[target-num], i]
                
            else:
                seen[num] = i
                

        
        