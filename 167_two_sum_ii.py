class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        """
        even though the final output is 1-indexed, python is still 0-indexed. 
        the final answer should be found
        and then increased by 1 each
        >> resolve on dec 13, same solution
        """
        l = 0
        r = len(numbers) -1

        while True:
            sum = numbers[l] + numbers[r]

            if sum < target:
                l += 1
            elif sum > target: 
                r -= 1
            else: 
                return [l+1,r+1]


        
