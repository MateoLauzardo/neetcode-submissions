class TimeMap:


    def __init__(self):
        self.hashmap = {}

    # [alice] -> [ ("happy", 1)  ("sad", 3) ]
    def set(self, key: str, value: str, timestamp: int) -> None:
        
        if key not in self.hashmap:
            self.hashmap[key] = []

        self.hashmap[key].append((value, timestamp))


    def get(self, key: str, timestamp: int) -> str:
        
        if key not in self.hashmap:        # key never set
            return ""
        

        answer = ""
        
        # if time stamp is in array return value assocaited with it 
        for all_value, all_timestamp in self.hashmap[key]: 
            
            # its in there 
            if all_timestamp <= timestamp:
                answer = all_value
            else:
                break
            
        return answer 



       
        
