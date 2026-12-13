class MinStack:

    def __init__(self):
        self.items = []
        self.minimum = []

    def push(self, val: int) -> None:
        self.items.append(val)
        if self.minimum == [] or self.items[-1] <= self.minimum[-1]:
            self.minimum.append(val)
        #if val < self.min[-1]:
         #   self.min.append(val)

    def pop(self) -> None:
        #if self[-1] == self.min[-1]:
          #  self.min
        if self.items[-1] == self.minimum[-1]:
            self.minimum.pop()
        self.items.pop()

    def top(self) -> int:
        return self.items[-1]

    def getMin(self) -> int:
        return self.minimum[-1]