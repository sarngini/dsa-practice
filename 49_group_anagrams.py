class Solution:
    from collections import defaultdict

    ## i learned how default dict works : creates a new empty list if a list doesn't exist
    ## .values() takes only the values, format as list
    ## O(n * k) complexity : n words with k length

    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        main = defaultdict(list)

        for word in strs:
            main["".join(sorted(word))].append(word)

        return list(main.values())