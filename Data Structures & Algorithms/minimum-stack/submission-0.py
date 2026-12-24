class MinStack:

    def __init__(self):
        self.stack = []
        self.minsofar = []
        

    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.minsofar:
            self.minsofar.append(min(val, self.minsofar[-1]))
        else:
            self.minsofar.append(val)
        return


    def pop(self) -> None:
        _, _ = self.stack.pop(), self.minsofar.pop()
        return
        

    def top(self) -> int:
        return self.stack[-1]
        

    def getMin(self) -> int:
        return self.minsofar[-1]
        
