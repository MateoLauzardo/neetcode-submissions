

class Solution:
    def evalRPN(self, tokens):

        stack = [] 

        for token in tokens:


            if token in "+-*/":

                value1 = int(stack.pop())
                value2 = int(stack.pop())

                if token == "+":
                    total = value1 + value2
                    stack.append(total)

                elif token == "-":
                    total = value2 - value1 
                    stack.append(total)

                elif token == "*":
                    total = value1 * value2
                    stack.append(total) 

                elif token == "/":
                    total = int(value2 / value1)
                    stack.append(total)      
                
            else:
                stack.append(int(token))
                    
        return stack[-1]