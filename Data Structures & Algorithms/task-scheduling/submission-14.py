class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        tasks = collections.Counter(tasks)
        tasks = list(tasks.values())
        heapq.heapify_max(tasks)
        q = collections.deque([]) # (remaining, next able time)
        time = 0
        while tasks or q:
            time += 1
            while q and q[0][1] <= time:
                rem, _ = q.popleft()
                heapq.heappush_max(tasks, rem)
            if not tasks:
                continue
            cur = heapq.heappop_max(tasks)
            cur -= 1
            if cur != 0:
                q.append((cur, time + 1 + n))
        return time