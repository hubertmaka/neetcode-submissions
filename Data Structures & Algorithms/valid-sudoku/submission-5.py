class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [0] * 9
        cols = [0] * 9
        squares = [0] * 9

        for r in range(9):
            for c in range(9):
                val = board[r][c]
                if val == '.':
                    continue
                
                val = int(val) - 1
                mask = 1 << val
                if mask & rows[r]:
                    return False
                if mask & cols[c]:
                    return False
                if mask & squares[(c // 3) * 3 + (r // 3)]:
                    return False
                
                rows[r] |= mask
                cols[c] |= mask
                squares[(c // 3) * 3 + (r // 3)] |= mask

        return True

