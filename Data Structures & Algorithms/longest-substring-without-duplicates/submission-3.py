class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        max_count = 0
        

        for x in range(len(s)):

            hashset = set()
            hashset.add(s[x])
            max_count = max(max_count, len(hashset))

            for y in range(x+1, len(s)):
                if s[y] not in hashset:
                    hashset.add(s[y])
                    max_count = max(max_count, len(hashset))
                else:
                    break 
                

        return max_count 





        