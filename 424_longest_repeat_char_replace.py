class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        ## i truly and honestly don't understand this one, revise at a later time!
        l = 0
        max_len = 0
        count = {}

        for r in range(0,len(s)):
            count[s[r]] = 1 + count.get(s[r],0)
            while (r-l + 1) - max(count.values()) > k:
                count[s[l]] -= 1
                l+= 1
            max_len = max(max_len, r-l +1)
        return max_len