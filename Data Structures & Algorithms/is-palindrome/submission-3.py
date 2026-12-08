class Solution:
    def isPalindrome(self, s: str) -> bool:

        s = s.lower()

        string = ""

        # checking if its normal value 
        for char in s:
            if char.isalnum():
                string += char         

            
        left = 0 
        right = len(string) - 1 

        while left <= right:

            middle = (left + right) // 2 

            if string[left] == string[right]:
                left += 1
                right -= 1

            else:
                return False 

            
        return True 