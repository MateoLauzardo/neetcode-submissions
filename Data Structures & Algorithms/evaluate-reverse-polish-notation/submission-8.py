class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        stack = [] 

        for token in tokens: 
            

            
            if token in "+-*/":
                
                if token == "+":
                    value1, value2 = int(stack.pop()), int(stack.pop())
                    total = value1 + value2
                    stack.append(total)

                elif token == "-":
                    value1, value2 = int(stack.pop()), int(stack.pop())
                    total = value2 - value1
                    stack.append(total)

                elif token == "*":
                    value1, value2 = int(stack.pop()), int(stack.pop())
                    total = value1 * value2
                    stack.append(total)

                elif token == "/":
                    value1, value2 = int(stack.pop()), int(stack.pop())
                    total = value2 / value1
                    stack.append(int(total))

            
            else:
                stack.append(int(token))

            
        return stack[0]
        