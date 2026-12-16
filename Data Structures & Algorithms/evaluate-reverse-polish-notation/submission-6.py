from collections import deque
import math
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        def is_number(s: str) -> bool:
            try:
                float(s)
                return True
            except ValueError:
                return False

        q = deque(tokens)

        s = []

        while q:
            # print(q[0])
            if not is_number(q[0]):
                prev = s.pop()
                prev_prev = s.pop()
                if q[0] == "+":
                    num = prev_prev + prev
                elif q[0] == "*":
                    num = prev_prev * prev
                elif q[0] == "/":
                    num = int(prev_prev / prev)
                else:
                    num = prev_prev - prev
                
                s.append(num)
                q.popleft()
                # print(s)
                continue
            s.append(int(q.popleft()))
            # print(s)

        return s.pop()


        