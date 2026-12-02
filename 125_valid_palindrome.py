class Solution:
    def isPalindrome(self, s: str) -> bool:
        new = ""
        for letter in s:
            if letter.isalnum():
                new = new + (letter.lower())

        l = 0
        r = len(new) - 1

        while l < len(new) / 2:
            if(new[l:l+1] != new[r:r+1]):
                return False
            else: 
                l += 1
                r -= 1

        return True