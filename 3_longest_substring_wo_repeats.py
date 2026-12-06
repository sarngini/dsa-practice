class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        ## think so carefully about what indexes represent --> maybe try sketching things out

        char_set = set()
        max_length = 0
        i = 0
        j = 0
        while i < len(s):
            while s[i] in char_set:
                char_set.remove(s[j])
                j += 1
            char_set.add(s[i])
            max_length = max(max_length,len(char_set))
            i += 1
        return max_length