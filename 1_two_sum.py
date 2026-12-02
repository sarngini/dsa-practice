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

    """
    1. Big-O Time & Space Complexity
    Time Complexity: $O(n)$ (Linear Time)Calculation: The for loop iterates through nums 
    at most once ($n$ steps). Inside the loop, dictionary lookups 
    (in seen) and insertions (seen[num] = i) take $O(1)$ (constant) 
    time on average. Multiplying them gives $n \times O(1) = O(n)$.
    Space Complexity: $O(n)$ (Linear Space)Calculation: In the worst-case 
    scenario (the matching pair is at the very end of the list), your 
    seen dictionary stores $n - 1$ elements in memory before finding a 
    match, which scales linearly with the input size $n$.
    
    2. Edge Cases 
    & Potential PitfallsNo Valid Solution Exists: LeetCode guarantees a 
    solution exists, so your function never reaches the end of the loop 
    without returning. However, if reused in a real-world app where no 
    pair sums to target, your function implicitly returns None instead 
    of an empty list [].Duplicate Numbers (nums = [3, 3], target = 6): 
    Your code handles this safely. On index 0, 3 isn't in seen yet, so 
    it stores seen[3] = 0. On index 1, it finds 3 in seen and returns 
    [0, 1] before overwriting anything.Negative Numbers & Zeros (nums = 
    [-3, 4, 3, 0], target = 0): Handled cleanly—dictionary keys work 
    identically for negative integers and zero.Input Size less than 2 
    (nums = [] or [5]): Returns None safely without crashing, though 
    adding an explicit fallback return [] at the bottom makes the return 
    type (list[int]) strictly guaranteed.
    
    3. Pythonic ImprovementsYour code is already well-written, so only 
    minor stylistic cleanups apply:Drop the redundant else:: Because the 
    if block immediately executes return, the else: block isn't needed—
    unindenting seen[num] = i reduces nesting.Store complement = target - 
    num: Avoids calculating target - num twice and makes the code read 
    like plain English.PEP 8 Spacing & Docstrings: Add spaces around 
    operators (target - num) and after commas (i, num), and replace 
    inline # notes with a standard triple-quoted docstring .
    
    """

    def twoSum(self, nums: list[int], target: int) -> list[int]:
        ## much more streamlined
        ## key idea: what do i want to be the key and what do i want to be the value!!
        seen = {}
        for i,num in enumerate(nums):
            if (target-num) in seen:
                return [seen[target-num], i]
                
            else:
                seen[num] = i
                

        
        