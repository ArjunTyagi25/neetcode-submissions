class TimeMap:

    def __init__(self):
        self.settings = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.settings:
            self.settings[key] = []

        self.settings[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.settings:
            return ""

        setting = self.settings[key]
        L, R = 0, len(setting)

        while L<R:
            M = (L+R)//2

            if setting[M][0] > timestamp:
                R = M
            elif setting[M][0] < timestamp:
                L = M + 1
            else:
                return setting[M][1]

        if L == 0:
            return ""
        return setting[L-1][1]


        
            
        
