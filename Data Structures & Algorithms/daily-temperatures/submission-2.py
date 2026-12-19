class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        # time complex: o(n) 

        # what we are inputting is HOW many days until the nxt warmer day 
        result = [] 

        # [0, 0, 0, 0, 0, 0]
        result = [0] * len(temperatures)
        
        # stack  
        stack = []

        for key, value in enumerate(temperatures):
            
            while stack and value > temperatures[stack[-1]]:
                prev = stack.pop()
                result[prev] = key - prev 

            stack.append(key) 

        
        return result 

            



