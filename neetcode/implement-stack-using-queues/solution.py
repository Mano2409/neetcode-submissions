def __init__(self):
        

    def push(self, x: int) -> None:
        

    def pop(self) -> int:
        self.q=deque()
        n=len(self.q)
        self.q.append(x)
        for  _ in range(n):
            self.q.append(self.q.popleft())
        x=self.q.popleft()
        return x