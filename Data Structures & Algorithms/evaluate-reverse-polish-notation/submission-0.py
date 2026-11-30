class Solution:
    def evalRPN(self, tokens: List[str]) -> int:


        answer = 0
        values = []

        for token in tokens: 
            

            # if token equals this string do smthing 
            if token in "+-*/":
                
                if token == "+":
                    for value in values:
                        answer += int(value)
                    values = []


                if token == "*":
                    for value in values:
                        answer *= int(value)
                    values = []
                
                if token == "-":
                    for value in values:
                        answer -= int(value)
                    values = []

                if token == "/":
                    for value in values:
                        answer /= int(value)
                    values = []

            # else 
            else:
                values.append(token)
            
        return answer 
        