class Solution:
    def findDuplicate(self, nums: List[int]) -> int:

        # there is ONE repeated int in nums each time (so guarentee answer + cycle)
        # o(n) time with o(1) space / rules out hashset and hashmap as thats o(n) space

        # multipel values point at the same NEXT index 
        # look for values that point at the same 


        # 1.) phase 1: confirms theres loop an finds meeting poimt 
        slow = 0 
        fast = 0 

        while True:
            slow = nums[slow] # 1 jump 
            fast = nums[nums[fast]] # 2 jumps 

            # met inside cycle 
            if slow == fast:
                break 

        
        # phase 2.) find where starting point of loop 
        slow = 0 

        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]

        return slow 

        