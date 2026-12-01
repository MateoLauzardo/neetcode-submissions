class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        # [0, 0, 0, 0, 0, 0, 0]
        answer = [0] * len(temperatures)

        stack = [] 

        for i in range(len(temperatures)):

            while stack and temperatures[i] > temperatures[stack[-1]]:
                result = stack.pop()
                answer[result] = i - result 
                
            stack.append(i)

        return answer 



