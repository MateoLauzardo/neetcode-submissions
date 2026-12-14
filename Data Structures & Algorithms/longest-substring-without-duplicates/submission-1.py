class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        hashset = set()
        left = 0 
        right = 1 
        max_count = 0 




        

        while right < len(s):

            # if right is a new value 
            if s[right] not in hashset:
                hashset.add(s[right])
                max_count = max(max_count, len(hashset))


            # this is correct 
            else:
                while s[right] in hashset:
                    hashset.pop()
                    left += 1

                hashset.add(s[left])


                
            right += 1 

                
        return max_count 
                






        