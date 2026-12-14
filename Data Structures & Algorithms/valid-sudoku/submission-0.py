class Solution:
  def isValidSudoku(self, board: list[list[str]]) -> bool:
        
        # validate row
    for i in range(len(board)):
        map_set: set = set()
        for j in range(len(board)):
            if board[i][j] in map_set:
                return False
            
            if board[i][j] != ".":
                map_set.add(board[i][j])
    
        # validate col
    for k in range(len(board)):
        map_set: set= set()
        for l in range(len(board)):
            if board[l][k] in map_set:
                return False
            
            if board[l][k] != ".":
                map_set.add(board[l][k])
    coordinates : list[tuple]= [(0,0),(0,3),(0,6),(3,0),(3,3),(3,6),(6,0), (6,3), (6,6)]

    for r,c in coordinates:
      map_set: set= set()
      for m in range(r,r+3):
          for n in range(c,c+3):
            if board[m][n] in map_set:
                return False
            
            if board[m][n] != ".":
                map_set.add(board[m][n])
    return True