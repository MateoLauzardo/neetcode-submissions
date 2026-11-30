class MinStack:

    def __init__(self):
        self.stack = []

    # [1, 2, 0] -> [0, 2, 1]
    def push(self, val: int) -> None:
        self.stack.append(val)

    # remove the element at the top / last element added 
    def pop(self) -> None:
        del self.stack[-1]

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        lowest_value = self.stack[0]

        for value in self.stack: 
            lowest_value = min(value, lowest_value)

        return lowest_value
