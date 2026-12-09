class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:


        # binary search skelton 
        # left 
        # right
        # calc middle
        # while left <= right 
        # dividing every iteration 





        left = 1 
        right = max(piles) #right = 4 

        answer = right 


        while left <= right:
            
            # this value constant changing 
            # the amount of hours its going to take to eat all bannas in 
            #the pile
            hours = 0 

            # represent k -> the amount of bannas we r eating per hour 
            middle = (left + right) // 2

            for pile in piles:
                hours += math.ceil(pile / middle) 
            

            # the amount of bannas we r eating does the job 
            if hours <= h: 
                answer = min(answer, middle)
                right = middle - 1 

            # we overshot the max amount of hours we r given
            if hours > h:
                left = middle + 1 

        return answer     

            
                







        