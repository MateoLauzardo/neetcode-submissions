class Solution:
    def isValid(self, s: str) -> bool:

        # first in, last out -> ( ([{ )
        stack = []

        
        for char in s:
            
            if not stack:
                return False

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
        