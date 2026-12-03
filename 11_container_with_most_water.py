class Solution:
    def maxArea(self, height: list[int]) -> int:

        # think about pointers!!
        l = 0
        r = len(height) - 1

        max_area = (r-l)*min(height[l],height[r])
        while l < r:
            area = (r-l)*min(height[l],height[r])
            max_area = max(max_area,area)
            
            if area <= max_area:
                if min(height[l],height[r]) == height[l]:
                    l += 1
                else: 
                    r -= 1
        
        return max_area



            