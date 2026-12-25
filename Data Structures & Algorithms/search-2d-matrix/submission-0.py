class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix[0]) #ke kanan
        n = len(matrix) #ke bawah

        u = 0
        d = n-1
        row = -1
        start = 0

        while u <= d:
            center = (d+u)//2
            if target < matrix[center][0]:
                d = center - 1
            else:
                row = center
                u = center + 1

        if row == -1:
            return False

        l = 0
        r = m-1

        while l<=r:
            mid = (r+l)//2
            if target < matrix[row][mid]:
                r = mid - 1
            elif target > matrix[row][mid]:
                l = mid + 1
            else: 
                return True

        return False

        
