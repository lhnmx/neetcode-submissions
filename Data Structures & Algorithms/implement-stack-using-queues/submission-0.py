from collections import deque

class MyStack:
    def __init__(self):
        self.q1 = deque([])
        self.q2 = deque([])
        
        self.using_one = True


    def push(self, x: int) -> None:
        if self.using_one:
            self.q1.append(x)
        else:
            self.q2.append(x)

    def pop(self) -> int:
        if self.using_one:
            while len(self.q1) != 1:
                self.q2.append(self.q1.popleft())
            self.using_one = False
            return self.q1.popleft()
        else:
            while len(self.q2) != 1:
                self.q1.append(self.q2.popleft())
            self.using_one = True
            return self.q2.popleft()

    def top(self) -> int:
        if self.using_one:
            return None if not self.q1 else self.q1[-1]
        else:
            return None if not self.q2 else self.q2[-1]
        
    def empty(self) -> bool:
        if self.using_one:
            return len(self.q1) == 0
        else:
            return len(self.q2) == 0
        


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()