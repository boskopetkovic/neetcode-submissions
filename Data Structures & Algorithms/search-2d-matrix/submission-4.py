class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if not matrix or not matrix[0]:
            return False
        left_arr = 0
        right_arr = len(matrix) - 1
        wanted_arr = None
        while left_arr <= right_arr:
            middle_arr = left_arr + ((right_arr - left_arr) // 2)
            if matrix[middle_arr][0] > target:
                right_arr = middle_arr - 1
            elif matrix[middle_arr][-1] < target:
                left_arr = middle_arr + 1
            else:
                wanted_arr = middle_arr
                break 

        if wanted_arr is None:
            return False

        left = 0
        right = len(matrix[wanted_arr]) - 1
        while left <= right:
            middle = left + ((right - left) // 2)
            if matrix[wanted_arr][middle] == target:
                return True
            elif matrix[wanted_arr][middle] > target:
                right = middle - 1
            else:
                left = middle + 1

        return False