class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:


        # from the point you are now, how many other days 
        # do you need to wait for it to get warmer 
        

        # = [0, 0, 0, 0] 
        result = [0] * len(temperatures)
        stack = []

        for x in range(len(temperatures)):

            while stack and temperatures[x] > temperatures[stack[-1]]:
                prev = stack.pop()
                result[prev] = x - prev
            stack.append(x)

        return result 