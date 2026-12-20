class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:


        hashset = set()

        for num in nums:
            hashset.add(num)


        # (0, 1, 2, 3, 4, 5, 6)

        longest_sequence = 0 

        

        for num in hashset:
            

            target = num 

            count = 1 

            # we found start 
            if num-1 not in hashset:
                while target+1 in hashset:
                    target += 1
                    count += 1
            
                longest_sequence = max(longest_sequence, count)
                 
           
        return longest_sequence 




        