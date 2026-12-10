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

        for time, value in self.hashmap[key]:
            if time <= timestamp:
                answer = value      
            else:
                break             

        return answer
