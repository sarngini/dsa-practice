class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        ## learned how a set() works --> can add values, runs in o(1) time
        # Time: O(n) | Space: O(n)
        check = set()
        for i in nums:
            if i in check:
                return True
            else:
                check.add(i)
        return False 