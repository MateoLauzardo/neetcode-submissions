class Solution:
    def isPalindrome(self, s: str) -> bool:

        # make it lower case
        # remove any non-alphanumeric characters

        s = s.lower()
       
        string = ""
        
        for char in s:
            if char.isalnum():
                string += char



        start = 0 
        end = len(string) - 1

        while start <= end:
            if string[start] == string[end]:
                start += 1
                end -= 1
            else:
                return False 

            
        return True