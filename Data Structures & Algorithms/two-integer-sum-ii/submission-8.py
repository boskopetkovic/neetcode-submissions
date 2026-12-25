class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        if len(numbers) < 2:
            return []
        front = 0
        back = len(numbers) - 1
        while front < back:
            suma = numbers[front] + numbers[back]
            if suma == target:
                return [front+1, back+1]
            elif suma < target:
                front += 1
            else:
                back -= 1
        return None