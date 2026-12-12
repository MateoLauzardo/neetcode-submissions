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


        left = 0 
        right = len(self.hashmap[key]) - 1 

        while left <= right:

            middle = (left + right) // 2

            if self.hashmap[key][middle][1] <= timestamp:
                answer = self.hashmap[key][middle][0]
                left = middle + 1  

            else:
                right = middle - 1 

            
        return answer 



       
        
