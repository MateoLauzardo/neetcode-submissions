
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
    
        # we are making middle so middle is # of bannas per hour
        # smallest # of bannas would be 1 
        left = 1 
        right = max(piles)
        
        answer = right
        

        while left <= right:
            
            
            # this is our k -> how many bannas we r eating
            middle = (left + right) // 2


            # how many hours its going to take to eat to eat 
            # all bannas in piles 
            hours = 0 

            for pile in piles:
                hours += math.ceil(pile/middle)


            # if hours are less than h we hit below max 
            if hours <= h: 
                answer = min(answer, middle) 
                right = middle - 1

            # we couldnt finish the bannas so need to increase 
            # speed 
            else:
                left = middle + 1 


        return answer 