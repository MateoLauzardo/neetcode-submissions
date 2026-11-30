class MinStack:

    # o(1)
    def __init__(self):
        self.stack = []
        self.smallest_value =[] 

    # o(1)
    def push(self, val: int) -> None:
        self.stack.append(val)

        if not self.smallest_value or val < self.smallest_value[-1]:
            self.smallest_value.append(val)                      # new smallest
        # appends another copy of the smallest (.pop() always removes the last item, no matter what it is. It doesn't look at the value.) 
        else:
            self.smallest_value.append(self.smallest_value[-1])  # old smallest still wins


    # o(1)
    def pop(self) -> None:
        self.stack.pop()
        self.smallest_value.pop()


    #  o(1)
    def top(self) -> int:
        return self.stack[-1]

    # o(n)
    def getMin(self) -> int:
        return self.smallest_value[-1]