## i learned the logic behind how to add values to a dictionary
## the .values() function looks only at the values in the dictionary, and not the keys

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        else: 
            count = {}
            for i in s:
                count[i] = 1 + count.get(i,0)
            for j in t:
                count[j] = -1 + count.get(j,0)
            for k in count.values():
                if k != 0:
                    return False
        return True