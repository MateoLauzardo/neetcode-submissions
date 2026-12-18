class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:


        hashmap1 = {}

        for char in s1:
            if char in hashmap1:
                hashmap1[char] += 1
            else:
                hashmap1[char] = 1 


        hashmap2 = {}
        k = len(s1)
        window = s2[:k]

        for char in window:
            if char in hashmap2:
                hashmap2[char] += 1
            else:
                hashmap2[char] = 1 

            
        
        if hashmap1 == hashmap2:
            return True 


            

        for x in range(k, len(s2)):
            
            # add next value: 
            if s2[x] in hashmap2:
                hashmap2[s2[x]] += 1
            else:
                hashmap2[s2[x]] = 1 

            # remove last value:
            # you cant remove last value like .pop 
            # if we update value slightly its not the same so check WONT be true 
            leaving = s2[x - k]
            hashmap2[leaving] -= 1 

            # if 0 just remove it 
            if hashmap2[leaving] == 0:
                del hashmap2[leaving]


            # do the check 
            if hashmap1 == hashmap2:
                return True 

        

        return False 

        