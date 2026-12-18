class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        left = 0 
        right = 0 
        longest = 0 
        hashset = set() 

        while right < len(s):
                
            while s[right] in hashset:
                hashset.remove(s[left])
                left += 1


            hashset.add(s[right])
            right += 1  

            longest = max(longest, len(hashset))
        
        return longest
            


        