class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:


        left = 1 
        right = max(piles)

        answer = right 

        while left <= right:

            # how many hours it takes to eat all bannas 
            hours = 0 

            # represents the amount of bannas we eat per hour 
            middle = (left + right) // 2 


            for pile in piles:
                hours += math.ceil(pile/middle)


            if hours <= h:
                answer = min(answer, middle)
                right = middle - 1 

            else:
                left = middle + 1 
            

        return answer 

            
        


