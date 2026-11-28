class Solution:
    def isValid(self, s: str) -> bool:

        # first in, last out -> ( ([{ )
        stack = []

        if len(s) < 1:
            return False
        
        for char in s:

            if char in "([{":
                stack.append(char)

            else:

                if char == ")":
                    if stack.pop() == "(":
                        continue
                    else:
                        return False 

                    
                elif char == "]":
                    if stack.pop() == "[":
                        continue
                    else:
                        return False 
        
                elif char == "}":
                    if stack.pop() == "{":
                        continue
                    else:
                        return False 

                    
        return True         
        