class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        """
        consider the idea of O(n), instead of having two while loops, 
        i can just skip middle cases using continue
        """
        set_nums = set(nums)

        max_length = 0
        for num in set_nums:
            length = 1
            if num - 1 in set_nums:
                continue
            while num + 1 in set_nums:
                length += 1
                num = num + 1

            if length > max_length:
                max_length = length

        return max_length