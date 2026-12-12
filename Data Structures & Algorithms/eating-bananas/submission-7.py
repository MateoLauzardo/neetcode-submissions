class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:



        # time complex -> O(nlogm) meaning we need to loop through a while loop


        # mapping out how many bannas we can eat 
        # right corner will be max amount of banas we can eat 
        # left corner can be the most least amount of banas we can eat 
        left = 1
        right = max(piles)


        # place holder 
        answer = 1
        
        # its going to be inbetween here not outside 
        while left <= right:
            
            hours = 0 

            # this represents how many banans we can eat 
            middle = (left + right) // 2 

            # we need to keep track of answer, answer = middle 
            for bananas in piles:
                
                # if you divide the banana in pile by how many many bananas you eat
                # per hour it will give you how many hours it will take to finish
                hours += math.ceil(bananas / middle)
                



            # we didnt meet criteria so reset
            if hours <= h:
                answer = middle 
                right = middle - 1 

            else:
                left = middle + 1 

            

                

                
        return answer 






        