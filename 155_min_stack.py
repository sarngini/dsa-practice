class MinStack:

    def __init__(self):
        self.stack = []
        self.second = []

    def push(self, value: int) -> None:
        self.stack.append(value)
        if len(self.second) == 0:
            self.second.append(value)
        else:
            if value <= self.second[-1]:
                self.second.append(value)


    def pop(self) -> None:
        if len(self.second) > 0:
            if self.stack[-1] == self.second[-1]:
                self.second.pop()
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        if len(self.second) > 0:
            return self.second[-1]
        else: return self.stack[0]


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()