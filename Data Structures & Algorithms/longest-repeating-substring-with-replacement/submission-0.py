class Solution:
    def characterReplacement(self, s: str, k: int) -> int:


        # variable size window 

        left = 0
        right = 0

        counts = [0] * 26 # how many times each letter appears in the current window
        max_freq = 0 # most common letter in the window.
        best = 0 # the longest valid window found so far

        while right < len(s):
            
            idx = ord(s[right]) - ord('A')
            counts[idx] += 1

            

                
            
        

                


        