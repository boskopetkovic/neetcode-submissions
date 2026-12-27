class TimeMap:

    def __init__(self):
        self.table = defaultdict(list)
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.table[key].append([value, timestamp])
        return None

    def get(self, key: str, timestamp: int) -> str:
        arr = self.table.get(key)
        if not arr:
            return ""
        left = 0
        right = len(arr) - 1
        ans = ""
        while left <= right:
            middle = left + ((right - left) // 2)
            if arr[middle][1] == timestamp:
                return arr[middle][0]
            elif arr[middle][1] > timestamp:
                right = middle - 1
            else:
                ans = arr[middle][0]
                left = middle + 1
        return ans
