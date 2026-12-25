class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        left_arr = 0
        right_arr = len(matrix) - 1
        while left_arr <= right_arr:
            middle_arr = left_arr + ((right_arr - left_arr) // 2)
            left = 0
            right = len(matrix[middle_arr]) - 1
            val = 0
            while left <= right:
                middle = left + ((right - left) // 2)
                val = matrix[middle_arr][middle]
                if val == target:
                    return True
                elif val < target:
                    left = middle + 1
                else:
                    right = middle - 1
            if val < target:
                left_arr = middle_arr + 1
            else:
                right_arr = middle_arr - 1
        return False