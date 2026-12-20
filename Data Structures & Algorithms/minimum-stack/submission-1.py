class MinStack:

    def __init__(self):
        self.stack = []
        self.lowest = 2**31                     # set to max val initially

    def push(self, val: int) -> None:
        current_min = self.lowest               # current lowest
        self.stack.append((val, current_min))     # gets set as a breadcrumb 
        if val < self.lowest: self.lowest = val # so we remember all previous lowest

    def pop(self) -> None:
        val, prev_min = self.stack.pop()
        if val == self.lowest:        # if the current value is the lowest
            self.lowest = prev_min    # set the second lowest to new lowest

    def top(self) -> int:
        return self.stack[-1][0]            # return the val and last lowest

    def getMin(self) -> int:
        return self.lowest

