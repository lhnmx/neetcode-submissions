import bisect
from collections import defaultdict
class TimeMap:

    def __init__(self):
        self.dic = {}

        self.time = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.dic[(key, timestamp)] = value
        self.time[key].append(timestamp)

    def get(self, key: str, timestamp: int) -> str:
        if (key, timestamp) in self.dic:
            return self.dic[(key,timestamp)]
        else:
            if key not in self.time:
                return ""
            
            pos = bisect.bisect_right(self.time[key], timestamp)-1
            if pos < 0:
                return ""
            else:
                return self.dic[(key, self.time[key][pos])]


            
