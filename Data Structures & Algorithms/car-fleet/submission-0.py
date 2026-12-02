class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:


        # zip pairs each position with its speed:
        #   zip([4,1,0,7], [2,2,1,1]) -> (4,2), (1,2), (0,1), (7,1)
        #
        # sorted orders the pairs by the first item (position),
        # and reverse=True puts the largest position first:
        #   -> [(7,1), (4,2), (1,2), (0,1)]   # closest to target first
        cars = sorted(zip(position, speed), reverse=True)   
        stack = []

        for p, s in cars:
            stack.append((target - p) / s) # this car's arrival time
            
            # The car behind is faster than the fleet ahead, so it catches up. It can't pass, so it slows down and arrives with that fleet. It's no longer its own fleet, so it comes 
            # off the stack. (it JOINS THE FLEET ITS TRYING TO PASS)
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop()                              # caught up → merges into fleet ahead

        return len(stack)
                


        