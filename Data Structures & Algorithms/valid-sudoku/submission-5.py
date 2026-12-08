class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        n = len(board)

        for row in range(n):
            seen = set()
            for col in range(n):
                num = board[row][col]
                if num == ".":
                    continue
                if num in seen:
                    return False
                seen.add(num)

        for col in range(n):
            seen = set()
            for row in range(n):
                num = board[row][col]
                if (num == "."):
                    continue
                if num in seen:
                    return False
                seen.add(num)

        for row in range(0, 9, 3):
            for col in range(0, 9 ,3):
                seen = set()
                for i in range(3):
                    for j in range(3):
                        val = board[row + i][col + j]
                        if (val == "."):
                            continue
                        if val in seen:
                            return False
                        seen.add(val)
        
        return True
                





        