class Solution:
    def diagonalSum(self, mat: List[List[int]]) -> int:
        sum = 0
        col = 0
        back = len(mat[sum]) - 1
        for row in range(len(mat)):
           sum+=mat[row][col]
           if col!=back:
             sum+=mat[row][back]
           col += 1
           back -= 1
        return sum