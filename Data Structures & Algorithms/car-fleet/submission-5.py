class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        cars = sorted(zip(position,speed), reverse=True)
        for pos, spd in cars:
            arival_time = (target - pos) / spd
            if stack and arival_time <= stack[-1]:
                continue
            stack.append(arival_time)
        return len(stack)