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

    def longestConsecutive(self, nums: list[int]) -> int:
        ## new solution (same thing), solved by myself!!
        longest = 0
        num_set = set(nums)
        
        
        for val in num_set:
            x = 1
            if val-1 in num_set:
                continue
            else: 
                while val+1 in num_set:
                    val += 1
                    x += 1
            longest = max(longest,x)

        return longest