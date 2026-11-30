class Solution:
    def evalRPN(self, tokens: List[str]) -> int:


        answer = 0
        stack = [] # stack

        for token in tokens: 
            
            # stack.pop removes the LAST value added 

            # if token equals this string do smthing 
            if token in "+-*/":
                
                if token == "+":
                    first = int(stack.pop())
                    second = int(stack.pop())

                    answer = first + second
                    stack.append(answer)


                if token == "*":
                    first = int(stack.pop())
                    second = int(stack.pop())

                    answer = first * second
                    stack.append(answer)
                
                if token == "-":
                    first = int(stack.pop())
                    second = int(stack.pop())

                    answer = second - first
                    stack.append(answer)

                if token == "/":
                    first = int(stack.pop())
                    second = int(stack.pop())

                    answer = second / first
                    stack.append(answer)

            # add to stack
            else:
                stack.append(token)
            
        return int(stack.pop())
        