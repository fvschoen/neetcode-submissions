class Solution:
    def isValidRows(self, board) -> bool:
        for row in board:
            es =[c for c in row if c != "."]
            if len(es) != len(set(es)): 
                return False
        return True

    def isValidCols(self, board) -> bool:
        t = [list(row) for row in zip(*board)]
        return self.isValidRows(t)

    def getSubs(self, board) -> List[List[int]]:
        subs = []
        for i in range(0, len(board), 3):
            for j in range(0, len(board[0]), 3):
                sub = [row[j:j + 3] for row in board[i:i + 3]]
                subs.append(sub)
        return subs


    def isValidSubs(self, board) -> bool:

        def flatten(listlist):
            return [x for list_ in listlist for x in list_]


        subs = self.getSubs(board)
        for sub in subs:
            fsub = flatten(sub)
            fsub = [c for c in fsub if c != '.']
            if len(fsub) != len(set(fsub)):
                return False
        return True

    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        rows = self.isValidRows(board)
        cols = self.isValidCols(board)
        subs = self.isValidSubs(board)

        return rows and cols and subs
