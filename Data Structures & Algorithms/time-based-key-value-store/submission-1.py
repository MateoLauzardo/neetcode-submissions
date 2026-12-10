class TimeMap:

    def __init__(self):
        self.hashmap = {}
        
    
    # 0(1)
    # Stores the key key with the value value at the given 
    # time timestamp.
    def set(self, key: str, value: str, timestamp: int) -> None:
        
        
        if key not in self.hashmap:
            self.hashmap[key] = []
        

        #{
        #     "foo": [(1, "bar"), (4, "bar2")],
        #     "dog": [(2, "woof")]
        # }
        self.hashmap[key].append((timestamp, value))

        
    
    # o(log n)
    # return the value with the largest timestamp that's still 
    # <= the timestamp asked for.
    def get(self, key: str, timestamp: int) -> str:


        # key never set
        if key not in self.hashmap:
            return ""

        answer = ""
        left = 0
        right = len(self.hashmap[key]) - 1



        # [ (1, "bar"), (4, "bar2"), (7, "bar3") ] 
        while left <= right:

            middle = (left + right) // 2

            # this gets time 
            if self.hashmap[key][middle][0] <= timestamp:
                
                # saves value
                answer = self.hashmap[key][middle][1]  
                
                left = middle + 1 

            
            else: 

                right = middle - 1 

            

        return answer 
                




        return answer
