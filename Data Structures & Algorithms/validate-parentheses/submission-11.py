class Solution:
    def isValid(self, s: str) -> bool:

        # first in, last out -> ( ([{ )
        stack = []

        
        for char in s:
            
            if char in "([{":
                stack.append(char)

            else:

                if not stack:
                    return False 


                if char == ")":
                    if stack[-1] == "(":
                        stack.pop()
                        continue
                    else:
                        return False 

                    
                elif char == "]":
                    if stack[-1] == "[":
                        stack.pop()
                        continue
                    else:
                        return False 
        
                elif char == "}":
                    if stack[-1] == "{":
                        stack.pop()
                        continue
                    else:
                        return False 


        return len(stack) == 0    
        