class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        """
        identify when to use an xor operator:
        has very little memory space required
        if there are pairs that cancel out, leaving only one thing remaining, xor is a good choice
        it gets rid of something if they are the same
        """

        if len(nums) == 1:
            return nums[0]
        else:
            val = nums[0]
            for i in range(1,len(nums)):
                val = val ^ nums[i]

        return val