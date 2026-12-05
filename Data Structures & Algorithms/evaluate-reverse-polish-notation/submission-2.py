

class Solution:
    def evalRPN(self, tokens):

        stack = [] 

        for token in tokens:
            
            # this only adds to stack is your an int value
            # and len of stack < 2 
            if len(stack) < 2:
                stack.append(token)
            

            if token in "+-*/":

                if token == "+":
                    value1 = int(stack.pop())
                    value2 = int(stack.pop())
                    total = value1 + value2
                    stack.append(total)

                elif token == "-":
                    value1 = int(stack.pop())
                    value2 = int(stack.pop())
                    total = abs(value1 - value2)
                    stack.append(total)

                elif token == "*":
                    value1 = int(stack.pop())
                    value2 = int(stack.pop())
                    total = value1 * value2
                    stack.append(total) 

                elif token == "/":
                    value1 = int(stack.pop())
                    value2 = int(stack.pop())
                    total = value1 / value2
                    stack.append(total)      
                    
        return stack[-1]