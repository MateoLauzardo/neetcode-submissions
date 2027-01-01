class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:


        stack = []


        for asteroid in asteroids: 
            
            alive = True # represent the astoried we are on in the for loop


            if stack: 

                while alive and asteroid < 0 and stack[-1] > 0: # while we r on a negative number and stack before is a postive number
                    
                    # if the value we r on is GREATER than the value b4 
                    if abs(asteroid) > abs(stack[-1]):
                        stack.pop()

                    # if two values r equal 
                    elif abs(asteroid) == stack[-1]:
                        stack.pop()
                        alive = False 

                    else:
                        alive = False 
            
            
            if alive:     
                stack.append(asteroid)



        return stack

        