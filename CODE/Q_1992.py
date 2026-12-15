class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        rows, cols = len(land), len(land[0])
        result = []
      
        for row in range(rows):
            for col in range(cols):
                if land[row][col] == 0:
                    continue
              
                if (col > 0 and land[row][col - 1] == 1) or \
                   (row > 0 and land[row - 1][col] == 1):
                    continue
              
                bottom_row, right_col = row, col
              
                while bottom_row + 1 < rows and land[bottom_row + 1][col] == 1:
                    bottom_row += 1
              
                while right_col + 1 < cols and land[bottom_row][right_col + 1] == 1:
                    right_col += 1
              
                result.append([row, col, bottom_row, right_col])
      
        return result 