class Solution:
    def maximalSquare(self, matrix: list[list[str]]) -> int:

        # bottom up dp - 这里可以重复利用原来的matrix
        for i in range(len(matrix)-1,-1,-1):
            for j in range(len(matrix[0])-1,-1,-1):
                if matrix[i][j] == '1':
                    down = int(matrix[i+1][j]) if i+1 < len(matrix) else 0
                    right = int(matrix[i][j+1]) if j+1 < len(matrix[0]) else 0
                    diag = int(matrix[i+1][j+1]) if i+1 < len(matrix) and j+1 < len(matrix[0]) else 0
                    matrix[i][j] = 1 + min(down,right,diag)
                else: 
                    matrix[i][j] = 0
        # Rerurn 整个metrics 的max 
        return max(max(row) for row in matrix) ** 2

        # # top down recursive 写法
        # rows = len(matrix)
        # cols = len(matrix[0])
        # catch = {}

        # def helper(r,c):
        #     if r >= rows or c >= cols:
        #         return 0
        #     if (r,c) not in catch:
        #         catch[(r,c)] = 1 + min(helper(r+1,c),helper(r,c+1),helper(r+1,c+1))
        #         # 如果起始是0， 本格子只能是0
        #         if matrix[r][c] == '0':
        #             catch[(r,c)] = 0
        #     return catch[(r,c)]
        
        # helper(0,0)
        # return max(catch.values()) **2