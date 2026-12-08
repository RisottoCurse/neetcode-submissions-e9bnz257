class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        seen = []
        n = len(board)

        for row in range(n):
            for col in range(n):
                num = board[row][col]
                if (num.isdigit()):
                    if num in seen:
                        return False
                    seen.append(num)
            seen.clear()
        
        seen.clear()
        for col in range(n):
            for row in range(n):
                num = board[row][col]
                if (num.isdigit()):
                    if num in seen:
                        return False
                    seen.append(num)
            seen.clear()

        seen.clear()
        for row in range(0, 9, 3):
            for col in range(0, 9 ,3):
                for i in range(3):
                    for j in range(3):
                        val = board[row + i][col + j]
                        if (val.isdigit()):
                            if val in seen:
                                return False
                            seen.append(val)
                seen.clear()
        
        return True
                





        