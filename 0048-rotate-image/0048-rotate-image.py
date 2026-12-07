class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        rows = len(matrix)
        cols = len(matrix[0])
        for i in range(0,rows-1):
            for j in range(i+1,cols):
                matrix[j][i], matrix[i][j] = matrix[i][j], matrix[j][i]

        for j in range(rows):
            k = 0
            l = len(matrix[j])-1
            while k < l:
                matrix[j][k], matrix[j][l] = matrix[j][l], matrix[j][k]
                k += 1
                l -= 1
        